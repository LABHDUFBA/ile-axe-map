#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Procedência declarada: o campo tem de dizer de onde vem o dado, não em que rodada passou.

Dois defeitos de vocabulário acumulados até a v5:

1. `versao` — em 7.869 registros vale "v4", em 231 vale "v5" e em 163 vale
   "v4.1_candidata". O nome do campo sugere a versão da camada, e quem cita o
   atlas acaba creditando a camada errada. Passa a se chamar `versao_registro`:
   a safra em que aquele registro entrou ou foi revisto.

2. `fonte_label` — 1.896 registros traziam "v2_validado", 3.803 "Mapeando Axé
   (CSV)", 113 "OpenStreetMap" e 7 "AXÉS / LHS-UnB (DF)": rótulos de
   processamento e variantes de grafia no lugar do crédito. O campo passa a usar
   um vocabulário fechado (VALORES_VALIDOS), derivado de `fontes[0]` só quando o
   valor atual está fora dele. Rótulo já canônico não é reescrito: quem
   creditou uma fonte na mão não tem o crédito trocado por conta de ordem de
   lista.

Mesma forma de `privacidade.py`: uma função, sem efeito colateral, aplicada no
build da camada e no build do payload — e de novo em
`scripts/corrigir_procedencia_v5.py` para consertar arquivos já gravados.
"""

ROTULO_FONTE = {
    "ceao": "CEAO/UFBA",
    "receita_federal_cnpj": "CNPJ/Receita Federal",
    "mapeando_axe_csv": "Mapeando Axé",
    "google": "Google Places",
    "google_places": "Google Places",
    "osm": "OSM",
    "sefaz": "SEFAZ/Salvador",
    "ceap": "CEAP/Mapa do Axé",
    "atlas_axe": "Atlas do Axé (AM)",
    "axes_unb": "AXÉS/LHS-UnB (DF)",
    "contribuicao_casa": "Contribuição da casa",
    "contribuicao_frequentador": "Contribuição de frequentador",
    "terreirosdobrasil.com.br": "Terreiros do Brasil",
}

VALORES_VALIDOS = frozenset(ROTULO_FONTE.values())

# Metadados que ficam na raiz do GeoJSON: o arquivo baixado se explica sozinho,
# sem depender de ler o site ou o repositório.
METADATA = {
    "versao_camada": "v5",
    "campos_de_procedencia": {
        "versao_registro": "safra em que o registro entrou ou foi revisto (v4, v5, v4.1_candidata); "
                           "não é a versão da camada",
        "fonte_label": "crédito da fonte principal; vocabulário fechado",
        "fontes": "todas as fontes que sustentam o registro, em ordem de prioridade",
        "num_fontes": "quantidade de fontes em `fontes`",
        "geo_status": "estado do georreferenciamento (ver METODOLOGIA, seção 6)",
    },
    "regra_fonte_label": "derivado de fontes[0] pela tabela de rótulos quando o valor gravado está "
                         "fora do vocabulário; valor canônico é preservado",
    "licenca": "CC BY-NC 4.0",
    "doi": "10.5281/zenodo.24529234",
    "nota": "a v5 renomeou `versao` para `versao_registro` para não confundir a safra do registro "
            "com a versão da camada",
}


def rotulo_de(token):
    """Rótulo canônico de um token de fonte."""
    return ROTULO_FONTE.get(token, token)


def normalizar(props):
    """Devolve (props, mudancas). Não altera o dicionário recebido."""
    p = dict(props)
    mudancas = []

    if "versao" in p:
        antes = p.pop("versao")
        p["versao_registro"] = antes
        mudancas.append({
            "campo": "versao",
            "acao": "renomeado",
            "para": "versao_registro",
            "antes": antes,
            "depois": antes,
            "motivo": "`versao` se confundia com a versão da camada; passa a nomear a safra do registro",
        })

    label = p.get("fonte_label")
    if label and label not in VALORES_VALIDOS:
        fontes = p.get("fontes") or []
        novo = rotulo_de(fontes[0]) if fontes else None
        if novo and novo in VALORES_VALIDOS:
            p["fonte_label"] = novo
            mudancas.append({
                "campo": "fonte_label",
                "acao": "normalizado",
                "antes": label,
                "depois": novo,
                "motivo": "rótulo fora do vocabulário de fontes; derivado de fontes[0]",
            })

    return p, mudancas


def conferir(props):
    """Só a lista de problemas, sem corrigir: usado pelo verificador."""
    problemas = []
    if "versao" in props:
        problemas.append("campo `versao` presente (deveria ser `versao_registro`)")
    label = props.get("fonte_label")
    if label and label not in VALORES_VALIDOS:
        problemas.append(f"fonte_label fora do vocabulário: {label!r}")
    return problemas

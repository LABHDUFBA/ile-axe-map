#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regra única de publicação de campos sensíveis da camada.

A regra vive aqui, e não num script de limpeza avulso, para que o build e a
geração do payload da API a apliquem sempre — inclusive quando alguém refizer
a base meses depois sem saber que estes campos já foram retirados à mão.

Regras, com o motivo de cada uma:

- `ponto_referencia` nunca é publicado. O texto descreve o caminho até a casa
  ("depois do Cantinho da Viola") e não acrescenta nada ao mapa: o ponto já tem
  coordenada. Publicar a referência é publicar endereço por outro nome.

- `endereco` só é publicado quando a própria casa autorizou. A autorização é a
  registrada em `contribuicao.autorizacao` (começando por "sim") ou a fonte
  `contribuicao_casa`. Sem isso, o campo sai do registro.

- `geo_cnefe.cod_unico_endereco` é o código do endereço no CNEFE: quem tem a
  base do IBGE decodifica rua e número. Vale como endereço, e por isso sai. A
  procedência (`fonte`, `nivel`, `municipio`) permanece.

- Dentro de `contribuicao`, `representacao` e `itens_nao_publicados` às vezes
  citam, entre parênteses, o nome da pessoa que respondeu ou o ponto de
  referência que a própria lista manda não publicar. O parêntese com nome
  próprio, aspas ou número sai; o que explica a decisão ("sem autorização",
  "a casa pediu para não publicar") fica.
"""
import json
import re

PARENTESES = re.compile(r"\([^)]*\)")
ESPACO_ANTES_PONTUACAO = re.compile(r"\s+([,;.])")
ESPACOS = re.compile(r"\s{2,}")

# Palavra com inicial maiúscula no meio do parêntese: nome próprio.
NOME_PROPRIO = re.compile(r"\b[A-ZÀ-Ý][a-zà-ÿ]")
ASPAS = ("'", '"', "\u2018", "\u2019", "\u201c", "\u201d")

CAMPOS_COM_PARENTESES = ("representacao", "itens_nao_publicados")


def tem_autorizacao_endereco(props):
    """A mesma condição da interface (`temAutorizacaoEndereco` em index.html)."""
    contribuicao = props.get("contribuicao") or {}
    if contribuicao.get("autorizacao"):
        return True
    return "contribuicao_casa" in (props.get("fontes") or [])


def _parentese_identifica(conteudo):
    """Diz se o parêntese carrega nome próprio, aspas ou número."""
    if any(aspas in conteudo for aspas in ASPAS):
        return True
    if re.search(r"\d", conteudo):
        return True
    return bool(NOME_PROPRIO.search(conteudo))


def limpar_parenteses(texto):
    """Tira só os parênteses que identificam pessoa ou lugar, e arruma a pontuação."""
    saida = PARENTESES.sub(lambda m: "" if _parentese_identifica(m.group(0)) else m.group(0), texto)
    saida = ESPACO_ANTES_PONTUACAO.sub(r"\1", saida)
    return ESPACOS.sub(" ", saida).strip()


def sanitizar(props):
    """Aplica a regra a um registro. Devolve (props_novo, mudancas).

    Não altera o dicionário recebido: o chamador decide o que fazer com o
    resultado e com a lista de mudanças.
    """
    novo = json.loads(json.dumps(props))
    mudancas = []

    if "ponto_referencia" in novo:
        novo.pop("ponto_referencia")
        mudancas.append({"campo": "ponto_referencia", "acao": "removido",
                         "motivo": "referência de acesso nunca é publicada"})

    if novo.get("endereco") and not tem_autorizacao_endereco(novo):
        novo.pop("endereco")
        mudancas.append({"campo": "endereco", "acao": "removido",
                         "motivo": "sem autorização da casa"})

    geo = novo.get("geo_cnefe")
    if isinstance(geo, dict) and "cod_unico_endereco" in geo:
        geo.pop("cod_unico_endereco")
        mudancas.append({"campo": "geo_cnefe.cod_unico_endereco", "acao": "removido",
                         "motivo": "identificador de endereço exato no CNEFE"})

    contribuicao = novo.get("contribuicao")
    if isinstance(contribuicao, dict):
        for campo in CAMPOS_COM_PARENTESES:
            valor = contribuicao.get(campo)
            if isinstance(valor, str):
                limpo = limpar_parenteses(valor)
                if limpo != valor:
                    contribuicao[campo] = limpo
                    mudancas.append({"campo": "contribuicao." + campo, "acao": "editado",
                                     "motivo": "parênteses citavam nome de pessoa ou referência"})
            elif isinstance(valor, list):
                limpo, vistos = [], set()
                for item in valor:
                    item = limpar_parenteses(item) if isinstance(item, str) else item
                    if not item or item in vistos:
                        continue
                    vistos.add(item)
                    limpo.append(item)
                if limpo != valor:
                    contribuicao[campo] = limpo
                    mudancas.append({"campo": "contribuicao." + campo, "acao": "editado",
                                     "motivo": "parênteses citavam nome de pessoa ou referência"})

    return novo, mudancas

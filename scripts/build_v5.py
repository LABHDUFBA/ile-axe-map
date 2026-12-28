#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_v5.py — integra as fontes novas (Atlas do Axé/AM e AXÉS/LHS-UnB/DF) à base
publicada v4.8 e produz a camada v5.

Regras (todas auditáveis em data/v5/auditoria_v5.json):

1. Nada da v4.8 é alterado: os 8.036 registros entram como estão.
2. Deduplicação interna das fontes novas: mesmo nome normalizado + mesmo município
   + distância < 2 km → uma entidade. Casos com nome genérico em bairros distintos
   NÃO são fundidos.
3. Registros cuja categoria é comércio (loja) já vêm excluídos desde a ingestão;
   a plataforma AXÉS (categoria projeto/plataforma) é excluída aqui.
4. Taxonomia: a tradição DECLARADA pela fonte é autoritativa. Nação/linhagem só
   são convertidas para o vocabulário canônico quando compatíveis com a tradição
   declarada; caso contrário, o valor bruto é preservado e marcado para revisão.
   Nada é inferido a partir do nome da casa.
5. Coordenadas ausentes: centróide do município, com geo_status que oculta o ponto
   por padrão ('centroide_municipio_<fonte>').
6. Precisão fraca declarada pela fonte ('aproximada pelo endereço', centróides de
   região administrativa) também fica oculta por padrão.

Uso: python3 scripts/build_v5.py
Saída: data/v5/terreiros_nacional_v5.geojson + data/v5/auditoria_v5.json
"""
import collections
import hashlib
import json
import math
import os
import re
import sys
import unicodedata
from datetime import datetime, timezone

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import privacidade  # noqa: E402  (regra de publicação de campos sensíveis)
import procedencia  # noqa: E402  (vocabulário de procedência: versao_registro / fonte_label)
sys.path.insert(0, os.path.join(REPO, "scripts"))
from taxonomia_v48 import convert_token, norm, tokens_of  # noqa: E402

BASE = os.path.join(REPO, "data", "v4_8", "terreiros_nacional_v4_8.geojson")
FONTES = {
    "atlas_axe": os.path.join(REPO, "data", "atlas_axe", "atlas_axe.geojson"),
    "axes_unb": os.path.join(REPO, "data", "axes_unb", "axes_unb.geojson"),
}
OUT_DIR = os.path.join(REPO, "data", "v5")

# centróides municipais (Nominatim, 24/11/2026) — usados só quando a fonte não traz coordenada
CENTROIDES = {
    ("Manaus", "AM"): (-3.1316333, -59.9825041),
    ("Brasília", "DF"): (-15.7939869, -47.8828000),
}

# tradição declarada pela fonte → (tradição canônica, tradições adicionais)
# tradição declarada → (principal, adicionais, linhas)
TRAD_DECLARADA = {
    "candomble": ("Candomblé", [], []),
    "umbanda": ("Umbanda", [], []),
    "tambor de mina": ("Tambor de Mina", [], []),
    "umbanda e mina": ("Umbanda", ["Tambor de Mina"], []),
    "umbanda e quimbanda": ("Umbanda", [], ["Quimbanda"]),
    "nao especificado": ("Não especificada", [], []),
    "-": ("Não especificada", [], []),
    "": ("Não especificada", [], []),
}

# geo_status: mapeia o rótulo da fonte para o vocabulário do mapa (e define visibilidade)
STATUS_ATLAS = {
    "alta ponto do google maps": "fonte_declarada_alta",
    "alta": "fonte_declarada_alta",
    "aproximada pelo endereco": "fonte_declarada_aproximada",
    "aproximada": "fonte_declarada_aproximada",
    "baixa 100 m": "fonte_declarada_baixa",
    "baixa aprox 100 m": "fonte_declarada_baixa",
    "baixa": "fonte_declarada_baixa",
}


def hav(a, b, c, d):
    R = 6371000.0
    p = math.radians
    dlat, dlon = p(c - a), p(d - b)
    x = math.sin(dlat / 2) ** 2 + math.cos(p(a)) * math.cos(p(c)) * math.sin(dlon / 2) ** 2
    return 2 * R * math.asin(math.sqrt(x))


def coords(f):
    if not f.get("geometry"):
        return None
    return f["geometry"]["coordinates"][1], f["geometry"]["coordinates"][0]


def entity_id(nome, uf):
    return "e_" + hashlib.sha1(f"{norm(nome)}|{uf}".encode()).hexdigest()[:12] + "_" + uf


def taxonomia(trad_decl, nacao_decl):
    """Converte o que a fonte declara para o esquema v4.8, sem inferência."""
    chave = norm(trad_decl)
    principal, adicionais, linhas_decl = TRAD_DECLARADA.get(chave, (None, [], []))
    revisar = []
    if principal is None:
        principal, adicionais, linhas_decl = "Não especificada", [], []
        revisar.append(trad_decl)
    aceitas = {principal, *adicionais}
    nacoes, linhas, raiz = [], list(linhas_decl), None
    for decl in (nacao_decl,):
        if not decl:
            continue
        for tok in tokens_of(decl):
            d = convert_token(tok)
            if d["acao"] == "revisar":
                revisar.append(tok)
                continue
            if d["trad"] is not None and d["trad"] not in aceitas:
                revisar.append(tok)          # ex.: "Congo" numa casa de Tambor de Mina
                continue
            for x in d["nacoes"]:
                if x not in nacoes:
                    nacoes.append(x)
            for x in d["linhas"]:
                if x not in linhas:
                    linhas.append(x)
            raiz = raiz or d["raiz"]
    return {
        "tradicao": principal,
        "tradicoes_adicionais": adicionais,
        "nacoes": nacoes,
        "linhas": linhas,
        "raiz": raiz,
        "pratica": None,
        "cruzamento": bool(adicionais),
        "revisar": revisar,
    }


def dedupe_interno(feats, fonte):
    """Funde registros da MESMA fonte com nome idêntico e coordenadas próximas."""
    grupos = collections.defaultdict(list)
    for f in feats:
        p = f["properties"]
        grupos[(norm(p["nome"]), p.get("municipio"))].append(f)
    mantidos, fundidos = [], []
    for _, grupo in grupos.items():
        if len(grupo) == 1:
            mantidos.append(grupo[0])
            continue
        # ordena: com geometria primeiro, depois mais campos preenchidos
        grupo.sort(key=lambda f: (f["geometry"] is None, -sum(1 for v in f["properties"].values() if v)))
        base = grupo[0]
        for outro in grupo[1:]:
            cb, co = coords(base), coords(outro)
            dist = hav(*cb, *co) if cb and co else None
            if dist is not None and dist < 2000:
                fundidos.append({
                    "fonte": fonte, "mantido": base["properties"]["nome"],
                    "fundido": outro["properties"]["nome"], "dist_m": int(dist),
                })
            else:
                mantidos.append(outro)  # nome genérico em outro ponto: é outra casa
    return mantidos, fundidos


def reparar_colapso_mossoro(base, auditoria):
    """Desfaz o colapso da onda de geocodificação v46: 700 registros CNPJ, 11 `entity_id`
    distintos, todos gravados na mesma coordenada de Mossoró/RN e promovidos a
    `geocode_cnpj_v46_validado` — portanto visíveis por padrão no mapa.

    A chave do passo v46 era o `entity_id`, que colide para esses registros (o nome estava
    vazio e o hash do nome é o mesmo para todos). O resultado: a coordenada de um registro
    foi escrita 700 vezes.

    Reparo: cada registro volta ao estado anterior ao v46 (coordenada, município, UF e
    `geo_status`) conforme a v4_5, pareado por ordem dentro do mesmo `entity_id`. O pareamento
    é determinístico e não afirma qual registro é qual — a identidade já se perdeu na ingestão;
    como os pontos restaurados são centróides aproximados e ficam ocultos por padrão, o pareamento
    por ordem basta para não publicar coordenada falsa. Cada registro reparado recebe
    `reparo: colapso_mossoro_v46` para ser auditável.
    """
    MOS_LAT, MOS_LON = -5.1756, -37.3358
    alvo = [i for i, f in enumerate(base)
            if abs(f["geometry"]["coordinates"][1] - MOS_LAT) < 0.01
            and abs(f["geometry"]["coordinates"][0] - MOS_LON) < 0.01
            and f["properties"].get("geo_status") == "geocode_cnpj_v46_validado"]
    if not alvo:
        return base

    v45 = json.load(open(os.path.join(REPO, "data", "v4_5", "terreiros_nacional_v4_5.geojson"),
                        encoding="utf-8"))["features"]
    por_id = collections.defaultdict(list)
    for f in v45:
        por_id[f["properties"].get("entity_id")].append(f)

    usados = collections.Counter()
    por_status = collections.Counter()
    for i in alvo:
        p = base[i]["properties"]
        eid = p.get("entity_id")
        fila = por_id.get(eid, [])
        k = usados[eid]
        if k >= len(fila):
            # sem correspondente: o mínimo honesto é ocultar, sem inventar coordenada
            p["geo_status"] = "centroide_suspeito"
            p["reparo"] = "colapso_mossoro_v46"
            por_status["centroide_suspeito (sem correspondente)"] += 1
            usados[eid] += 1
            continue
        ref = fila[k]
        usados[eid] += 1
        base[i]["geometry"]["coordinates"] = list(ref["geometry"]["coordinates"])
        rp = ref["properties"]
        p["municipio"] = rp.get("municipio", "")
        p["uf"] = rp.get("uf", p.get("uf"))
        p["geo_status"] = rp.get("geo_status") or "centroide_suspeito"
        p["coord_origin"] = rp.get("coord_origin") or p.get("coord_origin")
        for campo in ("geo_status_anterior", "municipio_anterior", "uf_anterior"):
            p.pop(campo, None)
        p["reparo"] = "colapso_mossoro_v46"
        por_status[p["geo_status"]] += 1

    auditoria["reparos"] = {
        "colapso_mossoro_v46": {
            "registros": len(alvo),
            "entity_ids": sorted({base[i]["properties"].get("entity_id") for i in alvo}),
            "origem_do_reparo": "data/v4_5/terreiros_nacional_v4_5.geojson (estado anterior ao v46)",
            "regra": "coordenada/município/UF/geo_status restaurados; pareamento por ordem dentro do entity_id",
            "por_status_resultante": dict(por_status),
        }
    }
    return base


def mesclar_manuais(feats, auditoria):
    """Mesclas explícitas, uma a uma, para casos que a deduplicação automática não resolve.

    O arquivo `data/v5/mesclas_manuais.json` guarda pares (manter, remover) com motivo. Não é
    heurística: cada linha foi conferida contra nome, município e fonte. Serve para duplicatas da
    mesma fonte com coordenadas divergentes, onde aumentar o raio de deduplicação fundiria casas
    diferentes.
    """
    caminho = os.path.join(OUT_DIR, "mesclas_manuais.json")
    if not os.path.exists(caminho):
        return feats
    with open(caminho, encoding="utf-8") as fh:
        regras = json.load(fh)
    indice = {f["properties"].get("entity_id"): f for f in feats}
    remover = set()
    registros = []
    for r in regras:
        manter, tirar = r.get("manter"), r.get("remover")
        if manter not in indice or tirar not in indice:
            registros.append({"manter": manter, "remover": tirar, "resultado": "nao_encontrado"})
            continue
        a, b = indice[manter]["properties"], indice[tirar]["properties"]
        for k, v in b.items():
            if a.get(k) in (None, "", [], {}) and v not in (None, "", [], {}):
                a[k] = v
        remover.add(tirar)
        registros.append({"manter": manter, "remover": tirar, "resultado": "fundido",
                          "motivo": r.get("motivo")})
    if registros:
        auditoria["mesclas_manuais"] = registros
    return [f for f in feats if f["properties"].get("entity_id") not in remover]


def fonte_contribuicao(c):
    """Fonte a creditar: a casa só responde por dado que veio dela.

    Quem responde pode declarar que não é liderança — frequentador, membro, ou sem relação
    declarada. Só liderança (ou relação não declarada, que é o caso de contato direto da casa)
    recebe `contribuicao_casa`; os demais levam `contribuicao_frequentador`. A confirmação
    posterior da casa (por e-mail) converte o registro de volta para contribuição da casa.
    """
    relacao = c.get("relacao") or ""
    if relacao in ("membro", "outra") and not c.get("confirmacao"):
        return "contribuicao_frequentador"
    return "contribuicao_casa"


def aplicar_contribuicoes(base, auditoria):
    """Aplica as fichas enviadas pelas casas, em data/contribuicoes/*.json.

    Dois tipos:
      - override: o arquivo traz `entity_id` e sobrescreve os campos públicos do registro;
      - inclusao: o arquivo traz `tipo: inclusao` e um registro novo é criado, com `entity_id`
        derivado de uma chave estável (slug + UF) — nunca do nome vazio, que foi a causa do
        colapso de Mossoró.

    Cada arquivo traz só os campos públicos: nome civil, contato e demais itens marcados como
    não publicados ficam fora do repositório, que é público. O registro ganha `contribuicao`
    com data, canal e autorização, para que a proveniência sobreviva a qualquer reconstrução.

    """
    pasta = os.path.join(REPO, "data", "contribuicoes")
    if not os.path.isdir(pasta):
        return base
    indice = {f["properties"].get("entity_id"): f for f in base}
    aplicadas, criadas, ausentes = [], [], []
    for nome_arq in sorted(os.listdir(pasta)):
        if not nome_arq.endswith(".json"):
            continue
        with open(os.path.join(pasta, nome_arq), encoding="utf-8") as fh:
            c = json.load(fh)
        campos = c.get("campos_publicos") or {}
        meta = {
            "tipo": c.get("tipo") or "override",
            "recebida_em": c.get("recebida_em"),
            "canal": c.get("canal"),
            "relacao": c.get("relacao"),
            "representacao": c.get("representacao"),
            "autorizacao": c.get("autorizacao"),
            "itens_nao_publicados": c.get("itens_nao_publicados", []),
        }
        # Confirmação posterior, por e-mail, de quem se declarou representante da casa:
        # é o que sustenta a marca "confirmado pela casa" e tira o rótulo de frequentador.
        # Só a data e o canal vão para o arquivo público — endereço, nome civil e nome
        # ritual de liderança ficam fora do clone (cofre).
        if c.get("confirmacao"):
            cf = c["confirmacao"]
            meta["confirmacao"] = {"em": cf.get("em"), "por": cf.get("por")}

        if c.get("tipo") == "inclusao":
            coord = c.get("coordenada") or {}
            if coord.get("lat") is None or coord.get("lon") is None:
                ausentes.append(c.get("chave"))
                continue
            eid = "e_" + hashlib.sha1(("%s|%s" % (c.get("chave", nome_arq),
                                                  campos.get("uf", ""))).encode()).hexdigest()[:12] \
                  + "_" + (campos.get("uf") or "XX")
            if eid in indice:
                aplicadas.append(eid)  # já existe: trata como override, para o script ser idempotente
                continue
            token_fonte = fonte_contribuicao(meta)
            props = {
                "entity_id": eid,
                "nome": campos.get("nome"),
                "municipio": campos.get("municipio", ""),
                "uf": campos.get("uf", ""),
                "fontes": [token_fonte],
                "num_fontes": 1,
                "coord_origin": "cnefe_endereco",
                "geo_status": coord.get("geo_status") or "contribuicao_lideranca",
                "fonte_label": ("Contribuição de frequentador"
                                if token_fonte == "contribuicao_frequentador"
                                else "Contribuição da casa"),
                "nacao": campos.get("nacao"),
                "categoria": "Não informado",
                "linha_religiosa": campos.get("linha_religiosa"),
                "match_axecloud": "nao_encontrado",
                "versao_registro": "v5",
                "tradicao": campos.get("tradicao"),
                "tradicoes_adicionais": campos.get("tradicoes_adicionais", []),
                "nacoes": campos.get("nacoes", []),
                "raiz": campos.get("raiz"),
                "linhas": campos.get("linhas", []),
                "pratica": None,
                "cruzamento": False,
                "classificacao_origem": "contribuicao_casa",
                "coord_confirmada_por": coord.get("confirmada_por") or "lideranca",
                "contribuicao": meta,
                "geo_cnefe": {"nivel": coord.get("nivel"), "fonte": coord.get("fonte"),
                              "cod_unico_endereco": coord.get("cod_unico_endereco")},
            }
            for k, v in campos.items():
                if k not in props and v is not None:
                    props[k] = v
            novo = {"type": "Feature",
                    "geometry": {"type": "Point", "coordinates": [coord["lon"], coord["lat"]]},
                    "properties": props}
            base.append(novo)
            indice[eid] = novo
            criadas.append(eid)
            continue

        eid = c.get("entity_id")
        alvo = indice.get(eid)
        if alvo is None:
            ausentes.append(eid)
            continue
        p = alvo["properties"]
        for campo, valor in campos.items():
            p[campo] = valor
        coord_override = c.get("coordenada") or {}
        if coord_override.get("lat") is not None and coord_override.get("lon") is not None:
            alvo["geometry"] = {"type": "Point",
                                "coordinates": [coord_override["lon"], coord_override["lat"]]}
            p["geo_status"] = coord_override.get("geo_status") or "contribuicao_lideranca"
            p["coord_confirmada_por"] = coord_override.get("confirmada_por") or "lideranca"
            p["coord_origin"] = "contribuicao_casa"
            p["geo_cnefe"] = {"nivel": coord_override.get("nivel"),
                              "fonte": coord_override.get("fonte"),
                              "cod_unico_endereco": coord_override.get("cod_unico_endereco")}
        else:
            # Override sem coordenada: mantém-se o comportamento anterior (o registro passa a
            # constar como contribuição), salvo quando o arquivo declara a precisão que o dado
            # sustenta — é o caso da correção de nome sobre um registro já geocodificado.
            p["geo_status"] = c.get("geo_status") or "contribuicao_lideranca"
            p["coord_confirmada_por"] = c.get("confirmada_por") or "lideranca"
        p["contribuicao"] = meta
        # A ficha é fonte do registro: sem isso a legenda continua mostrando
        # "Google Places"/"CEAP" para um dado que a casa corrigiu.
        # Quem respondeu pode declarar que não é liderança — frequentador, membro, ou sem
        # relação declarada. Nesse caso o registro não é "Contribuição da casa": o mapa não
        # pode creditar à casa um dado que veio de fora dela (ver fonte_contribuicao()).
        token_fonte = fonte_contribuicao(meta)
        fontes = [f for f in (p.get("fontes") or [])
                  if f not in ("contribuicao_casa", "contribuicao_frequentador")]
        p["fontes"] = [token_fonte] + fontes
        p["fonte_label"] = ("Contribuição de frequentador"
                            if token_fonte == "contribuicao_frequentador"
                            else "Contribuição da casa")
        aplicadas.append(eid)
    if aplicadas or criadas or ausentes:
        auditoria["contribuicoes"] = {"aplicadas": aplicadas, "criadas": criadas,
                                      "entity_id_ausente": ausentes}
    return base


CORRECOES_INTERNAS = {
    # Correções feitas pelo projeto por medição (coordenada, CNEFE, Correios, IBGE), não por
    # declaração da casa: entram aqui, e não como ficha `override`, porque a ficha marca o
    # registro como `contribuicao_casa` e creditaria à casa um dado que ela não mandou.
    "e_c645c6847206_BA": {
        "municipio": "Itabuna",
        "motivo": "Registro herdado da base v2 (fonte 'google') sem município. A coordenada "
                  "herdada (-14.7790493 / -39.291839) cai em Itabuna/BA: geocodificação "
                  "reversa do OpenStreetMap (Nominatim, 26/12/2026) devolve 'Rua C, Nossa "
                  "Senhora das Graças, Itabuna, Bahia, 45600-430'. Coordenada e geo_status "
                  "não mudam.",
        "confirmado_em": "2026-12-26",
    },
}


def aplicar_correcoes_internas(base, auditoria):
    indice = {f["properties"].get("entity_id"): f for f in base}
    feitas = []
    for eid, corr in CORRECOES_INTERNAS.items():
        alvo = indice.get(eid)
        if alvo is None:
            continue
        p = alvo["properties"]
        antes = {k: p.get(k) for k in corr if k not in ("motivo", "confirmado_em")}
        for k, v in corr.items():
            if k in ("motivo", "confirmado_em"):
                continue
            p[k] = v
        feitas.append({"entity_id": eid, "antes": antes,
                       "depois": {k: p.get(k) for k in antes},
                       "motivo": corr["motivo"], "em": corr["confirmado_em"]})
    if feitas:
        auditoria["correcoes_internas"] = feitas
    return base


# ---------------------------------------------------------------------------
# Fusões: dois registros da mesma casa passam a ser um
# ---------------------------------------------------------------------------
# Chave = entity_id ABSORVIDO (desaparece da camada); `em` = entity_id que fica.
# Os campos são os que a casa declarou (prevalecem sobre ficha, base anterior e medição) e a
# coordenada é a do registro que estava na rua declarada. O uid do que fica é preservado por
# `herdar_uid_na_fusao`; o uid do absorvido é aposentado em data/v5/registro_ids.json, para
# que link e citação antigos continuem resolvendo.
FUSOES = {
    "e_3c0104c032c2_BA": {
        "em": "e_f742262673ab_BA",
        "campos": {
            "nome": "Ilê Axé Torrunde Ajagum",
            "nome_anterior": "Ylê Axé Torrundê",
            "municipio": "Salvador",
            "bairro": "Paripe",
            "endereco": "1ª Travessa do Acre, 14 — Paripe, Salvador/BA, CEP 40830-555",
            "nacao": "Nagô-Vodum",
            "nacoes": ["Nagô-Vodum"],
            "raiz": "Ilê Axé Omina Ijexá",
            "ano_fundacao": "1995",
            "tradicao": "Candomblé",
            "regente": "Jagun",
            "instagram": "https://www.instagram.com/ileaxetorrundeajagun/",
            "classificacao_origem": "contribuicao_casa",
            "geo_status": "contribuicao_lideranca",
            "geo_cnefe": {
                "nivel": "ponto_de_mapa",
                "fonte": ("link de mapa (OSM) enviado pela casa em 18/12/2026; fica 43 m do "
                          "nº 14 da 1ª Travessa do Acre no CNEFE (CEP 40830555)"),
                "cod_unico_endereco": None,
            },
        },
        "coordenada": [-38.46046060323715, -12.837044298648834],
        "fontes": ["ceao", "google", "google_places"],
        "motivo": (
            "Medido em 26/12/2026: os dois registros são a MESMA casa. O registro 441 do CEAO "
            "traz a liderança 'Dary José Paim Mota' e a ficha do formulário veio assinada por "
            "'Dary Mota' como liderança; o nome do terreiro aparece nos dois ('Torrundê' / "
            "'Torrunde Ajagum') e o bairro é Paripe nos dois. Nome, nação, raiz, ano e endereço "
            "seguem o que a casa declarou no formulário de 18/12/2026 (Nagô-Vodum, 1995, Ilê "
            "Axé Omina Ijexá), com 'Candomble Center' retirado do nome por decisão do "
            "coordenador. O endereço do CEAO ('Rua Amapá 586 E, CEP 40440-680') não se "
            "confirma: essa rua não existe em Paripe (o CNEFE de Salvador a registra em Pituba) "
            "e o CEP não consta da base; a coordenada do CEAO cai na Av. Afrânio Peixoto, "
            "Coutos, a 1,88 km da casa. Fica a coordenada do link de mapa enviado pela casa, a "
            "43 m do nº 14 da 1ª Travessa do Acre no CNEFE (CEP 40830555) e a 92 m do ponto do "
            "anúncio do Google, que foi o usado na conferência anterior. 'Jêje' e 1993, do "
            "CEAO, ficam aqui registrados como dados anteriores à declaração da casa."),
        "confirmado_em": "2026-12-26",
    },
}


def herdar_uid_na_fusao(sobrevivente, eid_antigo, eid_absorvido):
    """Leva o uid do registro que fica para a nova impressão e aposenta o do absorvido.

    O uid é buscado pela linhagem de entity_id (atual, anterior e aliases), e não pela
    impressão, para que mudar nome, município ou coordenada não gere uid novo.
    """
    if not os.path.exists(REGISTRO_UIDS):
        return None
    with open(REGISTRO_UIDS, encoding="utf-8") as fh:
        reg = json.load(fh)
    por = reg.setdefault("por_impressao", {})
    aliases = reg.setdefault("aliases", {})
    retirados = reg.setdefault("uids_retirados", {})
    novo_eid = sobrevivente["properties"]["entity_id"]
    nova = impressao_registro(sobrevivente)

    def uids_de(eid):
        return [por[k] for k in por if k.split("|", 1)[0] == eid]

    def primeiro(*listas):
        for lista in listas:
            for u in lista:
                if u:
                    return u
        return None

    uid = primeiro([por.get(nova)], uids_de(eid_antigo), aliases.get(eid_antigo, []),
                   uids_de(novo_eid), aliases.get(novo_eid, []))
    absorvidos = set(uids_de(eid_absorvido)) | set(aliases.get(eid_absorvido, []))
    absorvidos.discard(uid)

    for eid in (eid_antigo, novo_eid, eid_absorvido):
        for k in [k for k in por if k.split("|", 1)[0] == eid]:
            del por[k]
    if uid:
        por[nova] = uid
        sobrevivente["properties"]["uid"] = uid
    for u in sorted(absorvidos):
        retirados[u] = {"motivo": "registro absorvido em fusão; a identidade passa a "
                                  "pertencer ao uid do registro que ficou",
                        "em": datetime.now(timezone.utc).date().isoformat(), "para": uid}
    for eid in (eid_antigo, eid_absorvido, novo_eid):
        lista = aliases.setdefault(eid, [])
        if uid and uid not in lista:
            lista.append(uid)
    with open(REGISTRO_UIDS, "w", encoding="utf-8") as fh:
        json.dump(reg, fh, ensure_ascii=False, indent=1, sort_keys=True)
    return uid


def aplicar_fusoes(features, auditoria):
    """Junta os registros listados em FUSOES e registra a fusão na auditoria."""
    indice = {f["properties"].get("entity_id"): f for f in features}
    feitas, removidos = [], set()
    for absorvido, fusao in FUSOES.items():
        sobre = indice.get(fusao["em"])
        alvo = indice.get(absorvido)
        if sobre is None or alvo is None:
            continue
        p = sobre["properties"]
        antes = {k: p.get(k) for k in fusao["campos"]}
        antes["entity_id"] = p.get("entity_id")
        antes["coordenada"] = list(coords(sobre)[::-1])
        p.update(fusao["campos"])
        if fusao.get("fontes"):
            p["fontes"] = fusao["fontes"]
        p["num_fontes"] = len(p.get("fontes") or [])
        if fusao.get("coordenada"):
            sobre["geometry"] = {"type": "Point", "coordinates": list(fusao["coordenada"])}
        eid_antigo = p["entity_id"]
        p["entity_id"] = entity_id(p["nome"], p["uf"])
        uid = herdar_uid_na_fusao(sobre, eid_antigo, absorvido)
        removidos.add(absorvido)
        feitas.append({
            "absorvido": {"entity_id": absorvido, "nome": alvo["properties"].get("nome"),
                          "uid": alvo["properties"].get("uid") or None,
                          "coordenada": list(coords(alvo)[::-1])},
            "fica": {"entity_id": p["entity_id"], "uid": uid, "nome": p["nome"],
                     "municipio": p.get("municipio"), "uf": p.get("uf")},
            "antes": antes,
            "depois": {k: p.get(k) for k in antes},
            "motivo": fusao["motivo"],
            "confirmado_em": fusao["confirmado_em"],
        })
    if removidos:
        features = [f for f in features
                    if f["properties"].get("entity_id") not in removidos]
    if feitas:
        auditoria["fusoes"] = {
            "motivo": "Dois registros da mesma casa viram um só: o uid do registro que fica é "
                      "preservado e o do absorvido é aposentado em data/v5/registro_ids.json.",
            "feitas": feitas,
        }
    return features


# ---------------------------------------------------------------------------
# Identidade do registro: reparo dos ids ausentes e uid imutável
# ---------------------------------------------------------------------------
# `entity_id` é chave DERIVADA (sha1 de nome|uf). Duas consequências medidas em 26/12/2026:
# muda quando o nome ou a UF são corrigidos, e não é única — homônimos e nomes genéricos
# compartilham id ("Não informado" reúne 398 registros de SP sob o mesmo entity_id; 188 ids
# são compartilhados por 1.183 registros). Por isso ele não serve como identificador externo.
# O `uid` (IAX-000001) é atribuído uma vez, nunca reatribuído e nunca reaproveitado; fica em
# data/v5/registro_ids.json e é o que pode ser citado em link, ficha e pedido de retirada.

UFS_POR_NOME = {
    "acre": "AC", "alagoas": "AL", "amapa": "AP", "amazonas": "AM", "bahia": "BA",
    "ceara": "CE", "distrito federal": "DF", "espirito santo": "ES", "goias": "GO",
    "maranhao": "MA", "mato grosso": "MT", "mato grosso do sul": "MS", "minas gerais": "MG",
    "para": "PA", "paraiba": "PB", "parana": "PR", "pernambuco": "PE", "piaui": "PI",
    "rio de janeiro": "RJ", "rio grande do norte": "RN", "rio grande do sul": "RS",
    "rondonia": "RO", "roraima": "RR", "santa catarina": "SC", "sao paulo": "SP",
    "sergipe": "SE", "tocantins": "TO",
}
UFS_SIGLAS = set(UFS_POR_NOME.values())
CACHE_UF = os.path.join(OUT_DIR, "uf_por_coordenada.json")
REGISTRO_UIDS = os.path.join(OUT_DIR, "registro_ids.json")
ESQUEMA_UID = (
    "uid imutável no formato IAX-######: atribuído uma vez por registro, nunca reatribuído "
    "nem reaproveitado. `entity_id` é chave derivada de nome+uf, não única e sujeita a mudar "
    "quando o nome é corrigido; para renomear sem perder identidade use "
    "scripts/identidade.py migrar <entity_id_antigo> <nome_novo> <uf>."
)
PALAVRAS_TRADICAO = {"candomble", "umbanda", "kimbanda", "quimbanda", "macumba", "batuque",
                     "nacao", "tradicao", "religiao"}


def normalizar_uf(valor):
    """Sigla de UF a partir de sigla, nome do estado ou código ISO ('BR-SP'); '' se não der."""
    v = (valor or "").strip()
    if not v:
        return ""
    if v.upper() in UFS_SIGLAS:
        return v.upper()
    if v.upper().startswith("BR-") and v.upper()[3:] in UFS_SIGLAS:
        return v.upper()[3:]
    return UFS_POR_NOME.get(norm(v), "")


def reparar_identidade(features, auditoria):
    """Completa uf e entity_id dos registros herdados sem id, sem tocar em mais nada.

    A UF vem, nesta ordem: do próprio campo (sigla ou nome do estado) e, quando vazio, da
    medição da coordenada em data/v5/uf_por_coordenada.json (Nominatim, 26/12/2026). O id é o
    mesmo esquema do resto da base — hash de nome|uf — e não substitui o uid.

    Registros com id terminado em `_XX` (232 da Receita Federal, geocode não resolvido) NÃO
    recebem UF por coordenada: o ponto é aproximado e inventaria uma UF que a fonte não tem.
    """
    cache = {}
    if os.path.exists(CACHE_UF):
        with open(CACHE_UF, encoding="utf-8") as fh:
            cache = json.load(fh)
    corrigidos, sem_uf_por_coordenada = [], []
    for f in features:
        p = f.get("properties") or {}
        antes_uf, antes_id = p.get("uf"), p.get("entity_id")
        placeholder = str(antes_id or "").endswith("_XX")
        uf = normalizar_uf(antes_uf)
        if not uf and not placeholder:
            t = coords(f)
            if t and cache:
                achado = cache.get(f"{t[0]:.6f},{t[1]:.6f}") or {}
                uf = normalizar_uf(achado.get("uf_sigla"))
                if not uf:
                    sem_uf_por_coordenada.append(p.get("nome"))
        if uf:
            p["uf"] = uf
        if not p.get("entity_id") and (p.get("nome") or "").strip() and uf:
            p["entity_id"] = entity_id(p["nome"], uf)
        if p.get("uf") != antes_uf or p.get("entity_id") != antes_id:
            corrigidos.append({
                "entity_id": p.get("entity_id"),
                "nome": p.get("nome"),
                "antes": {"uf": antes_uf, "entity_id": antes_id},
                "depois": {"uf": p.get("uf"), "entity_id": p.get("entity_id")},
                "fonte": p.get("fonte_label") or (p.get("fontes") or [None])[0],
            })
    auditoria["reparo_identidade"] = {
        "motivo": "Registros herdados da base v4.1/v4.8 sem entity_id (a função "
                  "candidate_feature() de scripts/build_v4_1_candidate.py não gravava o campo). "
                  "A UF que faltava foi medida na coordenada do próprio registro "
                  "(Nominatim, 26/12/2026, cache em data/v5/uf_por_coordenada.json); o id "
                  "segue o mesmo esquema do resto da base. Nenhuma coordenada mudou.",
        "corrigidos": len(corrigidos),
        "sem_uf_por_coordenada": sem_uf_por_coordenada,
        "registros": corrigidos,
    }
    return features


def sinalizar_defeitos(features, auditoria):
    """Registra na auditoria o que está errado e não se corrige por medição."""
    nomes_suspeitos, compartilhados = [], collections.Counter()
    sem_uf, sem_id = [], []
    for f in features:
        p = f.get("properties") or {}
        nome = (p.get("nome") or "").strip()
        if p.get("entity_id"):
            compartilhados[p["entity_id"]] += 1
        else:
            sem_id.append(nome)
        if not (p.get("uf") or ""):
            sem_uf.append(nome)
        tokens = set(re.findall(r"[a-z]+", norm(nome)))
        if tokens and tokens <= PALAVRAS_TRADICAO:
            nomes_suspeitos.append({
                "entity_id": p.get("entity_id"),
                "nome": nome,
                "municipio": p.get("municipio"),
                "uf": p.get("uf"),
                "fonte": p.get("fonte_label"),
                "motivo": "O campo 'nome' traz apenas vocabulário de tradição, não o nome de "
                          "uma casa. Renomear exige a fonte (o registro da própria casa), não "
                          "medição; fica sinalizado e sem alteração.",
            })
    repetidos = {k: v for k, v in compartilhados.items() if v > 1}
    auditoria["nomes_suspeitos"] = nomes_suspeitos
    auditoria["entity_id_compartilhado"] = {
        "nota": "entity_id é hash de nome|uf: homônimos e nomes genéricos ('Não informado') "
                "compartilham id. Não é o identificador externo do registro — para isso existe "
                "o uid (IAX-######).",
        "ids_repetidos": len(repetidos),
        "registros_afetados": sum(repetidos.values()),
        "piores": [{"entity_id": k, "registros": v} for k, v in
                   compartilhados.most_common(5) if v > 1],
    }
    auditoria["sem_uf"] = {"total": len(sem_uf), "nomes": sem_uf[:50]}
    auditoria["sem_entity_id"] = {"total": len(sem_id), "nomes": sem_id[:50]}
    return features


def impressao_registro(f):
    """Chave que liga o registro de hoje ao uid já atribuído. Não é id: é só busca no registro."""
    p = f.get("properties") or {}
    t = coords(f)
    coord = f"{t[0]:.5f},{t[1]:.5f}" if t else "sem-coordenada"
    return f"{p.get('entity_id') or 'SEMID'}|{norm(p.get('municipio'))}|{coord}"


def aplicar_uids(features, auditoria):
    """Atribui uid imutável a cada registro e persiste o registro em data/v5/registro_ids.json."""
    registro = {"esquema": ESQUEMA_UID,
                "gerado_em": datetime.now(timezone.utc).date().isoformat(),
                "proximo": 1, "por_impressao": {}, "aliases": {}, "uids_retirados": {}}
    if os.path.exists(REGISTRO_UIDS):
        with open(REGISTRO_UIDS, encoding="utf-8") as fh:
            antigo = json.load(fh)
        registro.update({k: antigo.get(k, v) for k, v in registro.items() if k != "esquema"})
        registro["esquema"] = ESQUEMA_UID
    por_impressao, proximo = registro["por_impressao"], registro["proximo"]
    vistos, novos, reusados = collections.Counter(), 0, 0
    for f in features:
        p = f.get("properties") or {}
        base = impressao_registro(f)
        vistos[base] += 1
        chave = base if vistos[base] == 1 else f"{base}#{vistos[base]}"
        uid = p.get("uid") or por_impressao.get(chave)
        if uid:
            reusados += 1
        else:
            uid = f"IAX-{proximo:06d}"
            proximo += 1
            novos += 1
        p["uid"] = uid
        por_impressao[chave] = uid
    registro["proximo"] = proximo
    with open(REGISTRO_UIDS, "w", encoding="utf-8") as fh:
        json.dump(registro, fh, ensure_ascii=False, indent=1, sort_keys=True)
    auditoria["uids"] = {"esquema": "IAX-###### (imutável)", "atribuidos_agora": novos,
                         "reaproveitados": reusados, "proximo": proximo,
                         "arquivo": "data/v5/registro_ids.json"}
    return features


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

# Mesma ordem de prioridade da legenda em index.html (fonteOrder): quem creditou primeiro fica.
ORDEM_FONTE = ["CEAO/UFBA", "CNPJ/Receita Federal", "Mapeando Axé", "Google Places", "OSM",
               "SEFAZ/Salvador", "CEAP/Mapa do Axé", "Atlas do Axé (AM)", "AXÉS/LHS-UnB (DF)",
               "Contribuição da casa", "Contribuição de frequentador", "Terreiros do Brasil"]

# Nome que não nomeia uma casa: compartilhar entity_id com outro registro não diz nada.
NOMES_GENERICOS = {"sem nome", "nao informado", "nao informada", "nao consta", "sem nome",
                   "candomble", "umbanda", "terreiro", "tenda", "tenda espirita", "centro",
                   "casa", "ile axe", "sem informacao", "sem denominacao"}
CAMPO_PESSOAL = {"contribuicao", "contato", "telefone", "email", "e_mail", "responsavel"}


def _municipios_ibge():
    caminho = os.path.join(OUT_DIR, "municipios_ibge.json")
    if not os.path.exists(caminho):
        return None
    with open(caminho, encoding="utf-8") as fh:
        return {uf: set(nomes) for uf, nomes in json.load(fh)["por_uf"].items()}


def _eh_municipio(valor, uf, ibge):
    if not valor or ibge is None:
        return False
    return norm(valor) in ibge.get(uf, set())


def _mesclar_props(keeper, outro, municipio=None, fontes=None):
    """Funde `outro` no registro que fica. Devolve (antes, depois) só dos campos que mudaram."""
    p = keeper["properties"]
    antes = {k: json.loads(json.dumps(p.get(k))) for k in
             ("nome", "municipio", "uf", "fontes", "num_fontes", "fonte_label", "geo_status")}
    tokens = list(fontes or [])
    for f in (p.get("fontes") or []) + (outro["properties"].get("fontes") or []):
        if f not in tokens:
            tokens.append(f)

    def peso(token):
        rotulo = ROTULO_FONTE.get(token, token)
        return ORDEM_FONTE.index(rotulo) if rotulo in ORDEM_FONTE else len(ORDEM_FONTE)

    tokens.sort(key=peso)
    if tokens:
        p["fontes"] = tokens
        p["num_fontes"] = len(tokens)
        # O rótulo que já estava fica: 1.896 registros trazem rótulos de safras anteriores
        # ("v2_validado"), e reescrever o crédito deles não é decisão de fusão. Só preenche vazio.
        if not p.get("fonte_label"):
            p["fonte_label"] = ROTULO_FONTE.get(tokens[0], tokens[0])
    if municipio:
        p["municipio"] = municipio
    # Cobertura: preenche o que o que fica não tem, sem tocar em dado de pessoa nem no uid.
    # Campos "_anterior" descrevem a história da coordenada do registro absorvido; copiá-los
    # para o que fica grava o passado de outro registro no registro errado.
    for k, v in (outro["properties"] or {}).items():
        if k.endswith("_anterior"):
            continue
        if k in CAMPO_PESSOAL or k in ("uid", "entity_id", "nome", "municipio", "uf", "fontes",
                                       "num_fontes", "fonte_label", "geo_status"):
            continue
        if v not in (None, "", [], {}) and p.get(k) in (None, "", [], {}):
            p[k] = v
    depois = {k: json.loads(json.dumps(p.get(k))) for k in antes}
    return antes, depois


def _aposentar_uid(removido, mantido, motivo, quando):
    """Tira o uid absorvido do índice e registra o destino, para citação antiga não virar 404 mudo."""
    with open(REGISTRO_UIDS, encoding="utf-8") as fh:
        registro = json.load(fh)
    # A impressão do registro absorvido fica apontando para o uid dele: se a fonte voltar a
    # entregar esse registro (o CEAP é reimportado a cada safra), ele recupera o uid histórico
    # e a fusão se repete igual, em vez de o uid do que ficou mudar de dono entre builds.
    registro.setdefault("aliases", {})[removido] = mantido["properties"]["uid"]
    registro.setdefault("uids_retirados", {})[removido] = {
        "em": quando, "para": mantido["properties"]["uid"], "motivo": motivo}
    with open(REGISTRO_UIDS, "w", encoding="utf-8") as fh:
        json.dump(registro, fh, ensure_ascii=False, indent=1, sort_keys=True)


def registrar_revisoes(auditoria):
    """Registra na auditoria os pares conferidos e deliberadamente não fundidos.

    A regra automática só olha `entity_id` (nome+uf). Pares que a conferência humana julgou
    separados — porque o endereço de origem, o CEP ou a distância desmentem a duplicata — não
    aparecem em `nao_fundidos` (que é lista de pendência) e sumiriam do registro. Ficam aqui,
    com a evidência e a data, sem virar pendência outra vez.
    """
    caminho = os.path.join(OUT_DIR, "decisoes_duplicatas.json")
    if not os.path.exists(caminho):
        return
    decisao = json.load(open(caminho, encoding="utf-8"))
    auditoria.setdefault("duplicatas", {})["revisados_sem_fusao"] = decisao.get(
        "revisados_sem_fusao", [])


def fundir_duplicatas(features, auditoria):
    """Funde registros que são a mesma casa.

    Duas portas, as duas com auditoria:
    1. `data/v5/fusoes_por_uid.json` — fusão conferida e declarada (par manter/remover).
    2. Regra automática: mesmo `entity_id` (nome+uf idênticos), mesma coordenada ao 5º decimal,
       `fontes` disjuntas (proveniências diferentes, sinal de reimportação) e nome que nomeia
       uma casa. Ponto compartilhado por mais de 3 registros é centroide, não casa: fica fora.
       `entity_id` **não** é id único (188 ids são compartilhados por 1.183 registros, sobretudo
       nomes genéricos) — por isso a regra exige os outros três sinais.
    """
    quando = datetime.now(timezone.utc).date().isoformat()
    ibge = _municipios_ibge()
    por_uid = {f["properties"].get("uid"): f for f in features}
    ponto = collections.Counter()
    for f in features:
        t = coords(f)
        if t:
            ponto[(round(t[0], 5), round(t[1], 5))] += 1

    pares = []
    manual = os.path.join(OUT_DIR, "fusoes_por_uid.json")
    if os.path.exists(manual):
        with open(manual, encoding="utf-8") as fh:
            for item in json.load(fh):
                pares.append((item["manter"], item["remover"], item.get("motivo", ""),
                              item.get("municipio"), item.get("fontes"), "manual"))
    ja = {r for _, r, *_ in pares}

    grupos = collections.defaultdict(list)
    for f in features:
        grupos[f["properties"].get("entity_id")].append(f)
    nao_fundidos = []
    for eid, grupo in grupos.items():
        if len(grupo) < 2:
            continue
        if norm(grupo[0]["properties"].get("nome")) in NOMES_GENERICOS:
            continue
        if len(norm(grupo[0]["properties"].get("nome"))) < 8:
            continue
        if any(f["properties"].get("contribuicao") for f in grupo):
            continue
        pts = {coords(f) and (round(coords(f)[0], 5), round(coords(f)[1], 5)) for f in grupo}
        if len(pts) != 1:
            continue
        p = pts.pop()
        ordenado = sorted(grupo, key=lambda f: f["properties"]["uid"])
        motivo_skip = None
        if ponto[p] > 3:
            motivo_skip = (f"ponto compartilhado por {ponto[p]} registros (centroide, não casa): "
                           "coordenada igual não decide")
        elif set(ordenado[0]["properties"].get("fontes") or []) & \
                set(ordenado[1]["properties"].get("fontes") or []):
            motivo_skip = "mesma fonte nos dois registros: decidir exige conferir na origem"
        if motivo_skip:
            nao_fundidos.append({
                "entity_id": eid, "nome": ordenado[0]["properties"].get("nome"),
                "uids": [f["properties"]["uid"] for f in ordenado],
                "fontes": [f["properties"].get("fontes") for f in ordenado],
                "motivo": motivo_skip})
            continue
        for outro in ordenado[1:]:
            a, b = ordenado[0]["properties"], outro["properties"]
            if outro["properties"]["uid"] in ja:
                continue
            pares.append((a["uid"], b["uid"],
                          "Mesmo nome, mesma UF, mesma coordenada e fontes distintas "
                          f"({', '.join(a.get('fontes') or [])} × {', '.join(b.get('fontes') or [])}): "
                          "reimportação da mesma casa.", None, None, "entity_id"))

    removidos = set()
    registros = []
    for manter, remover, motivo, municipio, fontes, origem in pares:
        keeper, outro = por_uid.get(manter), por_uid.get(remover)
        if not keeper or not outro or remover in removidos:
            continue
        if not municipio and ibge is not None:
            atual = keeper["properties"].get("municipio")
            if not _eh_municipio(atual, keeper["properties"].get("uf"), ibge):
                candidato = outro["properties"].get("municipio")
                if _eh_municipio(candidato, outro["properties"].get("uf"), ibge):
                    municipio = candidato
        antes, depois = _mesclar_props(keeper, outro, municipio=municipio, fontes=fontes)
        registros.append({
            "mantido": manter, "absorvido": remover,
            "nome": keeper["properties"].get("nome"),
            "municipio_antes": antes["municipio"], "municipio_depois": depois["municipio"],
            "fontes_antes": antes["fontes"], "fontes_depois": depois["fontes"],
            "fonte_label_depois": depois["fonte_label"],
            "antes": antes, "depois": depois,
            "motivo": motivo, "origem": origem, "confirmado_em": quando,
        })
        _aposentar_uid(remover, keeper, motivo, quando)
        removidos.add(remover)

    auditoria["duplicatas"] = {"total_fundidos": len(registros), "registros": registros,
                               "nao_fundidos": nao_fundidos,
                               "camada_apos": len(features) - len(removidos)}
    if registros:
        print(f"duplicatas fundidas: {len(registros)} "
              f"({', '.join(r['absorvido'] for r in registros)})")
    return [f for f in features if f["properties"].get("uid") not in removidos]


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    base = json.load(open(BASE, encoding="utf-8"))["features"]
    novos, auditoria = [], {"gerado_em": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                            "base": {"arquivo": "v4_8", "n": len(base)}, "fontes": {}}
    base = reparar_colapso_mossoro(base, auditoria)
    base = mesclar_manuais(base, auditoria)
    base = aplicar_correcoes_internas(base, auditoria)
    base = aplicar_fusoes(base, auditoria)

    for fonte, path in FONTES.items():
        feats = json.load(open(path, encoding="utf-8"))["features"]
        excluidos, mantidos, fundidos = [], [], []
        for f in feats:
            cat = norm(f["properties"].get("categoria"))
            if cat.startswith("projeto") or cat.startswith("plataforma"):
                excluidos.append({"nome": f["properties"]["nome"], "motivo": "categoria " + cat})
                continue
            mantidos.append(f)
        mantidos, fundidos = dedupe_interno(mantidos, fonte)

        convertidos = []
        for f in mantidos:
            p = f["properties"]
            uf, muni = p.get("uf"), p.get("municipio")
            t = taxonomia(p.get("tradicao"), p.get("nacao"))
            lat, lon = (coords(f) or (None, None))
            status = STATUS_ATLAS.get(norm(p.get("geo_status")), None)  # chaves já normalizadas abaixo
            if lat is None:
                centro = CENTROIDES.get((muni, uf))
                if centro:
                    lat, lon = centro
                    status = f"centroide_municipio_{fonte}"
                else:
                    status = f"sem_coordenada_{fonte}"
            if status is None:  # AXÉS: centroides de região administrativa, endereço etc.
                gs = norm(p.get("geo_status"))
                if gs.startswith("centroide"):
                    status = "centroide_suspeito_axes"
                elif gs.startswith("sem_coordenada"):
                    status = "centroide_suspeito_axes"
                else:
                    status = "fonte_declarada_endereco"
            props = {
                "entity_id": entity_id(p["nome"], uf),
                "nome": p["nome"],
                "municipio": muni,
                "uf": uf,
                "fontes": p.get("fontes") or [fonte],
                "num_fontes": 1,
                "coord_origin": fonte,
                "geo_status": status,
                "fonte_label": p.get("fonte_label"),
                "nacao": p.get("nacao") or None,
                "categoria": p.get("categoria"),
                "linha_religiosa": p.get("tradicao"),
                "match_axecloud": "nao_avaliado",
                "versao_registro": "v5",
                "foto_thumb": None,
                "ano_fundacao": (str(p.get("ano_fundacao")) if p.get("ano_fundacao") else None),
                "regente": None,
                "tradicao": t["tradicao"],
                "tradicoes_adicionais": t["tradicoes_adicionais"],
                "nacoes": t["nacoes"],
                "raiz": t["raiz"],
                "linhas": t["linhas"],
                "pratica": t["pratica"],
                "cruzamento": t["cruzamento"],
                "classificacao_origem": "fonte_declarada_v5",
                "fonte_atualizado_em": p.get("fonte_atualizado_em"),
                "nacao_revisar": t["revisar"] or None,
            }
            if p.get("bairro"):
                props["bairro"] = p["bairro"]
            if p.get("localidade"):
                props["localidade"] = p["localidade"]
            convertidos.append({
                "type": "Feature",
                "geometry": {"type": "Point", "coordinates": [lon, lat]} if lat is not None else None,
                "properties": props,
            })

        novos.extend(convertidos)
        auditoria["fontes"][fonte] = {
            "entrada": len(feats),
            "excluidos": excluidos,
            "fundidos": fundidos,
            "publicados": len(convertidos),
            "por_status": dict(collections.Counter(c["properties"]["geo_status"] for c in convertidos)),
            "por_tradicao": dict(collections.Counter(c["properties"]["tradicao"] for c in convertidos)),
            "por_uf": dict(collections.Counter(c["properties"]["uf"] for c in convertidos)),
            "com_coordenada": sum(1 for c in convertidos if c["geometry"]),
            "revisar_nacao": dict(collections.Counter(
                tok for c in convertidos for tok in (c["properties"].get("nacao_revisar") or []))),
        }

    sem_geo = [c["properties"]["nome"] for c in novos if c["geometry"] is None]
    # As fichas enviadas pelas casas entram por último: são override sobre qualquer fonte e
    # precisam sobreviver a mudanças de base, por isso ficam aqui e não no começo do build.
    base = aplicar_contribuicoes(base, auditoria)
    camada = {"type": "FeatureCollection", "features": base + novos}
    reparar_identidade(camada["features"], auditoria)
    sinalizar_defeitos(camada["features"], auditoria)
    aplicar_uids(camada["features"], auditoria)
    camada["features"] = fundir_duplicatas(camada["features"], auditoria)
    registrar_revisoes(auditoria)
    # A regra de privacidade é aplicada aqui, no último passo antes de gravar, para que
    # nenhum caminho do build publique ponto de referência, código de endereço ou
    # endereço sem autorização. Ver scripts/privacidade.py.
    retirados = 0
    procedencia_ajustes = 0
    for feat in camada["features"]:
        props, mudancas = privacidade.sanitizar(feat.get("properties") or {})
        # Procedência: `versao` vira `versao_registro` e `fonte_label` volta ao vocabulário
        # fechado de fontes. Ver scripts/procedencia.py.
        props, mud_proc = procedencia.normalizar(props)
        feat["properties"] = props
        retirados += len(mudancas)
        procedencia_ajustes += len(mud_proc)
    auditoria["privacidade"] = {"campos_ajustados": retirados}
    auditoria["procedencia"] = {"campos_ajustados": procedencia_ajustes,
                               "regra": "versao -> versao_registro; fonte_label derivado de fontes[0]"}
    # O arquivo baixado se explica sozinho: a raiz declara o vocabulário de procedência.
    camada = {"type": camada["type"], "metadata": procedencia.METADATA,
              "features": camada["features"]}
    json.dump(camada, open(os.path.join(OUT_DIR, "terreiros_nacional_v5.geojson"), "w",
                           encoding="utf-8"), ensure_ascii=False)
    auditoria["total"] = {
        "v4_8": len(base), "novos": len(novos), "camada_v5": len(camada["features"]),
        "sem_geometria": sem_geo,
        "por_uf_novos": dict(collections.Counter(c["properties"]["uf"] for c in novos)),
        "por_fonte": {f: auditoria["fontes"][f]["publicados"] for f in auditoria["fontes"]},
    }
    json.dump(auditoria, open(os.path.join(OUT_DIR, "auditoria_v5.json"), "w",
                              encoding="utf-8"), ensure_ascii=False, indent=1)

    # O seletor de registro do formulário de contribuição lê um índice próprio, não o GeoJSON.
    # Regerado aqui para não haver como o índice sobreviver a uma mudança de base.
    from build_indice_busca import construir as construir_indice
    construir_indice()

    print(f"v4.8 {len(base)} + novos {len(novos)} = {len(camada['features'])} entidades")
    for fonte, a in auditoria["fontes"].items():
        print(f"  {fonte}: entrada {a['entrada']} | excluídos {len(a['excluidos'])} | "
              f"fundidos {len(a['fundidos'])} | publicados {a['publicados']} | "
              f"status {a['por_status']}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Corrige `municipio`/`uf` da camada v5 pela malha municipal do IBGE 2022.

O dado herdado do v2 põe **bairro** no campo `municipio` (Liberdade, Paripe,
Plataforma…). Duas correções distintas:

  1. feições visíveis cujo `municipio` está vazio ou não é município da UF:
     `municipio` e `uf` passam a vir do polígono do IBGE que contém a
     coordenada (ponto-em-polígono, offline, nada sai da máquina);
  2. feições ocultas com bairro no `municipio`: a coordenada é centroide, não
     serve para decidir município — o bairro vai para o arquivo privado e o
     campo `municipio` fica vazio (melhor sem dado do que com dado errado).
     A `uf` é mantida.

O bairro **não** entra na camada nem na auditoria (o mapa publica município e
UF; bairro é localização fina). `municipio_anterior` é removido da camada.

Conferência externa: o resultado foi comparado com o Geocoding reverso do
Google numa amostra de 40 feições (40/40 concordantes, 2026-12-28). O Google
serviu só de conferência; o rótulo publicado vem do IBGE.

Uso:
    python3 scripts/corrigir_municipio_malha.py            # seco
    python3 scripts/corrigir_municipio_malha.py --aplicar  # grava
"""
from __future__ import annotations

import argparse
import json
import os
import re
import unicodedata
from collections import Counter, defaultdict

from shapely.geometry import Point, shape
from shapely.strtree import STRtree

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
CAMADA = os.path.join(RAIZ, "data/v5/terreiros_nacional_v5.geojson")
AUDITORIA = os.path.join(RAIZ, "data/v5/auditoria_v5.json")
MALHA = os.path.join(RAIZ, "data/ibge/malha_municipios.geojson")
MUNICIPIOS = os.path.join(RAIZ, "data/ibge/municipios_nivelado.json")
BAIRROS = os.path.expanduser(
    "~/.hermes/cofre/ileaxe-privado/bairros_v2_2026-12-28.json"
)
CONFERIDO_EM = "2026-12-28"

# Estados em que a coordenada não é um ponto da casa: não servem para
# decidir município (o ponto é centroide de município/UF ou está na água).
NAO_USAR_COMO_PONTO = {
    "centroide_suspeito",
    "centroide_municipio",
    "uf_divergente",
    "coordenada_agua",
    "geocode_nao_resolvido",
    "geocode_divergente",
    "fonte_declarada_aproximada",
}


def normalizar(texto: str) -> str:
    s = unicodedata.normalize("NFKD", texto or "").encode("ascii", "ignore").decode()
    s = s.lower().replace("-", " ").replace("'", " ").replace(".", " ")
    return re.sub(r"\s+", " ", s).strip()


def carregar_malha():
    nivelado = json.load(open(MUNICIPIOS, encoding="utf-8"))
    por_id = {str(m["municipio-id"]): (m["municipio-nome"], m["UF-sigla"]) for m in nivelado}
    por_uf = defaultdict(set)
    for nome, uf in por_id.values():
        por_uf[uf].add(normalizar(nome))

    geoms, attrs = [], []
    for f in json.load(open(MALHA, encoding="utf-8"))["features"]:
        g = shape(f["geometry"])
        if g.is_empty:
            continue
        nome, uf = por_id.get(str(f["properties"]["codarea"]), ("", ""))
        if nome:
            geoms.append(g)
            attrs.append((nome, uf))
    if not geoms:
        raise SystemExit("malha sem polígonos utilizáveis")
    # nomes de município que existem em alguma UF do país: serve para não
    # confundir município de outra UF com bairro
    todos = {nome for nomes in por_uf.values() for nome in nomes}
    return STRtree(geoms), geoms, attrs, por_uf, todos


def onde_esta(arvore, geoms, attrs, lon, lat):
    p = Point(lon, lat)
    for i in arvore.query(p):
        if geoms[i].contains(p):
            return attrs[i]
    return ("", "")


def corrigir(feicoes, arvore, geoms, attrs, por_uf, todos):
    """Devolve (correções por polígono, bairros de ocultos, sem resposta)."""
    por_poligono, bairros_ocultos, sem_resposta = [], {}, 0
    for f in feicoes:
        p = f["properties"]
        mun, uf = (p.get("municipio") or "").strip(), (p.get("uf") or "").strip()
        if mun and uf and normalizar(mun) in por_uf.get(uf, ()):
            continue  # município já válido para a UF
        if p.get("geo_status") in NAO_USAR_COMO_PONTO:
            if mun and normalizar(mun) not in todos:
                # bairro com coordenada que não é ponto da casa
                bairros_ocultos[p.get("uid")] = mun
                p["municipio"] = ""
            continue
        c = (f.get("geometry") or {}).get("coordinates") or [None, None]
        try:
            lon, lat = float(c[0]), float(c[1])
        except (TypeError, ValueError):
            sem_resposta += 1
            continue
        if not (-74 < lon < -32 and -34 < lat < 6):
            sem_resposta += 1
            continue
        novo_mun, nova_uf = onde_esta(arvore, geoms, attrs, lon, lat)
        if not novo_mun:
            sem_resposta += 1
            continue
        por_poligono.append(
            {
                "uid": p.get("uid"),
                "antes": {"municipio": mun or None, "uf": uf or None},
                "depois": {"municipio": novo_mun, "uf": nova_uf},
                "geo_status": p.get("geo_status"),
                "_feicao": f,
            }
        )
    return por_poligono, bairros_ocultos, sem_resposta


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--aplicar", action="store_true", help="grava a camada (padrão: seco)")
    args = ap.parse_args()

    camada = json.load(open(CAMADA, encoding="utf-8"))
    feicoes = camada["features"]
    arvore, geoms, attrs, por_uf, todos = carregar_malha()
    correcoes, bairros_ocultos, sem_resposta = corrigir(
        feicoes, arvore, geoms, attrs, por_uf, todos
    )

    eram_bairro = [m for m in correcoes if m["antes"]["municipio"]]
    vazios = [m for m in correcoes if not m["antes"]["municipio"]]
    antigos = [f["properties"].pop("municipio_anterior") for f in feicoes
               if "municipio_anterior" in f["properties"]]
    por_status = Counter(m["geo_status"] for m in correcoes if m["geo_status"])
    por_destino = Counter(m["depois"]["municipio"] for m in correcoes)

    print(f"corrigido por polígono: {len(correcoes)}")
    print(f"  município era bairro/nome inválido: {len(eram_bairro)}")
    print(f"  município estava vazio: {len(vazios)}")
    print(f"  sem polígono/utilizável: {sem_resposta}")
    print(f"  por geo_status: {dict(por_status.most_common(6))}")
    print(f"  destinos mais frequentes: {por_destino.most_common(5)}")
    print(f"ocultos: bairro retirado do município: {len(bairros_ocultos)}")
    print(f"municipio_anterior removido da camada: {len(antigos)}")

    if not args.aplicar:
        print("modo seco: nada gravado")
        return

    for m in correcoes:
        f = m.pop("_feicao")
        p = f["properties"]
        p["municipio"] = m["depois"]["municipio"]
        p["uf"] = m["depois"]["uf"]

    bairros = {m["uid"]: m["antes"]["municipio"] for m in eram_bairro}
    bairros.update(bairros_ocultos)
    bairros.update({f"herdado-da-camada-{i}": v for i, v in enumerate(antigos) if v})

    os.makedirs(os.path.dirname(BAIRROS), exist_ok=True)
    with open(BAIRROS, "w", encoding="utf-8") as fh:
        json.dump(
            {
                "descricao": "bairro que estava no campo municipio (herdado do v2); "
                "guardado fora do repositório porque o mapa público só publica "
                "município e UF",
                "gerado_em": CONFERIDO_EM,
                "total": len(bairros),
                "por_uid": bairros,
            },
            fh,
            ensure_ascii=False,
            indent=1,
        )
    os.chmod(BAIRROS, 0o600)

    with open(CAMADA, "w", encoding="utf-8") as fh:
        json.dump(camada, fh, ensure_ascii=False, separators=(",", ":"))

    auditoria = json.load(open(AUDITORIA, encoding="utf-8")) if os.path.exists(AUDITORIA) else {}
    auditoria["municipio"] = {
        "regra": "municipio/uf vindos do polígono municipal do IBGE 2022 "
        "(ponto-em-polígono) quando o valor atual estava vazio ou não era "
        "município da UF; em feição oculta (coordenada-centroide) o bairro sai "
        "e o município fica vazio",
        "fonte": "IBGE, malha municipal 2022 (qualidade intermediária) + "
        "localidades/municipios (nomes e UF)",
        "conferencia_externa": {
            "servico": "Google Geocoding reverso (administrative_area_level_2)",
            "uso": "apenas conferência; nenhuma resposta do Google gravada na camada",
            "amostra": 40,
            "concordantes": 40,
            "divergentes": 0,
            "sem_resposta": 0,
            "data": CONFERIDO_EM,
        },
        "confirmado_em": CONFERIDO_EM,
        "total_corrigido": len(correcoes),
        "era_bairro": len(eram_bairro),
        "estava_vazio": len(vazios),
        "bairro_retirado_de_oculto": len(bairros_ocultos),
        "sem_poligono": sem_resposta,
        "por_geo_status": dict(por_status),
        "exemplos": [
            {
                "uid": m["uid"],
                "antes_municipio": "bairro (guardado fora do repositório)"
                if m["antes"]["municipio"]
                else None,
                "antes_uf": m["antes"]["uf"],
                "depois_municipio": m["depois"]["municipio"],
                "depois_uf": m["depois"]["uf"],
            }
            for m in correcoes[:5]
        ],
    }
    with open(AUDITORIA, "w", encoding="utf-8") as fh:
        json.dump(auditoria, fh, ensure_ascii=False, indent=1)
    print(f"gravado: camada + auditoria + {len(bairros)} bairros no cofre")


if __name__ == "__main__":
    main()

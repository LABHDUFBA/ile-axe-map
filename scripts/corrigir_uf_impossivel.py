"""Corrige pares município/UF impossíveis na camada v5.

Um par é impossível quando o município não existe na UF declarada — por
exemplo `Belém` em `PI`. Nesses casos a UF vem de uma UF em que o município
existe, decidida nesta ordem:

1. UF declarada pela fonte do registro (mapeando_axe: city/state), se estiver
   entre as UFs em que o município existe;
2. UF única possível quando o município existe em uma só UF;
3. polígono municipal do IBGE 2022 sobre a coordenada do registro, se cair em
   uma das UFs possíveis.

Quando nada decide, o registro fica como está e é listado. A correção é de
rótulo (município/UF), não de coordenada: coordenada de feição oculta segue
congelada. O valor anterior vai para a auditoria, nunca para a camada.

Uso:
    python3 scripts/corrigir_uf_impossivel.py --seco
    python3 scripts/corrigir_uf_impossivel.py --aplicar
"""
import argparse
import collections
import json
import os
import re
import sys
import unicodedata

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAMADA = os.path.join(RAIZ, "data/v5/terreiros_nacional_v5.geojson")
IBGE = os.path.join(RAIZ, "data/v5/municipios_ibge.json")
FONTE_AXE = os.path.join(
    RAIZ, "data/mapeando_axe/processed/mapeando_axe_2010_geocoded_complete.json"
)
AUDITORIA = os.path.join(RAIZ, "data/v5/auditoria_v5.json")
CONFERIDO_EM = "2026-12-28"

# Rio de Janeiro: único visível sem município (OSM way/1321467699, na Baía de
# Guanabara a ~68 m do polígono do município). Resolvido por vizinho mais
# próximo na malha do IBGE; a coordenada não é tocada.
VIZINHO = [
    {
        "uid": "IAX-007979",
        "municipio": "Rio de Janeiro",
        "uf": "RJ",
        "distancia_m": 68,
        "motivo": "coordenada dentro da Baía de Guanabara; município pelo polígono "
        "municipal mais próximo (malha IBGE 2022)",
    }
]


def normalizar(texto):
    texto = unicodedata.normalize("NFKD", str(texto or ""))
    texto = texto.encode("ascii", "ignore").decode().lower()
    return " ".join(re.sub(r"[^a-z0-9 ]", " ", texto).split())


def carregar_malha():
    sys.path.insert(0, os.path.join(RAIZ, "scripts"))
    import corrigir_municipio_malha as m

    return m.carregar_malha()


def ufs_por_municipio(por_uf):
    """nome normalizado -> conjunto de UFs em que o município existe."""
    mapa = collections.defaultdict(set)
    for uf, municipios in por_uf.items():
        for nome in municipios:
            mapa[normalizar(nome)].add(uf)
    return mapa


def ufs_da_fonte():
    """nome normalizado do registro -> conjunto de UFs declaradas na fonte."""
    if not os.path.exists(FONTE_AXE):
        return {}
    dados = json.load(open(FONTE_AXE, encoding="utf-8"))
    mapa = collections.defaultdict(set)
    for r in dados:
        uf = (r.get("state") or "").strip().upper()
        nome = normalizar(r.get("name"))
        if nome and uf:
            mapa[nome].add(uf)
    return mapa


def onde_esta(arvore, geoms, attrs, lon, lat):
    from shapely.geometry import Point

    ponto = Point(lon, lat)
    for chave in arvore.query(ponto):
        if geoms[chave].contains(ponto):
            return attrs[chave][1]
    return None


def decidir(p, mapa_ufs, fonte, arvore, geoms, attrs):
    """Devolve (uf_nova, motivo) ou (None, motivo_do_fracasso)."""
    possiveis = mapa_ufs.get(normalizar(p.get("municipio")))
    if not possiveis:
        return None, "municipio fora do IBGE"
    if p.get("uf") in possiveis:
        return None, "par valido"

    da_fonte = fonte.get(normalizar(p.get("nome")), set()) & possiveis
    if len(da_fonte) == 1:
        return next(iter(da_fonte)), "fonte"

    coords = p.get("_lonlat")
    if coords:
        uf_malha = onde_esta(arvore, geoms, attrs, coords[0], coords[1])
        if uf_malha in possiveis:
            return uf_malha, "malha"

    if len(possiveis) == 1:
        return next(iter(possiveis)), "uf unica"
    if len(da_fonte) > 1:
        return None, "fonte ambigua"
    return None, "indefinido"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seco", action="store_true", help="só mede, não grava")
    ap.add_argument("--aplicar", action="store_true", help="grava camada e auditoria")
    args = ap.parse_args()
    if not args.aplicar:
        args.seco = True

    camada = json.load(open(CAMADA, encoding="utf-8"))
    por_uf = json.load(open(IBGE, encoding="utf-8"))["por_uf"]
    mapa_ufs = ufs_por_municipio(por_uf)
    fonte = ufs_da_fonte()
    arvore, geoms, attrs, _, _ = carregar_malha()

    correcoes, falhas = [], collections.Counter()
    motivos = collections.Counter()
    por_status = collections.Counter()

    for f in camada["features"]:
        p = f["properties"]
        if not (p.get("municipio") and p.get("uf")):
            continue
        lon, lat = f["geometry"]["coordinates"][:2]
        p["_lonlat"] = (lon, lat)
        nova, motivo = decidir(p, mapa_ufs, fonte, arvore, geoms, attrs)
        del p["_lonlat"]
        if nova:
            correcoes.append(
                {
                    "uid": p.get("uid"),
                    "antes": (p.get("municipio"), p.get("uf")),
                    "depois": (p.get("municipio"), nova),
                    "motivo": motivo,
                }
            )
            motivos[motivo] += 1
            por_status[p.get("geo_status")] += 1
            if args.aplicar:
                p["uf"] = nova
        elif motivo != "par valido":
            falhas[motivo] += 1

    vizinhos = []
    if args.aplicar:
        for item in VIZINHO:
            for f in camada["features"]:
                p = f["properties"]
                if p.get("uid") == item["uid"] and not p.get("municipio"):
                    p["municipio"] = item["municipio"]
                    p["uf"] = item["uf"]
                    vizinhos.append(item)

    if args.aplicar:
        with open(CAMADA, "w", encoding="utf-8") as fh:
            json.dump(camada, fh, ensure_ascii=False, separators=(",", ":"))

        auditoria = (
            json.load(open(AUDITORIA, encoding="utf-8"))
            if os.path.exists(AUDITORIA)
            else {}
        )
        auditoria["uf_impossivel"] = {
            "regra": "par município/UF em que o município não existe na UF "
            "declarada. UF decidida pela fonte do registro, pela UF única possível "
            "ou pela malha do IBGE; a coordenada não é alterada",
            "fonte": "IBGE, localidades/municipios (nomes e UF) + malha municipal "
            "2022 + mapeando_axe (city/state)",
            "confirmado_em": CONFERIDO_EM,
            "total_corrigido": len(correcoes),
            "por_motivo": dict(motivos),
            "por_geo_status": dict(por_status),
            "nao_resolvidos": dict(falhas),
            "municipio_por_vizinho": vizinhos,
            "exemplos": [
                {
                    "uid": c["uid"],
                    "antes_municipio": c["antes"][0],
                    "antes_uf": c["antes"][1],
                    "depois_uf": c["depois"][1],
                    "motivo": c["motivo"],
                }
                for c in correcoes[:6]
            ],
        }
        with open(AUDITORIA, "w", encoding="utf-8") as fh:
            json.dump(auditoria, fh, ensure_ascii=False, indent=1)
        print(
            f"aplicado: {len(correcoes)} UFs corrigidas | vizinho: {len(vizinhos)} "
            f"| nao resolvidos: {sum(falhas.values())}"
        )
    else:
        print(
            f"seco: {len(correcoes)} a corrigir | motivos {dict(motivos)} "
            f"| nao resolvidos {dict(falhas)}"
        )
        for c in correcoes[:4]:
            print("  ", c["uid"], c["antes"], "->", c["depois"], c["motivo"])
        for item in VIZINHO:
            for f in camada["features"]:
                if f["properties"].get("uid") == item["uid"]:
                    print("   vizinho:", item["uid"], f["properties"].get("municipio"), "->", item["municipio"], item["uf"])


if __name__ == "__main__":
    main()

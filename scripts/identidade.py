#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""identidade.py — consulta e migra a identidade dos registros (uid imutável).

O uid (formato IAX-000001) é atribuído por scripts/build_v5.py e guardado em
data/v5/registro_ids.json. O `entity_id` é apenas chave derivada de nome+uf: se o nome
de uma casa for corrigido, o entity_id muda. Para a casa não perder a identidade:

    python3 scripts/identidade.py migrar <entity_id_antigo> <entity_id_novo>
    python3 scripts/build_v5.py

A ordem importa: o build roda uma vez para produzir o id novo, o migrar move o uid do id
antigo para o novo, e o build seguinte reencontra o uid já migrado. Sem esse passo a casa
receberia um uid novo — o pedido de retirada e qualquer citação anterior apontariam para
um uid que não existe mais.

Uso:
    python3 scripts/identidade.py mostrar <uid|entity_id>
    python3 scripts/identidade.py migrar <entity_id_antigo> <entity_id_novo>
"""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
DADOS = os.path.join(RAIZ, "data", "v5")
REGISTRO = os.path.join(DADOS, "registro_ids.json")
CAMADA = os.path.join(DADOS, "terreiros_nacional_v5.geojson")


def carregar_registro():
    with open(REGISTRO, encoding="utf-8") as fh:
        return json.load(fh)


def mostrar(consulta):
    camada = json.load(open(CAMADA, encoding="utf-8"))
    achados = [f for f in camada["features"]
               if consulta in (f["properties"].get("uid"), f["properties"].get("entity_id"))]
    if not achados:
        print(f"nada encontrado para {consulta!r}")
        return 1
    for f in achados:
        p = f["properties"]
        lat, lon = f["geometry"]["coordinates"][1], f["geometry"]["coordinates"][0]
        print(f"uid        : {p.get('uid')}")
        print(f"entity_id  : {p.get('entity_id')}")
        print(f"nome       : {p.get('nome')}")
        print(f"município  : {p.get('municipio')} / {p.get('uf')}")
        print(f"coordenada : {lat}, {lon}  ({p.get('geo_status')})")
        print(f"fonte      : {p.get('fonte_label')}")
        print("-")
    return 0


def migrar(antigo, novo):
    if antigo == novo:
        print("id antigo e novo são iguais; nada a fazer")
        return 1
    reg = carregar_registro()
    por = reg["por_impressao"]
    alvos = {k: v for k, v in por.items() if k == antigo or k.startswith(antigo + "|")}
    if not alvos:
        print(f"nenhum uid registrado sob {antigo!r} — confira o id antigo")
        return 1
    propostas = {}
    for chave, uid in alvos.items():
        nova = novo + chave[len(antigo):]
        if nova in por and por[nova] != uid:
            print(f"colisão: {nova} já pertence a {por[nova]}; migração cancelada")
            return 1
        propostas[chave] = nova
    for chave, nova in propostas.items():
        uid = por.pop(chave)
        por[nova] = uid
        reg.setdefault("aliases", {}).setdefault(antigo, [])
        if uid not in reg["aliases"][antigo]:
            reg["aliases"][antigo].append(uid)
        print(f"{uid}: {chave} -> {nova}")
    with open(REGISTRO, "w", encoding="utf-8") as fh:
        json.dump(reg, fh, ensure_ascii=False, indent=1, sort_keys=True)
    print(f"{len(propostas)} uid(s) migrado(s). Rode o build para o id novo chegar à camada.")
    return 0


def main(argv):
    if len(argv) == 3 and argv[1] == "mostrar":
        return mostrar(argv[2])
    if len(argv) == 4 and argv[1] == "migrar":
        return migrar(argv[2], argv[3])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))

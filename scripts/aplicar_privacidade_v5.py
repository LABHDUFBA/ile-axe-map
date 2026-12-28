#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aplica a regra de privacidade à camada publicada, sem reconstruir a base.

Serve para a camada que já está no ar: o build completo demora e não é preciso
reconstruir a base para retirar campo. A regra é a mesma que `build_v5.py` e
`kv_payload_v5.py` passam a aplicar sozinhos (scripts/privacidade.py), então
rodar duas vezes não muda nada na segunda.

Uso:
    python3 scripts/aplicar_privacidade_v5.py           # aplica e grava a camada
    python3 scripts/aplicar_privacidade_v5.py --seco     # só mede, não grava

Depois de aplicar, o payload da API precisa ser regerado:
    python3 scripts/kv_payload_v5.py
"""
import collections
import json
import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import privacidade  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAYER = os.path.join(REPO, "data", "v5", "terreiros_nacional_v5.geojson")
RELATORIO = os.path.join(REPO, "data", "v5", "privacidade_v5.json")


def main():
    seco = "--seco" in sys.argv
    with open(LAYER, encoding="utf-8") as fh:
        camada = json.load(fh)

    mudancas = []
    for feat in camada["features"]:
        props, achados = privacidade.sanitizar(feat.get("properties") or {})
        if achados:
            uid = props.get("uid")
            for achado in achados:
                mudancas.append({"uid": uid, **achado})
        if not seco:
            feat["properties"] = props

    resumo = collections.Counter(m["campo"] for m in mudancas)
    print(f"{len(mudancas)} ajustes em {len(set(m['uid'] for m in mudancas))} registros")
    for campo, n in resumo.most_common():
        print(f"  {campo}: {n}")
    if seco:
        print("modo seco: camada não gravada")
        return

    with open(LAYER, "w", encoding="utf-8") as fh:
        json.dump(camada, fh, ensure_ascii=False)

    relatorio = {
        "aplicado_em": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "camada": os.path.basename(LAYER),
        "registros": len(camada["features"]),
        "resumo": dict(resumo.most_common()),
        "mudancas": mudancas,
    }
    with open(RELATORIO, "w", encoding="utf-8") as fh:
        json.dump(relatorio, fh, ensure_ascii=False, indent=1)
    print(f"{LAYER} regravado ({os.path.getsize(LAYER)/1e6:.2f} MB)")
    print(f"{RELATORIO}: {len(mudancas)} mudanças registradas")


if __name__ == "__main__":
    main()

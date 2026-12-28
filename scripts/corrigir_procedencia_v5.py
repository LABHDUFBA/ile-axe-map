#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aplica a correção de procedência na camada e no payload já gravados.

Idempotente: rodar duas vezes não muda nada na segunda. Grava o bloco
`procedencia` em data/v5/auditoria_v5.json com antes/depois por chave.

Uso:
    python3 scripts/corrigir_procedencia_v5.py --seco   # só o relatório
    python3 scripts/corrigir_procedencia_v5.py          # grava camada e payload
"""
import argparse
import collections
import json
import os
import sys
from datetime import datetime, timezone

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import procedencia  # noqa: E402

LAYER = os.path.join(REPO, "data", "v5", "terreiros_nacional_v5.geojson")
PAYLOAD = os.path.join(REPO, "data", "v5", "kv_payload.json")
AUDITORIA = os.path.join(REPO, "data", "v5", "auditoria_v5.json")


def corrigir(feats):
    """Aplica normalizar em cada feição; devolve contagens e a lista de mudanças por campo."""
    pares = collections.Counter()
    registros_com_mudanca = 0
    versoes = collections.Counter()
    exemplos = collections.defaultdict(list)
    for f in feats:
        antes = f.get("properties") or {}
        depois, mudancas = procedencia.normalizar(antes)
        f["properties"] = depois
        if mudancas:
            registros_com_mudanca += 1
        for m in mudancas:
            chave = (m["campo"], str(m.get("antes")), str(m.get("depois")))
            pares[chave] += 1
            if m["campo"] == "versao":
                versoes[str(m.get("depois"))] += 1
            if len(exemplos[chave]) < 3:
                exemplos[chave].append(depois.get("uid"))
    return pares, registros_com_mudanca, versoes, exemplos


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seco", action="store_true")
    args = ap.parse_args()

    camada = json.load(open(LAYER, encoding="utf-8"))
    feats = camada["features"]
    pares, com_mudanca, versoes, exemplos = corrigir(feats)

    detalhe = [{"campo": c, "antes": a, "depois": d, "registros": n,
                "exemplos_uid": exemplos[(c, a, d)]}
               for (c, a, d), n in pares.most_common()]
    print(f"camada: {len(feats)} feições | {com_mudanca} registros ajustados | "
          f"{len(detalhe)} pares antes/depois")
    for d in detalhe:
        print(f"  {d['campo']}: {d['antes']} -> {d['depois']} ({d['registros']})")

    # raiz: o arquivo passa a se explicar sozinho
    mudou_raiz = camada.get("metadata") != procedencia.METADATA
    camada["metadata"] = procedencia.METADATA
    # ordem estável de chaves, como o build grava
    camada_final = {"type": camada["type"], "metadata": camada["metadata"],
                    "features": camada["features"]}
    if not args.seco:
        with open(LAYER, "w", encoding="utf-8") as fh:
            json.dump(camada_final, fh, ensure_ascii=False)

    pay_resumo = None
    if os.path.exists(PAYLOAD):
        pay = json.load(open(PAYLOAD, encoding="utf-8"))
        p_pares, p_mud, _, _ = corrigir(pay["features"])
        pay_resumo = {"registros": p_mud,
                      "pares": [{"campo": c, "antes": a, "depois": d, "registros": n}
                                for (c, a, d), n in p_pares.most_common()]}
        if "versao_registro" not in (pay["features"][0]["properties"] if pay["features"] else {}):
            pay_resumo["aviso"] = ("payload com allowlist antiga: `versao_registro` não entra "
                                   "até o próximo build (scripts/kv_payload_v5.py)")
        if not args.seco:
            with open(PAYLOAD, "w", encoding="utf-8") as fh:
                json.dump(pay, fh, ensure_ascii=False)
        print(f"payload: {len(pay['features'])} feições | {p_mud} registros ajustados")

    if args.seco:
        print("(seco: nada gravado)")
        return 0

    auditoria = json.load(open(AUDITORIA, encoding="utf-8")) if os.path.exists(AUDITORIA) else {}
    auditoria["procedencia"] = {
        "confirmado_em": datetime.now(timezone.utc).date().isoformat(),
        "regra": "`versao` -> `versao_registro`; `fonte_label` fora do vocabulário derivado de "
                 "fontes[0] (scripts/procedencia.py)",
        "registros_ajustados": com_mudanca,
        "mudancas": detalhe,
        "versoes_registro": dict(versoes),
        "metadata_raiz": ("adicionado" if mudou_raiz else "já presente"),
        "payload": pay_resumo,
        "nao_alterado": "valores de `versao_registro` e a ordem de `fontes` ficaram como estavam; "
                        "rótulo canônico não foi reescrito",
    }
    with open(AUDITORIA, "w", encoding="utf-8") as fh:
        json.dump(auditoria, fh, ensure_ascii=False, indent=1)
    print(f"auditoria: bloco `procedencia` gravado em {os.path.basename(AUDITORIA)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

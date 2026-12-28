#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Barreira automática: confere a camada v5 e o payload da API antes de publicar.

Não olha para o código: olha para o arquivo que o mundo baixa. Se a camada em
disco trouxer um campo proibido, endereço sem autorização registrada, e-mail ou
telefone, ou coordenada fora do Brasil, isto falha com status 1 — e o workflow
do GitHub também.

Uso:
    python3 scripts/checar_camada.py              # camada + payload (se existir)
    python3 scripts/checar_camada.py --camada X   # outra camada
    python3 scripts/checar_camada.py --sem-payload

Códigos de saída: 0 = tudo conforme; 1 = pelo menos um erro; 2 = arquivo ausente.
"""
import argparse
import json
import math
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import procedencia  # noqa: E402  (vocabulário de procedência)
CAMADA = os.path.join(REPO, "data", "v5", "terreiros_nacional_v5.geojson")
PAYLOAD = os.path.join(REPO, "data", "v5", "kv_payload.json")
AUTORIZADOS = os.path.join(REPO, "data", "v5", "enderecos_autorizados.json")

# Caixa ampla do Brasil: pega sinal trocado, grau em vez de decimal e nulo virando 0,0.
FAIXA = (-74.5, -34.5, -33.0, 6.0)  # lon_min, lat_min, lon_max, lat_max

# Campos que nunca podem aparecer em dado publicável, em qualquer profundidade.
PROIBIDOS = {
    "ponto_referencia", "cod_unico_endereco", "telefone", "celular", "whatsapp",
    "email", "e_mail", "contato", "contato_retorno", "responsavel", "cpf", "rg",
    "nome_civil", "nome_completo", "endereco_completo", "coordenada_exata",
}

RE_EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]{2,}")
RE_CPF = re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b")
# Telefone só com separador explícito; sequência de dígitos pura é CNPJ, hash, id.
RE_TEL = re.compile(r"(?:\(?\d{2}\)\s?)?9?\d{4}[-.\s]\d{4}\b")

UID_OK = re.compile(r"IAX-\d{6}")


class Relatorio:
    """Erros repetidos não inundam a saída: cada tipo aparece até 3 vezes e o resto é contado."""

    TETO = 3

    def __init__(self):
        self.erros = []
        self.avisos = []
        self._por_tipo = {}

    @staticmethod
    def _tipo(texto):
        return re.sub(r"^(camada|payload) \S+: ", "", texto)

    def ok(self, texto):
        print("[ok]    " + texto)

    def erro(self, texto):
        self.erros.append(texto)
        tipo = self._tipo(texto)
        self._por_tipo[tipo] = self._por_tipo.get(tipo, 0) + 1
        if self._por_tipo[tipo] <= self.TETO:
            print("[ERRO]  " + texto)

    def aviso(self, texto):
        self.avisos.append(texto)
        print("[aviso] " + texto)

    def repetidos(self):
        for tipo, n in sorted(self._por_tipo.items(), key=lambda kv: -kv[1]):
            if n > self.TETO:
                print(f"[ERRO]  … e mais {n - self.TETO} registro(s) com: {tipo}")


def carregar(caminho):
    with open(caminho, encoding="utf-8") as fh:
        return json.load(fh)


def varrer_strings(valor, campo, uid, rel, campos_vistos):
    """Percorre o dicionário inteiro; e-mail e telefone não se escondem em subobjeto."""
    if isinstance(valor, str):
        if RE_EMAIL.search(valor):
            rel.erro(f"{uid}: e-mail em '{campo}'")
        if RE_CPF.search(valor):
            rel.erro(f"{uid}: CPF em '{campo}'")
        if RE_TEL.search(valor) and campo not in ("entity_id", "foto_thumb"):
            rel.erro(f"{uid}: telefone em '{campo}'")
    elif isinstance(valor, dict):
        for k, v in valor.items():
            if str(k).strip().lower() in PROIBIDOS:
                rel.erro(f"{uid}: campo proibido '{campo}.{k}'")
            varrer_strings(v, f"{campo}.{k}", uid, rel, campos_vistos)
    elif isinstance(valor, list):
        for v in valor:
            varrer_strings(v, campo, uid, rel, campos_vistos)


def checar_features(features, origem, rel, autorizados):
    contagem = {"endereco": 0, "sem_endereco_autorizado": 0}
    uids = set()
    sem_coord = 0
    for i, f in enumerate(features):
        props = f.get("properties") or {}
        uid = props.get("uid") or f"#{i}"
        if props.get("uid"):
            if not UID_OK.fullmatch(str(props["uid"])):
                rel.erro(f"{origem} {uid}: uid fora do padrão IAX-000000")
            if props["uid"] in uids:
                rel.erro(f"{origem} {uid}: uid repetido")
            uids.add(props["uid"])
        else:
            rel.erro(f"{origem} {uid}: sem uid")

        geo = f.get("geometry") or {}
        if geo.get("type") != "Point":
            rel.erro(f"{origem} {uid}: geometria {geo.get('type')!r}, esperado Point")
            sem_coord += 1
        else:
            c = geo.get("coordinates") or []
            if not (isinstance(c, list) and len(c) >= 2):
                rel.erro(f"{origem} {uid}: coordenada ausente")
                sem_coord += 1
            else:
                lon, lat = c[0], c[1]
                if not (isinstance(lon, (int, float)) and isinstance(lat, (int, float))
                        and not isinstance(lon, bool) and not isinstance(lat, bool)
                        and math.isfinite(lon) and math.isfinite(lat)):
                    rel.erro(f"{origem} {uid}: coordenada não numérica {c[:2]!r}")
                    sem_coord += 1
                elif not (FAIXA[0] <= lon <= FAIXA[2] and FAIXA[1] <= lat <= FAIXA[3]):
                    rel.erro(f"{origem} {uid}: coordenada fora do Brasil ({lon:.4f}, {lat:.4f})")
                    sem_coord += 1

        varrer_strings(props, "properties", uid, rel, None)

        for problema in procedencia.conferir(props):
            rel.erro(f"{origem} {uid}: {problema}")

        end = str(props.get("endereco") or "").strip()
        if end:
            contagem["endereco"] += 1
            if props.get("uid") not in autorizados:
                contagem["sem_endereco_autorizado"] += 1
                rel.erro(f"{origem} {uid}: endereço publicado sem constar em "
                         "data/v5/enderecos_autorizados.json")
    return contagem, uids, sem_coord


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--camada", default=CAMADA)
    ap.add_argument("--payload", default=PAYLOAD)
    ap.add_argument("--sem-payload", action="store_true")
    args = ap.parse_args()

    rel = Relatorio()
    if not os.path.exists(args.camada):
        print(f"[ERRO]  camada ausente: {args.camada}")
        return 2
    if not os.path.exists(AUTORIZADOS):
        print(f"[ERRO]  lista de endereços autorizados ausente: {AUTORIZADOS}")
        return 2

    autoriz = carregar(AUTORIZADOS)
    autorizados = set(autoriz.get("uids") or [])
    if not autorizados:
        rel.erro("data/v5/enderecos_autorizados.json sem 'uids'")

    camada = carregar(args.camada)
    if camada.get("type") != "FeatureCollection":
        rel.erro("camada não é FeatureCollection")
    feats = camada.get("features") or []
    if not feats:
        rel.erro("camada sem feições")
        return 1
    cont_cam, uids_cam, sem_coord = checar_features(feats, "camada", rel, autorizados)
    rel.ok(f"camada: {len(feats)} feições, {len(uids_cam)} uids únicos, "
           f"{cont_cam['endereco']} endereços ({len(autorizados)} autorizados)")

    com_endereco = {f["properties"]["uid"] for f in feats
                    if str((f.get("properties") or {}).get("endereco") or "").strip()}
    sobrando = autorizados - com_endereco
    if sobrando:
        rel.aviso(f"{len(sobrando)} uid(s) na lista de autorizados sem endereço na camada "
                  f"(ex.: {', '.join(sorted(sobrando)[:3])})")

    if not args.sem_payload and os.path.exists(args.payload):
        pay = carregar(args.payload)
        fs = pay.get("features") or []
        if len(fs) != len(feats):
            rel.erro(f"payload: {len(fs)} feições contra {len(feats)} da camada")
        uids_pay = {(f.get("properties") or {}).get("uid") for f in fs}
        if uids_pay != uids_cam:
            rel.erro(f"payload: {len(uids_pay ^ uids_cam)} uid(s) de diferença para a camada")
        cont_pay, _, _ = checar_features(fs, "payload", rel, autorizados)
        rel.ok(f"payload: {len(fs)} feições, {cont_pay['endereco']} endereços, "
               f"build {pay.get('build')}")
    elif not args.sem_payload:
        rel.aviso(f"payload ausente ({os.path.basename(args.payload)}); "
                  "só a camada foi conferida")

    if sem_coord:
        rel.erro(f"{sem_coord} feição(ões) sem coordenada válida")
    if camada.get("metadata") != procedencia.METADATA:
        rel.aviso("camada sem bloco `metadata` de procedência (ou desatualizado) na raiz")

    rel.repetidos()
    print("-" * 60)
    if rel.erros:
        print(f"REPROVADO: {len(rel.erros)} erro(s), {len(rel.avisos)} aviso(s)")
        return 1
    print(f"APROVADO: 0 erro(s), {len(rel.avisos)} aviso(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prepara uma foto de fachada enviada por e-mail e liga à ficha de contribuição.

O formulário não aceita anexo; a foto chega por e-mail e fica em
`~/.hermes/cofre/ileaxe-privado/attachments/`. Este script:

1. abre a imagem e corrige a orientação;
2. remove EXIF (inclusive GPS e autoria) recriando a imagem em RGB;
3. reduz para no máximo 1200 px no lado maior e salva JPEG qualidade 82;
4. grava em `data/fotos/contribuicoes/<chave>.jpg`;
5. atualiza `campos_publicos.foto_thumb` no JSON da contribuição.

Não publica, não roda build e não altera a camada. A publicação continua sendo
decisão separada. A imagem original permanece em `~/.hermes/cofre/ileaxe-privado/` e não é versionada.

Uso:
    python3 scripts/ingest_foto_contribuicao.py \
        --arquivo ~/.hermes/cofre/ileaxe-privado/attachments/uid43_fachada.jpeg \
        --chave casa-oxaguian-cabocla-iara-florianopolis \
        --credito "Foto: Casa de Oxaguian e Cabocla Iara"

    # teste sem tocar no JSON nem no destino público
    python3 scripts/ingest_foto_contribuicao.py --arquivo ... --chave ... \
        --saida /tmp/teste.jpg --no-update
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Pillow não instalado. Instale com: python3 -m pip install Pillow")


REPO = Path(__file__).resolve().parent.parent
CONTRIB = REPO / "data" / "contribuicoes"
DEST = REPO / "data" / "fotos" / "contribuicoes"
MAX_LADO = 1200
QUALIDADE = 82


def slug(texto: str) -> str:
    texto = unicodedata.normalize("NFD", texto or "")
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", texto.lower()).strip("-") or "foto"


def achar_ficha(chave: str, entity_id: str | None) -> Path:
    for p in sorted(CONTRIB.glob("*.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if chave and d.get("chave") == chave:
            return p
        if entity_id and d.get("entity_id") == entity_id:
            return p
    raise SystemExit(f"Ficha não encontrada para chave={chave!r} entity_id={entity_id!r}")


def preparar(origem: Path, destino: Path) -> tuple[int, int]:
    with Image.open(origem) as im:
        im = ImageOps.exif_transpose(im)
        if im.mode in ("RGBA", "LA", "P"):
            fundo = Image.new("RGB", im.size, "white")
            im = im.convert("RGBA")
            fundo.paste(im, mask=im.split()[-1])
            im = fundo
        else:
            im = im.convert("RGB")
        im.thumbnail((MAX_LADO, MAX_LADO), getattr(Image, "Resampling", Image).LANCZOS)  # type: ignore[attr-defined]
        destino.parent.mkdir(parents=True, exist_ok=True)
        im.save(destino, "JPEG", quality=QUALIDADE, optimize=True, progressive=True)
        return im.size


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--arquivo", required=True, type=Path)
    ap.add_argument("--chave", default="")
    ap.add_argument("--entity-id", default="")
    ap.add_argument("--credito", default="")
    ap.add_argument("--saida", type=Path, default=None)
    ap.add_argument("--no-update", action="store_true")
    args = ap.parse_args()

    if not args.arquivo.exists():
        raise SystemExit(f"Arquivo não encontrado: {args.arquivo}")
    if not args.chave and not args.entity_id:
        raise SystemExit("Informe --chave ou --entity-id")

    if args.saida:
        destino = args.saida
    else:
        nome = slug(args.chave or args.entity_id) + ".jpg"
        destino = DEST / nome

    largura, altura = preparar(args.arquivo, destino)
    relativo = os.path.relpath(destino, REPO).replace(os.sep, "/")
    print(f"imagem: {destino} ({largura}x{altura}, {destino.stat().st_size} bytes)")
    print(f"caminho público: {relativo}")

    if args.no_update:
        print("JSON não alterado (--no-update)")
        return 0

    ficha = achar_ficha(args.chave, args.entity_id or None)
    d = json.loads(ficha.read_text(encoding="utf-8"))
    campos = d.setdefault("campos_publicos", {})
    campos["foto_thumb"] = relativo
    if args.credito:
        campos["foto_credito"] = args.credito
    ficha.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    os.chmod(destino, 0o644)
    print(f"ficha atualizada: {ficha}")
    print("próximo passo: rodar scripts/build_v5.py e publicar com autorização")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

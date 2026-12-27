"""Baixa a lista de municípios do IBGE e guarda em data/v5/municipios_ibge.json.

Serve para uma pergunta só: o valor que está em `municipio` é município ou bairro? A
camada herdou registros em que o campo traz bairro (ex.: "Federação", "Alto do Rosarinho"),
porque a fonte original preenchia assim. Sem a lista do IBGE não há como decidir isso sem
inventar; com ela, a decisão é mecânica e auditável.

A lista não é buscada pelo build: fica em cache versionado, para o build rodar offline e
para a decisão não mudar sem que o arquivo mude.
"""
import json
import os
import unicodedata
import urllib.request

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DESTINO = os.path.join(RAIZ, "data", "v5", "municipios_ibge.json")
URL = "https://servicodados.ibge.gov.br/api/v1/localidades/municipios"


def norm(s):
    s = unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode().lower()
    return " ".join("".join(c if c.isalnum() else " " for c in s).split())


def baixar():
    with urllib.request.urlopen(URL, timeout=120) as r:
        dados = json.load(r)
    por_uf = {}
    nomes = {}
    for m in dados:
        # Municípios de Fernando de Noronha e do DF vêm sem microrregião; a UF está em
        # regiao-imediata ou no campo plano "UF" quando o IBGE o devolve.
        micro = m.get("microrregiao")
        if micro:
            uf = micro["mesorregiao"]["UF"]["sigla"]
        else:
            imediata = m.get("regiao-imediata")
            if imediata:
                uf = imediata["regiao-intermediaria"]["UF"]["sigla"]
            else:
                uf = (m.get("UF") or {}).get("sigla") or "??"
        nome = m["nome"]
        por_uf.setdefault(uf, set()).add(norm(nome))
        nomes.setdefault(uf, {})[norm(nome)] = nome
    saida = {
        "fonte": URL,
        "consulta": "27/12/2026",
        "total": len(dados),
        "por_uf": {uf: sorted(n) for uf, n in sorted(por_uf.items())},
    }
    os.makedirs(os.path.dirname(DESTINO), exist_ok=True)
    with open(DESTINO, "w", encoding="utf-8") as fh:
        json.dump(saida, fh, ensure_ascii=False, indent=1, sort_keys=True)
    print("gravado", DESTINO, "| municípios:", len(dados), "| UFs:", len(por_uf))
    print("BA tem 'salvador'?", "salvador" in por_uf["BA"],
          "| tem 'federacao'?", "federacao" in por_uf["BA"])


if __name__ == "__main__":
    baixar()

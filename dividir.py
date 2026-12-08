#!/usr/bin/env python3
"""Divide a saída do Gemini (=== ARQUIVO: nome.md ===) em conteudo/*.md.
Uso: python3 dividir.py saida.txt [--rascunho]"""
import json, re, sys
from pathlib import Path
txt = Path(sys.argv[1]).read_text(encoding="utf-8")
rasc = "--rascunho" in sys.argv
partes = re.split(r"^=== ARQUIVO: (.+?) ===\s*$", txt, flags=re.M)
for nome, corpo in zip(partes[1::2], partes[2::2]):
    nome = nome.strip()
    if not re.fullmatch(r"[a-z0-9-]+\.md", nome):
        raise SystemExit(f"nome inválido: {nome}")
    corpo = corpo.strip() + "\n"
    m = re.match(r"^---\n(.*?)\n---\n", corpo, re.S)
    if m:  # aspas nos valores (títulos com dois-pontos quebram o YAML)
        linhas = []
        for l in m.group(1).splitlines():
            k, _, v = l.partition(":")
            linhas.append(f"{k}: {json.dumps(v.strip(), ensure_ascii=False)}" if k in ("titulo", "descricao") else l)
        corpo = "---\n" + "\n".join(linhas) + "\n---\n" + corpo[m.end():]
    if rasc:
        corpo = corpo.replace("\n---\n", "\nrascunho: true\n---\n", 1)
    Path(__file__).parent.joinpath("conteudo", nome).write_text(corpo, encoding="utf-8")
    print("ok", nome)

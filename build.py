#!/usr/bin/env python3
"""Gera o site estático em _site/ a partir de conteudo/*.md e categorias.yml."""
import html, json, re, shutil, sys
from pathlib import Path
import markdown, yaml

R = Path(__file__).parent
import hashlib
VER = hashlib.md5(b''.join(p.read_bytes() for p in sorted((R/'assets').glob('*.[cj]s*')))).hexdigest()[:8]
OUT = R / "_site"
BASE = "https://ajuda.nexalo.com.br"
E = html.escape
cats = yaml.safe_load((R / "categorias.yml").read_text(encoding="utf-8"))
catmap = {c["slug"]: c for c in cats}

def meses(d):
    m = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
    return f"{d.day} de {m[d.month-1]} de {d.year}"

arts = []
for f in sorted((R / "conteudo").glob("*.md")):
    t = f.read_text(encoding="utf-8")
    mt = re.match(r"^---\n(.*?)\n---\n(.*)$", t, re.S)
    if not mt:
        raise SystemExit(f"{f.name}: sem front matter")
    fm, body = yaml.safe_load(mt.group(1)), mt.group(2)
    if fm.get("rascunho") and "--rascunhos" not in sys.argv:
        continue
    for k in ("titulo", "categoria", "descricao"):
        if not fm.get(k):
            raise SystemExit(f"{f.name}: falta '{k}'")
    if fm["categoria"] not in catmap:
        raise SystemExit(f"{f.name}: categoria desconhecida '{fm['categoria']}'")
    txt = re.sub(r"<[^>]+>", " ", markdown.markdown(body))
    arts.append(dict(slug=f.stem, **fm, md=body, texto=" ".join(txt.split()),
                     min=max(1, round(len(txt.split()) / 200))))

def page(title, desc, path, main, busca=False):
    canon = BASE + path
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canon}"><link rel="icon" href="/assets/img/favicon.ico">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:type" content="website">
<link rel="stylesheet" href="/assets/ajuda.css?v={VER}"></head><body>
<header class="top"><div class="wrap"><a href="/" class="brand"><img src="/assets/img/nexalo-horizontal-escuro.webp" width="140" height="33" alt="Nexalo"><span>Central de Ajuda</span></a>
<nav><a href="https://www.nexalo.com.br">Site Nexalo</a><a class="btn" href="https://app.nexalo.com.br">Acessar plataforma</a></nav></div></header>
{main}
<footer><div class="wrap"><p>Precisa de mais ajuda? Escreva para <a href="mailto:suporte@nexalo.com.br">suporte@nexalo.com.br</a></p><p class="small">© Nexalo · <a href="https://www.nexalo.com.br">nexalo.com.br</a></p></div></footer>
<script src="/assets/busca.js?v={VER}" defer></script></body></html>"""

def card(a):
    return (f'<a class="art" href="/{a["slug"]}/"><b>{E(a["titulo"])}</b><span>{E(a["descricao"])}</span>'
            f'<small>{a["min"]} min de leitura</small></a>')

def w(path, content):
    p = OUT / path.strip("/") / "index.html" if path != "/404.html" else OUT / "404.html"
    p.parent.mkdir(parents=True, exist_ok=True); p.write_text(content, encoding="utf-8")

if OUT.exists(): shutil.rmtree(OUT)
OUT.mkdir()
shutil.copytree(R / "assets", OUT / "assets")
(OUT / "CNAME").write_text("ajuda.nexalo.com.br\n")
(OUT / ".nojekyll").write_text("")

hero = """<section class="hero"><div class="wrap"><p class="kick">Central de Ajuda Nexalo</p>
<h1>Como podemos ajudar você hoje?</h1><p>Tutoriais passo a passo em português sobre a plataforma Nexalo.</p>
<form id="busca" role="search" action="/" onsubmit="return false"><input id="q" type="search" placeholder="Digite sua dúvida (ex: domínio, whatsapp, e-mail, workflow)..." aria-label="Buscar" autocomplete="off"><button>Buscar</button></form>
<div id="res" class="res" hidden></div></div></section>"""

# home
usadas = [c for c in cats if any(a["categoria"] == c["slug"] for a in arts)]
cc = "".join(f'<a class="cat" href="/categoria/{c["slug"]}/"><b>{E(c["titulo"])}</b><span>{E(c["desc"])}</span>'
             f'<small>{sum(a["categoria"]==c["slug"] for a in arts)} artigo(s) →</small></a>' for c in usadas)
dest = [a for a in arts if a.get("destaque")] or arts[:6]
main = hero + f'<section class="wrap blk"><h2>Explore por categoria</h2><div class="grid">{cc}</div></section>' \
    + f'<section class="wrap blk"><h2>Dúvidas mais populares</h2><div class="list">{"".join(card(a) for a in dest)}</div></section>'
w("/", page("Central de Ajuda Nexalo | Tutoriais e suporte", "Tutoriais passo a passo da plataforma Nexalo: WhatsApp, e-mail, automações, CRM e IA.", "/", main))

# categorias
for c in usadas:
    l = "".join(card(a) for a in arts if a["categoria"] == c["slug"])
    m = f'<section class="wrap blk"><p class="crumb"><a href="/">Central de Ajuda</a> › {E(c["titulo"])}</p><h1>{E(c["titulo"])}</h1><p class="lead">{E(c["desc"])}</p><div class="list">{l}</div></section>'
    w(f'/categoria/{c["slug"]}/', page(f'{c["titulo"]} | Central de Ajuda Nexalo', c["desc"], f'/categoria/{c["slug"]}/', m))

# artigos
for a in arts:
    c = catmap[a["categoria"]]
    body = markdown.markdown(a["md"], extensions=["tables", "fenced_code", "toc"])
    up = a.get("atualizado")
    meta = f'{a["min"]} min de leitura' + (f' · Atualizado em {meses(up)}' if up else "")
    m = (f'<article class="wrap blk art-page"><p class="crumb"><a href="/">Central de Ajuda</a> › '
         f'<a href="/categoria/{c["slug"]}/">{E(c["titulo"])}</a></p><h1>{E(a["titulo"])}</h1><p class="meta">{meta}</p>'
         f'<div class="prose">{body}</div><div class="ajuda-box"><b>Não resolveu?</b> Escreva para '
         f'<a href="mailto:suporte@nexalo.com.br">suporte@nexalo.com.br</a>.</div></article>')
    w(f'/{a["slug"]}/', page(f'{a["titulo"]} | Central de Ajuda Nexalo', a["descricao"], f'/{a["slug"]}/', m))

w("/404.html", page("Página não encontrada | Central de Ajuda Nexalo", "Página não encontrada.", "/404.html",
  '<section class="wrap blk"><h1>Página não encontrada</h1><p><a href="/">Voltar à Central de Ajuda</a></p></section>'))

(OUT / "busca.json").write_text(json.dumps([dict(u=f'/{a["slug"]}/', t=a["titulo"], d=a["descricao"],
    c=catmap[a["categoria"]]["titulo"], x=a["texto"][:4000]) for a in arts], ensure_ascii=False), encoding="utf-8")
urls = ["/"] + [f'/categoria/{c["slug"]}/' for c in usadas] + [f'/{a["slug"]}/' for a in arts]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    + "".join(f"<url><loc>{BASE}{u}</loc></url>" for u in urls) + "</urlset>")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
print(f"{len(arts)} artigos, {len(usadas)} categorias -> _site/")

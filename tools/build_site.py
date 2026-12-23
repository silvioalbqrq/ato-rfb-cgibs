#!/usr/bin/env python3
"""Gera o site estático local a partir dos .md em docs/.
Visual: mesmo do Manual de Emissão de DFe (creme/verde-escuro/vermelho-tijolo,
Fraunces + Inter, cabeçalho fixo com navegação em pílula).
Uso: python3 tools/build_site.py
"""
import html, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

def inline(s):
    s = html.escape(s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<!\*)\*([^*\n]+)\*(?!\*)', r'<em>\1</em>', s)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2">\1</a>', s)
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+\.md)\)', lambda m: f'<a href="{m.group(2)[:-3]}.html">{m.group(1)}</a>', s)
    s = re.sub(r'(?<!href=")(?<!>)(https?://[^\s<\)]+)', r'<a href="\1">\1</a>', s)
    return s

def md2html(md):
    lines, out, i = md.splitlines(), [], 0
    in_ul = in_ol = False
    def close_lists():
        nonlocal in_ul, in_ol
        if in_ul: out.append('</ul>'); in_ul = False
        if in_ol: out.append('</ol>'); in_ol = False
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('```'):
            close_lists(); buf = []; i += 1
            while i < len(lines) and not lines[i].startswith('```'):
                buf.append(lines[i]); i += 1
            out.append('<pre><code>' + html.escape('\n'.join(buf)) + '</code></pre>'); i += 1; continue
        if re.match(r'^\|.*\|\s*$', ln) and i + 1 < len(lines) and re.match(r'^\|[\s:\-\|]+\|\s*$', lines[i+1]):
            close_lists()
            head = [c.strip() for c in ln.strip().strip('|').split('|')]
            out.append('<div class="table-card"><table><thead><tr>' +
                       ''.join(f'<th>{inline(c)}</th>' for c in head) + '</tr></thead><tbody>')
            i += 2
            while i < len(lines) and re.match(r'^\|.*\|\s*$', lines[i]):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                out.append('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in cells) + '</tr>'); i += 1
            out.append('</tbody></table></div>'); continue
        m = re.match(r'^(#{1,4})\s+(.*)', ln)
        if m:
            close_lists(); lvl = len(m.group(1))
            out.append(f'<h{lvl}>{inline(m.group(2))}</h{lvl}>'); i += 1; continue
        if re.match(r'^\s*---+\s*$', ln):
            close_lists(); out.append('<hr>'); i += 1; continue
        if ln.startswith('> '):
            close_lists(); buf = []
            while i < len(lines) and lines[i].startswith('>'):
                buf.append(lines[i][2:] if lines[i].startswith('> ') else lines[i][1:]); i += 1
            out.append('<blockquote>' + md2html('\n'.join(buf)) + '</blockquote>'); continue
        m = re.match(r'^\s*[-*]\s+(.*)', ln)
        if m:
            if in_ol: out.append('</ol>'); in_ol = False
            if not in_ul: out.append('<ul>'); in_ul = True
            out.append(f'<li>{inline(m.group(1))}</li>'); i += 1; continue
        m = re.match(r'^\s*\d+[.)]\s+(.*)', ln)
        if m:
            if in_ul: out.append('</ul>'); in_ul = False
            if not in_ol: out.append('<ol>'); in_ol = True
            out.append(f'<li>{inline(m.group(1))}</li>'); i += 1; continue
        if not ln.strip():
            close_lists(); i += 1; continue
        close_lists(); buf = [ln.strip()]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r'^(#{1,4}\s|[-*]\s|\d+[.)]\s|>\s|\||```)', lines[i]):
            buf.append(lines[i].strip()); i += 1
        out.append(f'<p>{inline(" ".join(buf))}</p>')
    close_lists()
    return '\n'.join(out)

LOGO = ('<span class="logo"><svg width="22" height="22" viewBox="0 0 24 24" fill="none">'
        '<path d="M6 2h9l5 5v15H6z" fill="#F6F1E5"/>'
        '<path d="M9 14l2.2 2.2L16 11" stroke="#D98A2B" stroke-width="2.2" fill="none" '
        'stroke-linecap="round" stroke-linejoin="round"/></svg></span>')

def header(prefix, active):
    def cls(k): return ' class="active"' if k == active else ''
    return f'''<header class="top"><div class="wrap">
<a class="brand" href="{prefix}index.html">{LOGO}<span>
<small>Atos RFB / CGIBS · IBS / CBS</small>
<strong>Atos Conjuntos e Atos Técnicos Conjuntos</strong></span></a>
<nav class="pills">
<a href="{prefix}index.html"{cls('inicio')}>Início</a>
<a href="{prefix}index.html#atos-conjuntos"{cls('conjuntos')}>Atos Conjuntos</a>
<a href="{prefix}index.html#atos-tecnicos"{cls('tecnicos')}>Atos Técnicos</a>
<a href="{prefix}fontes.html"{cls('fontes')}>Fontes</a>
</nav></div></header>'''

def footer(prefix):
    return f'''<footer><div class="wrap">
<div class="fname">Atos Conjuntos RFB/CGIBS</div>
<div class="ftag">IBS · CBS — Reforma Tributária</div>
<nav>
<a href="{prefix}index.html#atos-conjuntos">Atos Conjuntos</a>
<a href="{prefix}index.html#atos-tecnicos">Atos Técnicos Conjuntos</a>
<a href="{prefix}linha-do-tempo.html">Linha do tempo</a>
<a href="{prefix}glossario.html">Glossário</a>
<a href="{prefix}fontes.html">Fontes</a>
<a href="https://silvioalbqrq.github.io/manual-emissao-dfe/">Manual de Emissão de DFe</a>
</nav>
<div class="fine">Análise didática para estudo — conteúdo informativo, não substitui o texto oficial publicado no DOU e no site do CGIBS.</div>
</div></footer>'''

def page(title, body, prefix='', active='inicio'):
    return f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="Análise didática e detalhada dos Atos Conjuntos RFB/CGIBS e dos Atos Técnicos Conjuntos RFB/CGIBS, desde o nº 1, para estudo e leitura posterior.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}assets/css/style.css">
</head><body>
{header(prefix, active)}
<main class="wrap">{body}</main>
{footer(prefix)}
</body></html>'''

def meta(md, path):
    title = re.search(r'^#\s+(.*)', md, re.M).group(1).strip()
    short = title.split('—', 1)[1].strip() if '—' in title else title
    num = re.search(r'nº\s*(\d+)', title)
    ementa = ''
    m = re.search(r'\|\s*Ementa\s*\|\s*([^|]+)\|', md)
    if m: ementa = re.sub(r'\*\*', '', m.group(1)).strip()
    if not ementa:
        m = re.search(r'## 1\. Em linguagem simples\s*\n+(?:[-*]\s*)?(.+)', md)
        if m: ementa = re.sub(r'\*\*', '', m.group(1)).strip()
    if len(ementa) > 200: ementa = ementa[:197].rsplit(' ', 1)[0] + '…'
    data = ''
    m = re.search(r'\|\s*Número\s*\|\s*([^|]+)\|', md)
    if m: data = re.sub(r'\*\*', '', m.group(1)).strip()
    return dict(title=title, short=short, num=int(num.group(1)) if num else 999,
                ementa=ementa, data=data, stem=path.stem)

def collect(sub):
    items = []
    for p in sorted((ROOT / 'docs' / sub).glob('*.md')):
        md = p.read_text(encoding='utf-8')
        it = meta(md, p); it['md'] = md; it['sub'] = sub
        items.append(it)
    return sorted(items, key=lambda x: (x['num'], x['stem']))

def build_pages(items, active, label):
    for idx, it in enumerate(items):
        prev = items[idx-1] if idx > 0 else None
        nxt = items[idx+1] if idx + 1 < len(items) else None
        pager = '<div class="pager">'
        pager += f'<a href="{prev["stem"]}.html">← {html.escape(prev["short"][:60])}</a>' if prev else '<span></span>'
        pager += f'<a href="{nxt["stem"]}.html">{html.escape(nxt["short"][:60])} →</a>' if nxt else '<span></span>'
        pager += '</div>'
        body = (f'<div class="crumb"><a href="../index.html">Início</a> · {label}</div>'
                f'<article class="article">{md2html(it["md"])}</article>' + pager)
        out = ROOT / it['sub'] / f'{it["stem"]}.html'
        out.parent.mkdir(exist_ok=True)
        out.write_text(page(it['title'], body, prefix='../', active=active), encoding='utf-8')

def cards(items, featured_first=False):
    out = []
    for i, it in enumerate(items):
        lacuna = 'nao-confirmados' in it['stem']
        cls = 'card featured' if (featured_first and i == 0) else ('card lacuna' if lacuna else 'card')
        num = '24–26' if lacuna else f'{it["num"]:02d}'
        out.append(f'''<a class="{cls}" href="{it['sub']}/{it['stem']}.html" data-search="{html.escape((it['title']+' '+it['ementa']).lower())}">
<div class="num">{num}</div><h3>{html.escape(it['short'])}</h3>
<p>{html.escape(it['ementa'])}</p>
<div class="meta">{html.escape(it['data'])}</div>
<div class="open">Abrir análise →</div></a>''')
    return '\n'.join(out)

def main():
    conjuntos = collect('atos-conjuntos')
    tecnicos = collect('atos-tecnicos')
    build_pages(conjuntos, 'conjuntos', 'Atos Conjuntos RFB/CGIBS')
    build_pages(tecnicos, 'tecnicos', 'Atos Técnicos Conjuntos RFB/CGIBS')
    for extra in ['fontes', 'glossario', 'linha-do-tempo']:
        p = ROOT / 'docs' / f'{extra}.md'
        if p.exists():
            md = p.read_text(encoding='utf-8')
            t = re.search(r'^#\s+(.*)', md, re.M).group(1)
            body = f'<article class="article">{md2html(md)}</article>'
            (ROOT / f'{extra}.html').write_text(page(t, body, active='fontes' if extra == 'fontes' else 'inicio'), encoding='utf-8')
    n_conj = len([c for c in conjuntos if 'nao-confirmados' not in c['stem']])
    body = f'''
<div class="hero"><div>
<p class="eyebrow">Publicado para estudo · Atualizado em 23/12/2026</p>
<h1>Atos Conjuntos RFB/CGIBS, desde o nº 1</h1>
<p class="lead">Análise didática e detalhada de cada Ato Conjunto e de cada Ato Técnico
Conjunto da Receita Federal e do Comitê Gestor do IBS — o que a norma determina,
quem é afetado, vigência, o que ela <strong>não</strong> muda e o efeito para o
Simples Nacional. Sem inventar: confirmado, interpretação e lacuna vêm separados.</p>
<div class="seals"><span class="seal">✓ Fonte oficial CGIBS/RFB/DOU</span>
<span class="seal">▦ Duas séries, sem confundir os números</span>
<span class="seal">◷ Cobrança CBS/IBS: 01/03/2027</span></div>
</div>
<aside class="panel"><h3>Regra de leitura</h3>
<p>Ato Conjunto e Ato Técnico Conjunto são <strong>séries diferentes</strong> com a
mesma numeração: o nº 13 de uma não é o nº 13 da outra. E, pelo Comunicado Conjunto
de 23/12/2026, a cobrança de CBS, IBS e Imposto Seletivo começa em
<strong style="color:var(--link)">1º de março de 2027</strong> — prazos de 2027
citados nos atos devem ser relidos com esse marco.</p>
<div class="stats">
<div><b>{n_conj:02d}</b><span>Atos Conjuntos analisados</span></div>
<div><b>{len(tecnicos):02d}</b><span>Atos Técnicos analisados</span></div>
<div><b>01</b><span>Desde o primeiro ato</span></div>
</div></aside></div>

<section id="atos-conjuntos">
<p class="sec-eyebrow">Série normativa</p>
<h2 class="sec">Atos Conjuntos RFB/CGIBS</h2>
<p class="sec-sub">Regras de fundo e de procedimento assinadas pela Receita Federal e
pelo CGIBS: documentos fiscais, conformidade, cadastro, importação, regimes
específicos e recolhimento na transição.</p>
<div class="search"><input id="busca" type="search" placeholder="Buscar por número, tema ou palavra da ementa… (ex.: split, DeRE, Simples, importação)"></div>
<div class="grid" id="grid-conjuntos">{cards(conjuntos, featured_first=True)}</div>
</section>

<section id="atos-tecnicos">
<p class="sec-eyebrow">Série técnica</p>
<h2 class="sec">Atos Técnicos Conjuntos RFB/CGIBS</h2>
<p class="sec-sub">Aprovação e ratificação da documentação técnica — notas técnicas,
leiautes, manuais de integração e padrões operacionais de documentos fiscais,
DeRE, Duimp, DIR e Plataforma Pública do Split Payment. Em regra, não criam
obrigação nova: dão respaldo oficial à especificação que o ERP deve seguir.</p>
<div class="grid" id="grid-tecnicos">{cards(tecnicos)}</div>
</section>

<section><div class="band">
<p class="sec-eyebrow">Antes de aplicar qualquer prazo</p>
<h2>O relógio mudou: cobrança só em 01/03/2027</h2>
<p>O acordo homologado no STF e o Comunicado Conjunto RFB/CGIBS de 23/12/2026
mantiveram PIS/Cofins, IPI e IOF-Seguros até 28/02/2027, com destaque de CBS/IBS
apenas em teste nesse período. Cada página deste site traz o alerta onde o ato
original citava janeiro de 2027. Veja a <a href="linha-do-tempo.html">linha do tempo</a>
e as <a href="fontes.html">fontes oficiais</a>.</p>
</div></section>
<script>
const q=document.getElementById('busca');
q.addEventListener('input',()=>{{const t=q.value.toLowerCase().trim();
document.querySelectorAll('[data-search]').forEach(c=>{{
c.style.display=(!t||c.dataset.search.includes(t))?'':'none';}});}});
</script>'''
    (ROOT / 'index.html').write_text(
        page('Atos Conjuntos RFB/CGIBS — IBS e CBS', body, active='inicio'), encoding='utf-8')
    print(f'OK: {len(conjuntos)} atos conjuntos, {len(tecnicos)} atos técnicos -> index.html')

if __name__ == '__main__':
    main()

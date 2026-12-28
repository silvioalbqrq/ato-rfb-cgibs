#!/usr/bin/env python3
"""Gera o site estático local a partir dos .md em docs/.
Visual: mesmo do Manual de Emissão de DFe (creme/verde-escuro/vermelho-tijolo,
Fraunces + Inter, cabeçalho fixo com navegação em pílula).
Uso: python3 tools/build_site.py
"""
import html, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://silvioalbqrq.github.io/ato-rfb-cgibs/'

def inline(s):
    s = html.escape(s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<!\*)\*([^*\n]+)\*(?!\*)', r'<em>\1</em>', s)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2">\1</a>', s)
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+\.md)\)', lambda m: f'<a href="{m.group(2)[:-3]}.html">{m.group(1)}</a>', s)
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+\.html(?:#[^)\s]*)?)\)', r'<a href="\2">\1</a>', s)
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
                       ''.join(f'<th scope="col">{inline(c)}</th>' for c in head) + '</tr></thead><tbody>')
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
        m = re.match(r'^\s*(\d+)[.)]\s+(.*)', ln)
        if m:
            if in_ul: out.append('</ul>'); in_ul = False
            if not in_ol:
                start = int(m.group(1))
                out.append(f'<ol start="{start}">' if start != 1 else '<ol>'); in_ol = True
            out.append(f'<li>{inline(m.group(2))}</li>'); i += 1; continue
        if not ln.strip():
            close_lists(); i += 1; continue
        close_lists(); buf = [ln.strip()]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r'^(#{1,4}\s|[-*]\s|\d+[.)]\s|>\s|\||```)', lines[i]):
            buf.append(lines[i].strip()); i += 1
        out.append(f'<p>{inline(" ".join(buf))}</p>')
    close_lists()
    return '\n'.join(out)

LOGO = ('<span class="logo"><svg aria-hidden="true" focusable="false" width="27" height="27" viewBox="0 0 64 64">'
        '<rect x="31" y="9" width="23" height="30" rx="3" fill="#D98A2B"/>'
        '<path d="M12 19a3 3 0 0 1 3-3h14l8 8v24a3 3 0 0 1-3 3H15a3 3 0 0 1-3-3z" fill="#F6F1E5"/>'
        '<path d="M29 16l8 8h-8z" fill="#D7CDB5"/>'
        '<rect x="17" y="30" width="13" height="3.4" rx="1.7" fill="#123D2C"/>'
        '<rect x="17" y="37" width="13" height="3.4" rx="1.7" fill="#5F6A60"/>'
        '<circle cx="44" cy="45" r="11" fill="#9B2D23" stroke="#F6F1E5" stroke-width="2.5"/>'
        '<path d="M39.5 45.2l3.2 3.2 5.8-6" fill="none" stroke="#F6F1E5" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg></span>')

def header(prefix, active):
    def cls(k): return ' class="active" aria-current="page"' if k == active else ''
    return f'''<header class="top"><div class="wrap">
<a class="brand" href="{prefix}index.html">{LOGO}<span>
<small>Reforma Tributária · IBS / CBS</small>
<strong>Atos Conjuntos e Técnicos, Portarias, Outras Normas e Notas Técnicas</strong></span></a>
<nav class="pills" aria-label="Principal">
<a href="{prefix}index.html"{cls('inicio')}>Início</a>
<a href="{prefix}index.html#atos-conjuntos"{cls('conjuntos')}>Atos Conjuntos</a>
<a href="{prefix}index.html#atos-tecnicos"{cls('tecnicos')}>Atos Técnicos</a>
<a href="{prefix}index.html#portarias-conjuntas"{cls('portarias')}>Portarias Conjuntas</a>
<a href="{prefix}index.html#outras-normas"{cls('outras')}>Outras normas</a>
<a href="{prefix}index.html#notas-tecnicas"{cls('notas')}>Notas Técnicas</a>
<a href="{prefix}fontes.html"{cls('fontes')}>Fontes</a>
</nav></div></header>'''

def footer(prefix):
    return f'''<footer><div class="wrap">
<div class="fname">Atos RFB/CGIBS e demais normas da Reforma Tributária</div>
<div class="ftag">IBS · CBS — Reforma Tributária</div>
<nav aria-label="Rodapé">
<a href="{prefix}index.html#atos-conjuntos">Atos Conjuntos</a>
<a href="{prefix}index.html#atos-tecnicos">Atos Técnicos Conjuntos</a>
<a href="{prefix}index.html#portarias-conjuntas">Portarias Conjuntas</a>
<a href="{prefix}index.html#outras-normas">Outras normas da reforma</a>
<a href="{prefix}index.html#notas-tecnicas">Notas Técnicas, Informes e Diversos</a>
<a href="{prefix}index.html#comunicados">Comunicado do adiamento</a>
<a href="{prefix}linha-do-tempo.html">Linha do tempo</a>
<a href="{prefix}glossario.html">Glossário</a>
<a href="{prefix}fontes.html">Fontes</a>
<a href="https://silvioalbqrq.github.io/manual-emissao-dfe/">Manual de Emissão de DFe</a>
</nav>
<div class="fine">Análise didática para estudo — conteúdo informativo, não substitui o texto oficial publicado no DOU e no site do CGIBS. Atualizado em 28/12/2026.</div>
</div></footer>'''

# Ícone próprio da página da IN RFB nº 2.356/2026 (26/12/2026): percentual
# creme/vermelho-tijolo sobre verde escuro. Fonte: assets/in-rfb-2356/favicon.svg;
# os PNG 32/180 vão embutidos em data URI porque o push do conector é só texto.
IN2356_PNG32 = 'iVBORw0KGgoAAAANSUhEUgAAACAAAAAgBAMAAACBVGfHAAAAMFBMVEX9/PPf3dC8vK+KjX9GUUIWQC8TQC4TPi0SPi0rPS0SPSwRPSxvLSEPOikEMiADDwofBxVnAAABYklEQVR42l2SsU8CMRTGC/wDELyNGAJxMwYQNzxjnDVBY4gQuspE4sBy5BgZTBwcHB2x5C1OhskQZG2cPM9ockaPOweFxZmcr3eNpzRpmvfr+/q+9pV43hR+h+V5xJs3QtB9RXAMf0bXI/NTXDURVHD2h8QFYLUXDK6mAjfJE0D7o4IBLbpIzggmGPnEhtmbpO5NTEHQ3ickWtdPSuNdzQc0Fy0QlWZ4vh6AQXxtllYmKb7k+BJmxFWaU8qlO7UKYcYyKp4BwjOKUiGALqqc80AB0sdmhhdcTQLQnYtvVHzeaBKwmrXNR1uHHekUCc3ygp1ISmMAPRsVaUJWTAkoKtZJNh1zJOgkeeYtOnuP1ALQs1e5Uo45duRS84FQqOUwgxmocOzwDPZQGiuPBlZRZBX9a7RX1Q+kD3xk1txxgFlH1BSP7AqnFm61bsVdmkGjWv4FMO5fE6+x0Mr/zR4iWPgOP8TDInC4JetRAAAAAElFTkSuQmCC'
IN2356_PNG180 = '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'

def page(title, body, prefix='', active='inicio', desc=None, path='', icon=None):
    if not desc:
        desc = 'Análise didática dos Atos Conjuntos e Técnicos RFB/CGIBS, Portarias Conjuntas, outras normas e Notas Técnicas, Informes e Diversos da Reforma Tributária.'
    desc = desc[:160].rsplit(' ', 1)[0] if len(desc) > 160 else desc
    url = SITE + path
    t, d = html.escape(title), html.escape(desc)
    if icon == 'in-rfb-2356':
        icon_tags = (f'<link rel="icon" type="image/svg+xml" href="{prefix}assets/in-rfb-2356/favicon.svg">\n'
                     f'<link rel="icon" type="image/png" sizes="32x32" href="data:image/png;base64,{IN2356_PNG32}">\n'
                     f'<link rel="apple-touch-icon" sizes="180x180" href="data:image/png;base64,{IN2356_PNG180}">\n'
                     '<meta name="theme-color" content="#123D2C">')
    else:
        icon_tags = (f'<link rel="icon" href="{prefix}assets/favicon.ico" sizes="16x16 32x32 48x48">\n'
                     f'<link rel="icon" type="image/svg+xml" href="{prefix}assets/favicon.svg">\n'
                     f'<link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png">')
    return f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="pt_BR">
<meta property="og:image" content="{SITE}assets/icon-256.png">
{icon_tags}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}assets/css/style.css">
</head><body>
<a class="skip" href="#conteudo">Ir para o conteúdo</a>
{header(prefix, active)}
<main class="wrap" id="conteudo" tabindex="-1">{body}</main>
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
    m = re.search(r'\|\s*(?:Número|Documento)\s*\|\s*([^|]+)\|', md)
    if m: data = re.sub(r'\*\*', '', m.group(1)).strip()
    return dict(title=title, short=short, num=int(num.group(1)) if num else 999,
                ementa=ementa, data=data, stem=path.stem)

def collect(sub):
    items = []
    for p in sorted((ROOT / 'docs' / sub).glob('*.md')):
        md = p.read_text(encoding='utf-8')
        it = meta(md, p); it['md'] = md; it['sub'] = sub
        items.append(it)
    return sorted(items, key=lambda x: x['stem']) if sub in ('outras-normas','notas-tecnicas') else sorted(items, key=lambda x: (x['num'], x['stem']))

def official_link(it):
    m = re.search(r'##\s*9\. Fontes oficiais(.*)', it['md'], re.S)
    urls = [u.rstrip(').,;') for u in re.findall(r'https?://[^\s)\]]+', m.group(1) if m else it['md'])]
    direto = next((u for u in urls if any(k in u for k in ('in.gov.br', 'normas.receita', '/upload/', 'planalto.gov.br', 'presidencia.gov.br', 'normas.leg.br'))), None)
    url = direto or (urls[0] if urls else '')
    if not url:
        url = {'atos-conjuntos': 'https://cgibs.gov.br/atos-conjuntos', 'portarias-conjuntas': 'https://www.cgibs.gov.br/portarias-conjuntas'}.get(it['sub'], 'https://www.cgibs.gov.br/atos-tecnicos-conjuntos')
    rotulo = ('Documento oficial' if it['sub'] == 'comunicados' else 'Texto oficial da portaria' if it['sub'] == 'portarias-conjuntas' else 'Texto oficial da norma' if it['sub'] in ('outras-normas','notas-tecnicas') else 'Texto oficial do ato') if direto else 'Página oficial sobre o documento'
    return f'<p class="ato-link"><strong>{rotulo}:</strong> <a href="{html.escape(url, quote=True)}" target="_blank" rel="noopener noreferrer">{html.escape(url)}</a></p>'

def build_pages(items, active, label):
    for idx, it in enumerate(items):
        prev = items[idx-1] if idx > 0 else None
        nxt = items[idx+1] if idx + 1 < len(items) else None
        pager = '<div class="pager">'
        pager += f'<a href="{prev["stem"]}.html">← {html.escape(prev["short"][:60])}</a>' if prev else '<span></span>'
        pager += f'<a href="{nxt["stem"]}.html">{html.escape(nxt["short"][:60])} →</a>' if nxt else '<span></span>'
        pager += '</div>'
        seal = ('<img src="../assets/in-rfb-2356/favicon.svg" width="20" height="20" alt="" aria-hidden="true" '
                'style="vertical-align:-4px;margin-right:6px;border-radius:5px">') if it['stem'] == 'in-rfb-2356-2026' else ''
        body = (f'<div class="crumb">{seal}<a href="../index.html">Início</a> · {label}</div>'
                f'<article class="article">{md2html(it["md"])}</article>' + official_link(it) + pager)
        out = ROOT / it['sub'] / f'{it["stem"]}.html'
        out.parent.mkdir(exist_ok=True)
        out.write_text(page(it['title'], body, prefix='../', active=active,
                            desc=f"{it['title']} — {it['ementa']}",
                            path=f"{it['sub']}/{it['stem']}.html",
                            icon='in-rfb-2356' if it['stem'] == 'in-rfb-2356-2026' else None), encoding='utf-8')

def cards(items, featured_first=False):
    out = []
    for i, it in enumerate(items):
        lacuna = 'nao-confirmados' in it['stem']
        cls = 'card featured' if (featured_first and i == 0) else ('card lacuna' if lacuna else 'card')
        num = '24–26' if lacuna else ('23/12' if it['sub'] == 'comunicados' else 'NT' if it['sub'] == 'notas-tecnicas' else f'{it["num"]:02d}')
        out.append(f'''<a class="{cls}" href="{it['sub']}/{it['stem']}.html" data-search="{html.escape((it['title']+' '+it['ementa']).lower())}">
<div class="num">{num}</div><h3>{html.escape(it['short'])}</h3>
<p>{html.escape(it['ementa'])}</p>
<div class="meta">{html.escape(it['data'])}</div>
<div class="open">Abrir análise →</div></a>''')
    return '\n'.join(out)

def main():
    conjuntos = collect('atos-conjuntos')
    tecnicos = collect('atos-tecnicos')
    comunicados = collect('comunicados')
    portarias = collect('portarias-conjuntas')
    outras = collect('outras-normas')
    notas = collect('notas-tecnicas')
    build_pages(conjuntos, 'conjuntos', 'Atos Conjuntos RFB/CGIBS')
    build_pages(tecnicos, 'tecnicos', 'Atos Técnicos Conjuntos RFB/CGIBS')
    build_pages(comunicados, 'inicio', 'Comunicados — documento relacionado')
    build_pages(portarias, 'portarias', 'Portarias Conjuntas')
    build_pages(outras, 'outras', 'Outras normas da Reforma Tributária')
    build_pages(notas, 'notas', 'Notas Técnicas da Reforma Tributária')
    for extra in ['fontes', 'glossario', 'linha-do-tempo']:
        p = ROOT / 'docs' / f'{extra}.md'
        if p.exists():
            md = p.read_text(encoding='utf-8')
            t = re.search(r'^#\s+(.*)', md, re.M).group(1)
            body = f'<article class="article">{md2html(md)}</article>'
            (ROOT / f'{extra}.html').write_text(page(t, body, active='fontes' if extra == 'fontes' else 'inicio', desc=f'{t} — Atos, Portarias, outras normas e Notas Técnicas da Reforma Tributária (IBS/CBS).', path=f'{extra}.html'), encoding='utf-8')
    n_conj = len([c for c in conjuntos if 'nao-confirmados' not in c['stem']])
    body = f'''
<div class="hero"><div>
<p class="eyebrow">Publicado para estudo · Atualizado em 28/12/2026</p>
<h1>Atos Conjuntos e Técnicos RFB/CGIBS — e as demais normas da Reforma Tributária</h1>
<p class="lead">Análise didática e detalhada, para estudo e leitura posterior, dos
<strong>Atos Conjuntos RFB/CGIBS nº 1 a 27</strong> e dos <strong>Atos Técnicos
Conjuntos nº 1 a 17</strong>, das <strong>Portarias Conjuntas</strong> da Reforma
Tributária e da administração tributária, das <strong>Outras normas da Reforma
Tributária</strong> e das <strong>Notas Técnicas, Informes Técnicos e Diversos</strong>
do Portal da NF-e — mais o <strong>Comunicado Conjunto</strong> do adiamento, como
documento relacionado. Em cada página: o que a norma determina, quem é afetado,
vigência, o que ela <strong>não</strong> muda e o efeito para o Simples Nacional.
Sem inventar: confirmado, interpretação e lacuna vêm separados.</p>
<div class="seals"><span class="seal">✓ Fonte oficial CGIBS/RFB/DOU</span>
<span class="seal">▦ Cinco seções + documento relacionado, sem confundir os números</span>
<span class="seal">◷ Cobrança CBS/IBS: 01/03/2027</span></div>
</div>
<aside class="panel"><h3>Regra de leitura</h3>
<p>Este site reúne <strong>cinco seções</strong> — Atos Conjuntos (nº 1 a 27),
Atos Técnicos Conjuntos (nº 1 a 17), Portarias Conjuntas, Outras normas da
Reforma Tributária e Notas Técnicas, Informes Técnicos e Diversos do Portal
da NF-e — mais o Comunicado Conjunto, documento relacionado fora dos
contadores. São <strong>séries e espécies diferentes</strong>: a numeração das
portarias conjuntas é compartilhada por composições variadas de signatários
(MF/CGIBS, STN/SOF, RFB/PGFN/MF, STN/RFB/MF) e a das notas técnicas se repete
por documento fiscal — o nº 17 de uma não é o nº 17 da outra. E, pelo Comunicado Conjunto
de 23/12/2026, a cobrança de CBS, IBS e Imposto Seletivo começa em
<strong style="color:var(--link)">1º de março de 2027</strong> — prazos de 2027
citados nos atos devem ser relidos com esse marco.</p>
<div class="stats">
<div><b>{n_conj:02d}</b><span>Atos Conjuntos analisados</span></div>
<div><b>{len(tecnicos):02d}</b><span>Atos Técnicos analisados</span></div>
<div><b>{len(portarias):02d}</b><span>Portarias Conjuntas analisadas</span></div>
<div><b>{len(outras):02d}</b><span>Outras normas da reforma</span></div>
<div><b>{len(notas):02d}</b><span>Notas Técnicas, Informes e Diversos</span></div>
</div></aside></div>

<section id="comunicados">
<p class="sec-eyebrow">Documento relacionado · incluído em 24/12/2026</p>
<h2 class="sec">Comunicado Conjunto do adiamento</h2>
<p class="sec-sub">Não é Ato Conjunto nem Ato Técnico Conjunto e não entra na
contagem das demais seções: é o comunicado de orientação da RFB e do CGIBS, de
23/12/2026, que fixa a cobrança de CBS, IBS e Imposto Seletivo a partir de
<strong>01/03/2027</strong>, o destaque apenas em teste até 28/02/2027 e a
exceção expressa do Simples puro nesse período.</p>
<div class="search"><label for="busca" class="visually-hidden">Buscar nas normas e no comunicado</label><input id="busca" type="search" aria-describedby="busca-resultado" placeholder="Buscar por número, tema ou palavra da ementa… (ex.: adiamento, split, DeRE, Simples, importação)"></div><p id="busca-resultado" class="search-count" role="status" aria-live="polite"></p>
<div class="grid" id="grid-comunicados">{cards(comunicados)}</div>
</section>

<section id="atos-conjuntos">
<p class="sec-eyebrow">Série normativa</p>
<h2 class="sec">Atos Conjuntos RFB/CGIBS</h2>
<p class="sec-sub">Regras de fundo e de procedimento assinadas pela Receita Federal e
pelo CGIBS: documentos fiscais, conformidade, cadastro, importação, regimes
específicos e recolhimento na transição.</p>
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

<section id="portarias-conjuntas">
<p class="sec-eyebrow">Portarias conjuntas da Reforma Tributária e da administração tributária · incluídas em 25/12/2026</p>
<h2 class="sec">Portarias Conjuntas</h2>
<p class="sec-sub">Duas composições, sem confundir: as <strong>MF/CGIBS</strong>
(Ministro da Fazenda + CGIBS), da lista oficial do CGIBS — disposições comuns
dos regulamentos, metodologia das alíquotas de combustíveis e percentuais de
2027 do crédito presumido — e as de <strong>outras composições</strong> ligadas
à Reforma Tributária e à administração tributária, incluídas em 25/12/2026:
STN/SOF nº 2 (código orçamentário do imposto pós-EC 132/2023), RFB/PGFN/MF
nº 6 (devedor contumaz) e STN/RFB/MF nº 18 (pré-autorização de pagamentos no
Siafi). A numeração é compartilhada entre composições: a Portaria Conjunta
nº 17 não é o Ato Conjunto nº 17 nem o Ato Técnico Conjunto nº 17.</p>
<div class="grid" id="grid-portarias">{cards(portarias)}</div>
</section>

<section id="outras-normas">
<p class="sec-eyebrow">Varredura por data no Normas da Receita · novembro–dezembro/2026 · incluídas em 25/12/2026, IN RFB nº 2.356/2026 em 26/12/2026, análise da IN RFB nº 2.353/2026 aprofundada em 28/12/2026</p>
<h2 class="sec">Outras normas da Reforma Tributária</h2>
<p class="sec-sub">Normas de outras espécies — decreto, resolução do CGIBS,
medida provisória, instrução normativa, atos declaratórios e portarias da
Receita e do Ministério da Fazenda — localizadas na consulta por data do
sistema <strong>Normas da Receita Federal</strong> (novembro e dezembro de
2026) e incluídas em 25/12/2026 por fazerem referência à Reforma Tributária —
mais a IN RFB nº 2.356/2026 (retenções de IR e CSLL), incluída em 26/12/2026
a pedido de Silvio, e a análise aprofundada da IN RFB nº 2.353/2026 (Dirbi),
de 28/12/2026, também a pedido dele, com card na aba Normas do HubFiscal. Não são Atos Conjuntos, Atos Técnicos Conjuntos nem Portarias Conjuntas e
não entram nos contadores das demais seções. Normas sem referência à reforma
ficaram fora; atos internos de governança do CGIBS e normas de transição
apenas consequencial ficaram registrados como fila nas
<a href="fontes.html">fontes</a>.</p>
<div class="grid" id="grid-outras">{cards(outras)}</div>
</section>

<section id="notas-tecnicas">
<p class="sec-eyebrow">Portal da NF-e e portais DF-e · incluídas em 25/12/2026, Informes Técnicos e Diversos em 26/12/2026</p>
<h2 class="sec">Notas Técnicas, Informes Técnicos e Diversos</h2>
<p class="sec-sub">Especificações técnicas dos documentos fiscais eletrônicos —
leiaute, campos, validações, eventos e tabelas de IBS, CBS e Imposto Seletivo —
localizadas na lista de Notas Técnicas do <strong>Portal da NF-e</strong> indicada
por Silvio e nos portais dos demais DF-e, incluídas em 25/12/2026. Em 26/12/2026, a pedido de Silvio, a aba Documentos do Portal da NF-e foi conferida nas opções <strong>Informes Técnicos</strong> e <strong>Diversos</strong>: entraram os informes complementares da reforma e as planilhas de tabelas de Diversos, sem duplicar a página de informes de tabelas. Nota Técnica
não é Ato Conjunto nem Ato Técnico Conjunto: é o documento técnico que os atos
técnicos aprovam. A numeração se repete por documento — a NT 2026.005 da NF-e
não é a NT 2026.005 do CT-e. NTs sem referência à reforma ficaram fora, com
registro nas <a href="fontes.html">fontes</a>.</p>
<div class="grid" id="grid-notas">{cards(notas)}</div>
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
const q=document.getElementById('busca'), out=document.getElementById('busca-resultado');
const norm=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
q.addEventListener('input',()=>{{const t=norm(q.value.trim());let n=0;
document.querySelectorAll('[data-search]').forEach(c=>{{
const ok=!t||norm(c.dataset.search).includes(t);c.style.display=ok?'':'none';if(ok)n++;}});
out.textContent=t?`${{n}} ${{n===1?'resultado encontrado':'resultados encontrados'}}`:'';}});
</script>'''
    (ROOT / 'index.html').write_text(
        page('Atos, Portarias, Outras Normas e Notas Técnicas da Reforma Tributária — IBS/CBS', body, active='inicio'), encoding='utf-8')
    print(f'OK: {len(conjuntos)} atos conjuntos, {len(tecnicos)} atos técnicos, {len(portarias)} portarias conjuntas, {len(outras)} outras normas, {len(notas)} notas técnicas, {len(comunicados)} comunicado(s) -> index.html')

if __name__ == '__main__':
    main()

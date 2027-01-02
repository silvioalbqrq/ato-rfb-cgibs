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
<a href="{prefix}notas-tecnicas.html"{cls('notas')}>Notas Técnicas</a>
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
<a href="{prefix}notas-tecnicas.html">Normas e Informes Técnicos</a>
<a href="{prefix}index.html#comunicados">Documentos relacionados</a>
<a href="{prefix}linha-do-tempo.html">Linha do tempo</a>
<a href="{prefix}glossario.html">Glossário</a>
<a href="{prefix}fontes.html">Fontes</a>
<a href="https://silvioalbqrq.github.io/manual-emissao-dfe/">Manual de Emissão de DFe</a>
</nav>
<div class="fine">Análise didática para estudo — conteúdo informativo, não substitui o texto oficial publicado no DOU e no site do CGIBS. Atualizado em 02/01/2027.</div>
</div></footer>'''

# Ícone próprio da página da IN RFB nº 2.356/2026 (26/12/2026): percentual
# creme/vermelho-tijolo sobre verde escuro. Fonte: assets/in-rfb-2356/favicon.svg;
# os PNG 32/180 vão embutidos em data URI porque o push do conector é só texto.
IN2356_PNG32 = 'iVBORw0KGgoAAAANSUhEUgAAACAAAAAgBAMAAACBVGfHAAAAMFBMVEX9/PPf3dC8vK+KjX9GUUIWQC8TQC4TPi0SPi0rPS0SPSwRPSxvLSEPOikEMiADDwofBxVnAAABYklEQVR42l2SsU8CMRTGC/wDELyNGAJxMwYQNzxjnDVBY4gQuspE4sBy5BgZTBwcHB2x5C1OhskQZG2cPM9ockaPOweFxZmcr3eNpzRpmvfr+/q+9pV43hR+h+V5xJs3QtB9RXAMf0bXI/NTXDURVHD2h8QFYLUXDK6mAjfJE0D7o4IBLbpIzggmGPnEhtmbpO5NTEHQ3ickWtdPSuNdzQc0Fy0QlWZ4vh6AQXxtllYmKb7k+BJmxFWaU8qlO7UKYcYyKp4BwjOKUiGALqqc80AB0sdmhhdcTQLQnYtvVHzeaBKwmrXNR1uHHekUCc3ygp1ISmMAPRsVaUJWTAkoKtZJNh1zJOgkeeYtOnuP1ALQs1e5Uo45duRS84FQqOUwgxmocOzwDPZQGiuPBlZRZBX9a7RX1Q+kD3xk1txxgFlH1BSP7AqnFm61bsVdmkGjWv4FMO5fE6+x0Mr/zR4iWPgOP8TDInC4JetRAAAAAElFTkSuQmCC'
IN2356_PNG180 = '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'

# Ícone próprio da página da IN RFB nº 2.353/2026 (28/12/2026): lista da
# Dirbi (documento creme com linhas) e selo de conferido verde sobre azul
# marinho. Fonte: assets/in-rfb-2353/favicon.svg; PNG 32/180 em data URI,
# como o da IN nº 2.356/2026.
IN2353_PNG32 = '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'
IN2353_PNG180 = 'iVBORw0KGgoAAAANSUhEUgAAALQAAAC0CAYAAAA9zQYyAAAmEUlEQVR42u2deZxdVZXvv2vvc+69NVcllYkkjAlDCMEMIqBSMoR50G5LP/BUlOY58LoRtdX2qY+m1X7264/TU9vXbYsKiq1BQWYCCgkgEAgCCZEpgZAEyFzzHc7Ze70/zq1KQsYidVN1qfPzkw+fT1nDved+zzq/tfbaawuVl9DWZlm0yAE68NUpJ9a0jGmd6004ERe/X0VyqG8QkdNIVQ1SxAjqn1XlWTHGiLo/oOZlbap/oPPBG7bu8N1tbQGL3uPhGl9Z2Cqmqw3tK4QFC1z/Vxre9lfTrfqzFJ2n6k8VmComkO2vkXqXolJNEoOI2e4jVBT/Gsoy4M9e9ebuZbc+ui2Y7czFCAd6xxfceGL7GFOIPozXixQ9SWyYGwBXPah6BEUBQWD7q5OqKiK1qi/TlPAk1ogxICb5nL17TkVutWp/vvXpm5YP/GR7ux1qsGVIf1d7u+l/gc2zL5il3nwOOENMcBDqUR+DqgNRBFvZJ0Sq4Yc8+ZxFrGAtGkdFMeZh9Xy/8+mbf7eNwatlqKzI0AC13Z3WfOx5x2ODT6vofxMTZNTH4L1L/pKYFOJRybdHxSMEYgNQUPUPi8i/dDx58++3Y8jvkGcNA9ADUbll7hlNrlTzP0TMNWJtoC5KorGkEKfa2Z6IDSxiQaObwf1jx5O3PzVgWfcjWu8HaNv+cMvMc89TY3+AzRyqrgRKnFqKVHuP2qjY0Kp3TuBrHX2lb/LiXcWkIrIoPoBAt1tY4JjRnmnMlP7eiPkG3qPepyCnGiTXyVPcBFnxLrpL4+Lfdj1z18o3mzAOvqLQnsDcMuP8g5vC0u+NCb+hcRyrOo8QpDCnGlxIFQuIjwqRGHu22MySxlnnncWCBS5hbXAa3A+0tQXccYdrnHnOPIJwsYiZpXEUJyBLCnKq/QPbO4dInbGZD2XGH14q3nfzYtraAlav9kMPdNnXNM48Z54JMgsFxqp3ZZhTpRoSqA3g8d6ZIDs/M35aqbhk4aCgtoOFWWxmoSAtmtxNKcyphhxrBME7Z4LM/My4aVFxycJF+wr1PgDdblk9YDPuMdtgtum1T1VRqNU5E2bmZ1r3Heq9QHm1gX/zjTPPmSdBZqFRk8Kc6sBBTTlSh5n5udbDo8KSe/YKtd0zzNf42qPPmhSE2UdEaFHvfApzqgMOtXOxhLn5wbhD15aW3Lt0T1Db3f+i8Ya57wpqTf7XInamujhOYU41PPZDBa/OiD0lN/bohcXH736V9nbLihU7LZOb3SSBFha4xtKrXxCbPUtdFKcJYKphZNqgTkTMGA30J5Pmnl+7XQTfS4Tur2jMOu8sE2Sv1bgUIRKmFzXV8DItBu8iE2amlGI3uXjfzTftynrYncL76o8y9qimeh/InUAjqJCu/qUaGVBbnIuNDefUtB75eOGxhc+90XqYna3GNT7K+CuNzRyM9443szyeKlXFpAKKE/0ah1yae6P1sDv46dWrff2x7z3GGBagThHS1s9UI9B6aGyCzORM2JMv3nfTDiuJ20XfdgHUGPclsYFB8SnMqUZo3cOqj1REPtM4o31MsvlWZTugrzawwNcfe+4xIuZidZGmPRqpRjTS3nsJwlZs/lNwjaf9AwYoQ9u+QliAN8b8g1gbaPzWWA0UEayR/dvT85aiALwq3utb4c0YXKwgVzbOOPNHXQsWbKXc8imANh1/UbN6/5wxZpyqo5rbQY1JWgEKpYi+fHHbpzmayRYB9WTCkNqaLMYIzvnqfk+qXoKM0bjY3rns9t9Cmw2YOzdg6dJY1X/YhJnxGhWrOjoHgaW7t0AUxUw/ZCLzZh7Ge044hoMmjkXjGBmNbdsixLHjzgeX89Szq3nqLy9RKMW0NNXhvaJapXe6oIoqYj4L3AiLvJR9tG+cdf4iseG7cZGH6gNaAGMNWzZ3MXvmYfz9f7+Q89/zNhqbm1OvkYQzwOAKeZauWMX3fnYnv7r9YWprsmTDAOd9db6pJBUsaFw8ruuZu1YKQMuM8w/2gf0L4mvKj2WprgCUTDjp6snzmY+ew9V/1059UyOU+ogjl5Zqtvv8rbWQywKWX9+ymM/+88/Z3NlLXU22Oi2IEkuYCYiiqzqW3fK9AEADuUiCoLZa7YYIbN3aw//5wiV8/oqLodhF3NOFtZbAputCb4zT2pfHe+WDF57GkYdM4JzLv0lnT57aXLYaI7Wo96j4vwa+b+Bqo+hJoApSdWbKGkNnVx//+oWL+fwVHyDq2Yp6TxDYdJfj7qyZMQSBJerewuzjj+Ku//wHmuprKUUxptoummBQh8CM+iPPH2MBmx2f/Vegudr6NqwxdHb3cf6ps/n+1z5B3NdLYMzoTPzezPWzhiifZ/LBhzK+KcuNdy+hpiZTbUmigHoxQa2x0QO2/vgZJxkJr0B9Vc3TEAGnntpclpt/8GmaGusQF2NMCvNgoXbFPmbPPprHnnyBFS+upSZXZVArXow1qn6rMV4OFjG5xHJU0wdh6e7q4/1nncAhhx+KzxcwJvXLbzbIKcJVHz4LreJavVczzQjmwjLlVfVWVBVjLe89fW7SdpLajDctYwyUCrxj7nSmHTKBfKFUXbZNxKqPEfQUoyK5avwQojhmbEsDM4+cgvgotRr7ad80djQ0NXDc9CkUS9Vp3URMjQEaqm1N2BhDvhBx7BEHMXXqeLQYpYngfj+uFdWQtrcfg4+qdUVVMQKnq3dUY/3Za9p2NNSRutqvaZpFpXpr5QPpJUiVAp0qVQp0qlQp0KlSpUCnSoFOlSoFOlWqFOhUqVKgU6VKgU41CpVOR9qFVMF7X+6oHZlNOtZI2pCVAr1vINvQYmvqRvADTMGVcMUSgqStsynQu4JZEWOwNQ3ku7p48MHHeG1jB2FoR8wuDim/TmsNbW8/molTJoHG+Hwx3a2TAr1N3ntMGFIoxnz/pzfykwX3s3LNeuJSNPJ2wihghPFjGzm/bTZf/NRFHHnEVFxvbzJzIwU6jcwmDCnGnvYrv8Ntdz1KbUsDDXU1mIbaEbjVMhnSVyhGXHvj/dx2/5+548dfZO7so/G9PZhRPodkVAOtgIqhWHJ84O++xW1/fIJxB7USxQ7vPSN55ooRoXVsE919Bc65/Jvcfe2XmD3zCFyxgB3F9mNU387OOUyulmt/cy+33v0Y41ubKUVxVWzhV5J9lXU1WTZ19PC5/309zvlRX/kYtUCrKjYIiPt6+Y/f3EdNUx1R7KrufUSxo6WpjgeWPsejj6/A5Gqrf0xuCvSbSQQVyWR59Mnnefal18hlw6rdTydA7Dy/vfdxkNE94H10ZxBi2NLZS/Etsmt8w5auUV/lGPXFyyQqV39ME6F6B5enQA8FAAIuZsbhk2huqiOuZt8poE6ZfcyhjPaDy0Yt0MYIvlRk+vRDOOn46eTzRWyV1nCdU5qa6njf6XPBRdU3EjcFemikqmAsn/+b84hKEShV56WzYUDHxg4+dMHJHD79UFwxP6p7O0Y10NYYfL6XU989m+995VK2dHSjXsvD0gWR8nEXI+pf+bg6awgDy4aNHZxzxly++YUP4Qp5jKQrhaPbcxmDy+e58vK/QhG+9K1f0dnTS00uS2Bt+UDdkafeniIaey488+38+jufJpcL0Sid8Zc2J5H0Fru+Lj59+QWc8c6Z/L9f/YE/PLycTVu7CQIzsto5NDn458yTj+PS976bC886AWKHlkpI2nGXAr2D/ejr49ijD+b7//RJ+jq20N2bxxozsop65TbX1omtSUUj35dsQ0hhToHelf3w+RJeC9TW5qgdid125RNxXV8faHKkRNrenwK9B6gFg0WdAzdyeztsGpFToAcVCNP9etUZkNJLkCoFOlWqFOhUqVKgU6VKgU6VAp0qVQp0qlQjTWkdejdKDqIs7wQZYa9NKHcBph9TCvTe5LxiRDCZAEx5nXmk4awKkcO55LWma0Ap0DurPGjU1oYQe55f18mW3ojAyohq51AUK8KsyY2EdRkoOTSdx5ECvQMkqqgxGCPcuvRVfrFkDX95tZu+khuR0c+IcPCYGs6bOYFLTz6YlrosvkoPnE+BHnKYASOYwPCl3y7n+kfXUJex5EJLYy4YsfvB13UU+NYfXuS2Za/zs4/OZUprLb4Yj+r9hGmVA1ABb4T/eeNyfrlkLRMas9RmkvvcqeJH6L9MIExoyLJ6S56P/PRx1mzsRQJb9YfPp0DvbwKYC7ntiVf52aNrGN+QJXZaFVAkeaHSVBPw4sY+vn77c0hqOUbxbDuS3mctOX6+ZC2NuQDnq282R+SU1voMi17czIpXOjDZYFRH6VE9rFEylmfWdPDc+h5yocVXMQfFyHPnig1ghNHsOkYx0Eky+Hp3kb6So+qf1gLrOvKp5SAVb5Vxnelku1E92w5wytTmGupzAc5XNw6qcHhrbQr0qH3jkiSER01u5NhJDRQiT7XuO1WFuozl7GMmgNNRvRQ+qi2HV4XAcNlJU+kpxVTjQIDQGjb2FJl/zDimT2ka9Ysro3y2neALEWceN5Er2w5jY08JayQ5pbUKnjChFbb0lpgztYkvn3cUPnbpKLBR77lE8LHnixccAyL8aPFLhMaQyxiskRGZaSnQV3L0RTHzDm7mJx+Zw5iGLFqKU6DTvBhEwRdjvnjuUbxz2liue3QNT77SQXeh3PAz0rrtjDDzoAYuOn4SH5g3OamhF9PmpBTo7SoeAmgp5l1HtfKuo8fx2sYeOvMxdgQtVEgZaCPCtPH1kLVQdGjsUphToHcFtuCLMQCTWmqZNHYEQxI5XF+EMZL2QqdA79lTA2js0RG8VGEkSV5TpUAPwoakwFRdQEovQaoU6FSpUsuR6kBLSdpkfTkXEHZvo2L1oD75XkmBTjWCIPaabFSwYpAgxNggSQq83+2JBLkgA1JHnQkh1mSEg+m/K1KgUx1gOVUUJTABNsyCGFwpz5rOTSzasBoVwxOb1vJc5yayNtnV0j91xIhw1sQjqGtoZnHHGjJNWXw+hshDIBBK+YbQFOhUlVX/disbZsEYuns7uX/Ns9y87gWWb3md5zs30VHKJ5HZmLLl2BnMW9c8mwDRGFB35XTc60VkXQFe6IWNpQTujEkAH8Fgp0BXOcgmkwWExWuf52crn2TR+tW81LMVVSW0ATkbMCZbOzBwaXf+od9bexSfUTiyDj2qDt7ZAq8V4YVe5Oku6HSQFQjMiAQ7BXp3XlQpL6wMdYak+93e6bzHhhkQw/2vruTbzzzE3eteoOQctUGG5kwOQfAoqlpO+PbFffffLYAr+20jMLUGDq1B5zXB0i7kyS7ojqHG7PSjKdAjMfIpmNAkZ/9V4sOKfTJCYZBtqlqeHmlr6nlyw2q++sS93LPuRUrqacrkqA8Ep4rT/czk+l9U/41XKsNdF8AZY9G5TfB4B/JIR/L/Z4SRcuBuCvQbgDHZZEjj5s19dPU3Jw0h1apwaGtdMkOvGKN+3+bSOfXYICRS+O6Tf+Sfn7qfjlKR5myOWgTXX3KrhKQMt1Po81BvYf449Ig6ZOFGeL0IOTMiInUKdBkyD9hswGMrt3D9kjUsfXlrxbrtpo+v49yZE7j47VOozQX40p675Zz32EyW1/PdfOyB33HXmmdpyNQyJluT2IkDRVI/2LFCFMMhOfRjU5A7NsLTXUnSOMwDW1OgScaB2VzId+98jv973ypEoCa0A80/Q93Mtvy1Lh5f3cFvlq7jJx+Zw5Rxtfj8rvuZY+8JcrU88toq/uqPN7ChmGdMrh6nvgzzMKgf7KKCAX3fBDg4h9y2YdihHvVL314VE1q+d+dzfPsPK2mqCWiqCQkq2MlWGwaMa8iyclMfl/50Kas39CKh3elJsD3M5917PVtKRZoyWWL1IyMP61946fPw9mb0ggllv82wrTams+1yIfc9s55/vfdFWuszqCZf1wrfRJHzNNeErNzUy5dvegYVUNGdYH60DHPexdQGIfFIG1cmZYp6YpjbOOxQj2qgTdkP/uefXqE2Yw/4Km/kPGPrMjzycgePPr8Jkw1xPkkA+2E+pwxzzoY49SP5YkKvg7lNZah1WKAetUB7BclYXni1k2XruqgJLX4YFgoU8F65/ZkN5WqGw4Y5Hn39Jc6993oK1QDzDlDHMK8Jzh+frC6mEfpAVTYUrLB6a57uQjxsuz+S0SDCqk294BzWWrpLBT75p1vojIrUjBCY93kxyAj0xOjbm+D4Rsj7A0pZ2g8tjIh2yeS0LcUGWa740808ueVVmjO54atkvAHmQhwldnlfwDYCfQ49ZxxMziXVEEmBrjhAeGV8XTaxGzp895NTZUxdiAT1/PrFP3PDqmW05OqIRkACaEUouIjpTROI1VNwEUb2ARsPWEHPbt1WDUmBriTQyWy7mVObmD6+jkI0PCN1jSRAv3/WZLb2beFzj99NLhgZQ8utGHqiIgfVNrP4wr/nWye2U2czFFxEYOzeySp6OLgGfWcLFDwH4gKPXqDLyZjJBnzkhCl0FWLsAZ7WGBihsxBz9IR62o6dwneefpB1PVupCcLE4w/zDR+roy7IcG3bpTRnavnEMadwz/mfpSnM0VHsIxC798dgSWFeM7SUNw6kQFcwApVn2100dzIXzz2IDd1FQisVH3YoQGiFfOypzRi++d7jWF/Yyo+ef4L6XM2w15r704ruUp4F8z9J26Qjcd4TecfssVO5+9yrmNEyiY7SXqAWEogbLDqnMalPmxToyn54ClbhWx+cxftnH8RrnQUKkUPKwNvy/Iuh/BersqknImsNP/7w23jbEZP43tMPsSnfTUbssK8CWrF0FHr4ypzzOWPyMUTqsMYQGotTz/Fjp/D4+77MBYfMYku+k8DsYW5rv/WY3bgtSlcwXoz6Xg4RUO9RDN9qn8lJR4zhl4+t5YX1PeQLcUVmLU9szHLRrEl8/N2HcMjEJtZteZVrVz5JfSaLG2acMyZgU18HVx1/Fl+bdxGxesLtorAVg1NP1gYsOOMTfOiPP+HGl5bSkKlJWjh2ZZWcQkMAcxrhD5uh1lCp+Wppc1LZLyYrLdB+4lTa5xzEsrWdbO4tERgzZO2j5cIKsyY30txSA1GMd4Z7X1vF+nw3Y7K1w1qmC4xhS7GHEyZO45/mXYhTv0v7ZcWgqgRi+PUZH+dHK+7nigdvoCFTgxXZOaEtr8jq9Drkoa0V3emSAr09bYDri7BGOO7QliQrr8S1L8+lU5Qgo/x+7XMJJMP49gNj6IkKzGyZzJ3nXElDmEsat3bjD0SSPnHnPZ+a8R5EDFc+9CsCYwc24e5wbSMP4zIwMQtrCsmmAE2BPiCJIiTjdStVaDAiiAFrQtZ2buShDa9QE4TDVqozIpS8w2D44bsuYUy2LmmO2kvVR0hyAqeeTx5zCu+eOJ2/vudHrOnZQmiCHZ9sSrIP8cg6eDkPUhnbkQK9hw+5kslLchxGyONbXmNDvoeWbO2wLHELggLOOX535hW8a+K0pDlqECXMfizzcYmeqLDrKlF5x4tOySGhVMxDp0vfwyQtf8gPrH95e8czDE8kQ2dfF589/kzOmXoskfdYGQTMZS/dWcrz4ft+wqt9nTtH54ESnofWEJoqV+1IgR62J4ChUMyzZPOrhMYOy+je0Fi2FHr49NvO4uvzLiLyblCR2WtyLnpHqY8L7/4hL3Rt2POTxivUBDApm1Q+0gj9VonOijGGvkIfz3VuJmvtkPhnK2afF4UCsWwu9DBv3KF8+8QP4FX3XE/eTXS2xvC/Hr+FxWufoTlTt+dFIQWswPgy0BWoiaZAD6NcubowFLHKlh/7BRfv1TJYMfTFRWaNncLNZ16xg5/eV8U+WWz5xp/v4IfL72NMXTORj/f1Tqjcky/FahhAVoUgw/3rX2Z9vouMCfYL6sBYtua7+eAR85jRPInOYu9ul6RFhMg7YnVc957LmFzXPHBuyz7DrJ7AWBauXcFXHv0djdl9XK4Xgcijh9VAxlakHp0CPYwquXhgaOJ++eC+Li6efiI3nHY5N87/BIc2tNId5Xfyw/09Gl49/3X6xzl+7BTiQSaBTj2BGB7d8BIfuu8nNOTexHHMQeUqSCnQw6j9PewnNJbNfV1ccuSJ3HD65cTec1hDK/ec/1mm1o+hq1QgMNt6Q6yxdPR28L/mnM9fHzaHeLBJIDrQUvqBe/99oONu0P6/gvlvCnSVKjSWzflOLjnyJH5x2uXlBC1Z5Di8oZWF517FwfVj6CrlCY0hMIbOYi+XzzyNz806s+yB7aASWa9Kd1TgA/f+O6/2ddIQ5kbcXscU6OGM0PsVmTu5ZPrJ/OK0ywYaggRJmoe854jGcSw89yoOqR9DX1RiS7GPd06czo9P+QhWDNbYQf19V643/91D/8WdLz9JU6bmzfedpBH6raloDxP19yUyX3/qZQM/vr19sWYb1HefexWtuXoOqR/DtW2XJhNJGZxvj33im7+3/A/88oVHGFPbROTd/pRkKnZN06Xv4YrM6plU20BuED0cAzBPP4nrT/0bkKSfe1de3JqkzfOIxnHcd8HnEIQjGsclDUcyuPJcYCwLXlrKVQ/eQHNNw/7ZDJFkFK9Pdt0PdbROgR4OnycCLuYdrZMZm6uno5Qn2Eu3nUHY3NvBJUedzC9O+5tdRuadA6HBqzKtcXyS1A0S5mSxxbJsyzo+86dfU5+t3T/HoAqBIGsL5RMBgiGvSaeWYzgth3P7FJ1FhKKL+OiMU5LIrNsg35ebp3+JerAwGxFez3dx9p3fY2Ohh9AM0ebdClqOFOhhsRyC847m+ibmjJlIPt79aID+unEuCPnq7PMwIsS7abzfE9SD+X4t/y/yjk898Ate7+ugfigqGiJJg9Ir+aSVVNOFlbeMVBVrA04cN2WPiytatg6FOGL+Hd9lZddGQmMrurPFaVJv/sj9P+XmVUtpztQT708SuH1k7ophUwS2Mq89BXqYE8OTx01NbMFeHv+5IMMr3Zs5swx1IKYiUMfqCMTw42cf4L9eeJQxNU3EOgQwK8kK4eYIuqKKJIQp0MOaGBqISswbexCH1Y+h6KI9Ngc59TRmanilZ8sOULshHHmQlOcs173wCB9ffB3NuTrcUMDcnxAaQVb1JVOVKjQq4gAOaUr1xggde0djbROnTzqs3CUne4mensZMjld6tnBWGWprzJDM8fDlXSrPd67n848soDbM7V9FY+c7GPIOVvYlkbpiO1bEVO3Jzqo67BOG9tt2ABdNOWqPZwi+MYo2ZmpYvX2kLtec9wdmQVjVvYmz7/guXaUCWTOE48gUCA28XoBNpeRk2krt11T1z0qyYdFXG8xhYBFrq/YZY8SgUZH3HHQYM5vH0xdH+1SNiLyjMVPDmnKkXtW9cWBexuBZS6aSiwhXPvQrXuraRF2YHdoeDVWwIM/0VKyxf7sHgT5NUjLSaoI5EwasXb+VLZs6YRfnk1RLhHbeUVvTwGdmnEjBxftUW+63Kw1l+zH/9u+yqnsTdpCJosKAB7/0/p9y+yvLGFvTsH/L2rv6IxkDr5dgWTdkTSUb/NV4pbEarUYuG7JqzUZWvvQahGHVWg9rDFoscMkRxzOzZQJ9LtrnmnHsPQ3lSD3/9u+wapDVD+eTRv3/eHYx1/1lMWNz9UMLcz/QVpDHOsoTSCsYOkXEWPQu0MHtvxkJj2tjiEsR9zy8HCHEe1+VQCdTUB25XB2fOeYdFErFvSaHO0LtaAiT6sf8HUp6bq+2JTCGX61cwqcf+jUt+9twtEtzTjJQZmMJlncnh3P6ikQ4L2LB6xIjVp4HrToavPfkajPccPvDlHo7MWFQtVHaGIMv5rl42hxOmXQ4naXCoHaRxOp2qH682LWBQCyx9zsldl6VWB2hsbzYtZHLF11HaCtk2conZMmiLcnAxsqFTEUEj66y2XHTNwOXI6aOYT1hbvB5RjYTsnrdJmpzGU45eQ5xMX/AZzwPXZT2ZDJZ5rRM4PqVT+JQBrMH26tSE2TYkO/ijleWM7t1Koc2tA6M7Oo/DTNZBjf89qUnuGzRz+iOisnorqH2AV6hzsKT3cjiLVBTweRdQMSKiP+2LW54oZSdMP1MY8PD8c4jUjVEqCrZTMiix/7COScdzeRDphLlC1hbfVAbEVwcMalpHFY9d6x9nvowM6jSmVOlxmbYUuzl588/zNLNrzC5rplD6seW9xMKD69fxWcf+Q3//OSddJUKlTktoL9MtyVCbl5fXlSpeEjocY6rBaBp1gVflyDzZY1KMVJdLaXGCKUopr4mxx3/+UXmHH8MUU8ngTX7vWdvOBSrJ8jW0n7P9dz48jJaaxooDdLbGknGe3UW+6gNsrxt7JSBa/HU5rX0RAWay62gFYFZksqG/HQNrC1Uzjv3O3Vjjfro2a6nbz/WAtSNP6pP4TLwUtEiYYWsRxgG9PQVuGnhY5ww81AOO+IQRDxxqTxwUWDYT1Xfx0jTbz9OnXwED65fzfNdm6kLMoOyBP3fWRtkMQIv92xmXW8H63o7yNiA2iCL1wrMauq/1lmTnPv9fC/kbCVhBsVJEBpRf11h/fML++E1TbMuWIGxR+JjBam6Z7Y1hlIUE0Uxn/3YuXz6Y+cxYcK45Cq7EjhXLelBkqMHGbpKec5d+HP+tHENzUHuTQ9D374MWLEJp9tH5ts3wGMdiYf2lb9YIoEKrm3rU7c+JMydG7J0adQ464JvmyDzmWq0HQPxrfzBdXT2cOiUcZx32lzOOOEY5h57GK1jm9DYVc3zx6knDDJsKea5cNEvWd6ziZw3+JH4+rePzLdugMc7oC6g8mflqccEot690vV01zRYFAtcbeAa3zLrvJkOu0TQXPWEsl0rsIZCMaI3XwRVJo1voa6uBvW+et6YJKd0hTagRMzGsxuxh9aiPTGMpPYbr0mzfihlmDvLkfkA2DtVJ0HG+jj+ateyW75OW1swYDkA33jceQ+YIPNOdZEHsdUMtYhgTOJJi1GMd77a0oNy8FOMg7Ahg79oAhxRm5wm5UdA2PGaeOS8Q+7ZBE90HTiYB54N4lB3VOey21fB1SaxFu3twoIF4lW+ZZB3odW2brjrkp4rj2wNrAVbxfdnBrTokV+sg1PHoie3JNub+w+zPNCflS+HwFoL6wpJaW5D8QDZjB2js8al33Uuu30V7e2WBde45FNesULhalPacNBz2fHrzhcbTML7qqpJv6WlZYACgRf6kFfyMCEL47IJXK5sYuUAgAxQY5LX9OBW5Jb1yQH1uQMamctPW/Wx50PRhufXs6JdYJFuC1vt4w0r/s3XjD/6dWxwCd5pCvRIjNYGNpeSVsy8g7EZaAz6M8mhB1thoPZZU8bhuV7kjo3InzuT12PlwFZElViCjMXHv+1edtsPoN3Cv3l2cmHt7ZYF0HRc/hax4bnqIodUt5d+S8qQDJcu+ATm4xvQuU0wJkyiaOS3Tcgf7FkxOvBIT342lCTpizy80Is82gGr84nVyZoDG5W3+WYP0ukpndT99AkvwjUDzw/ZxaXyjTMumCaheTbp9lFb7VWPty7YyUE8FFxybsn0OnRaLUytgXpbbrhWiPQN0XY3vwuSaGsl2ZVdUthYQlb2wQu9sCafQJ6RHeE/sMlRJGEu9FHhK13LbvsGbW0BixbF2xWH3qDyNzQcd94/2kzN1VoqRIiEKT0jHOxYt52l3RLC1BwclEMPykFrpnzAuEl8+E49aJpE+/4xXRuKyJoCvFaEdYWkU84OM8gDiWBovXNP15A/eX1LqciiRW77V7SryCu0t5tpf+4ONtZmbhVj56fWowokZXuhmkTlUvmUqVASn+00OaynJdx5G5RqcnZgrNDnktkZShKlQ1M+gFSHu3NAQVSM6VIXn9657LYnEou8YIdGl2CXPzhjhr644JrimOPed5lT/2fEtID31bgkPqoqIf12wkpynjaaOMuNpeTrG0tlz/vGvpayV+43nTmz7eZQhsMn7yYRDEIflf6ha/ltT9DWFrBgQbyr+3o3agtgUdw485z5JlO7UONSXL5nUz9djdF74L+yu8f5zonhyLlbSxLUZHzU99OuZbdf1t+usavv3IONWO1pb7fF+3//Yq51WiRhZj5+oMMnhbpqo/hu/o3Y16yxhJlQXbw46IsuzZ8+O+bee3fbT7tnX7xihUK7LWy4aXGmdVpkUqhTHWiYg2ygPn4gp/lzN/1lYQ8rVuzxGbIPid4Kpa0tKC5ZuCjTOi0yQRlqSaFOVWmYM/0wn7P+6Xt6k0a6RXt8nuxb5WL1aj8A9fhppTLUMaJSlR0/qUY6zSUJsqH3bnGN5s/dBvM1e+2u3vdS3DaoF2fGH14yYfZMvAqqLl0iTzVkLl9xEuZC9aVBwzw4oPuhbm+3xftuXpxtPfxVjH2n2LAO76K0Tp1qPy2GwxgjJjBe3Y+7NP+R3kHCzJv2wOXVxMaZ58yTIPsDMfYdGhWTZDGN1qkGHZU1liAMUd3qXfzVrmW3/XA7PgdVg3lzUXX1as/cuWHxqcVri2PMdTkap4oN54ixgvdxmjCm2ueoLMZImLHeuyfU6Qe7lt/6e+Z+POS1pW+qoLif0G17HDQfd8FFKvJlCcK3q4tJKiFiUrBT7SIie0SM2Iyojzep6g+6Ojv/hdWLCntaNKlchB7QomQdta0tKCxZ+JfiKbOuzW0sOeBoCTKNoIJ6t90KVQr36OXYoyQgBxmD4hBucC7+WPeyW39L52oHVxte+9V+DdgbOsC2axRpPLF9DPnoCsH/rZhgAqqoj8uPGCj3hKRwv9UjMaqoeESNGGsQi/o4ArlRnX67a/ktj2+fkw3FHx16qLZ7cfVvO3uc0dypAn8L/h1iwgzqUXWg3m/zSGmF5C0ThSmfvCzGiDFgLHiHql+pIteq0992L7vluW1BcIYOpopx4IHu/73t7Wb71r4xs997jPP+bEHOV5ghIhP7/7z6OGXhLSAx5d41AfWuF2WNCrd79Kaep3KPQD8P7RaGFuRKA/1GsP32GWv93ItbbbHr3RhzBsYcjHNnICaXnl9UxfZCjOD9o4quM0Fwk1H/xJamzud3sBJtbQGL3uMrAXK//j+0gupsHXt7MAAAAABJRU5ErkJggg=='

def page(title, body, prefix='', active='inicio', desc=None, path='', icon=None):
    if not desc:
        desc = 'Análise didática dos Atos Conjuntos e Técnicos RFB/CGIBS, Portarias Conjuntas e outras normas da Reforma Tributária, com índice de Notas Técnicas, Informes e Diversos.'
    desc = desc[:160].rsplit(' ', 1)[0] if len(desc) > 160 else desc
    url = SITE + path
    t, d = html.escape(title), html.escape(desc)
    if icon in ('in-rfb-2356', 'in-rfb-2353'):
        png32, png180, theme = ((IN2356_PNG32, IN2356_PNG180, '#123D2C') if icon == 'in-rfb-2356'
                                else (IN2353_PNG32, IN2353_PNG180, '#0F2E4D'))
        icon_tags = (f'<link rel="icon" type="image/svg+xml" href="{prefix}assets/{icon}/favicon.svg">\n'
                     f'<link rel="icon" type="image/png" sizes="32x32" href="data:image/png;base64,{png32}">\n'
                     f'<link rel="apple-touch-icon" sizes="180x180" href="data:image/png;base64,{png180}">\n'
                     f'<meta name="theme-color" content="{theme}">')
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

# Endereços antigos que redirecionam para a página atual (30/12/2026: a
# página da MP nº 1.399/2026 virou a da Lei nº 15.588/2026). Não entram em
# cards, contadores, busca nem sitemap; o .md antigo não existe mais.
REDIRECTS = {
    'outras-normas/medida-provisoria-1399-2026.html': 'lei-15588-2026.html',
}

def build_redirects():
    for old, new in REDIRECTS.items():
        out = ROOT / old
        out.parent.mkdir(exist_ok=True)
        out.write_text(f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<title>Página movida — Lei nº 15.588/2026</title>
<link rel="canonical" href="{SITE}outras-normas/{new}">
<meta http-equiv="refresh" content="0; url={new}">
<meta name="robots" content="noindex">
</head><body>
<p>Esta página foi atualizada em 30/12/2026: o conteúdo da Medida Provisória
nº 1.399/2026 foi incorporado à <a href="{new}">Lei nº 15.588/2026</a>.</p>
</body></html>''', encoding='utf-8')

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

def build_pages(items, active, label, crumb_href=None):
    for idx, it in enumerate(items):
        prev = items[idx-1] if idx > 0 else None
        nxt = items[idx+1] if idx + 1 < len(items) else None
        pager = '<div class="pager">'
        pager += f'<a href="{prev["stem"]}.html">← {html.escape(prev["short"][:60])}</a>' if prev else '<span></span>'
        pager += f'<a href="{nxt["stem"]}.html">{html.escape(nxt["short"][:60])} →</a>' if nxt else '<span></span>'
        pager += '</div>'
        seal_icon = {'in-rfb-2356-2026': 'in-rfb-2356', 'in-rfb-2353-2026': 'in-rfb-2353'}.get(it['stem'])
        seal = (f'<img src="../assets/{seal_icon}/favicon.svg" width="20" height="20" alt="" aria-hidden="true" '
                'style="vertical-align:-4px;margin-right:6px;border-radius:5px">') if seal_icon else ''
        crumb_label = f'<a href="{crumb_href}">{label}</a>' if crumb_href else label
        if it['sub'] == 'outras-normas' and it['stem'].startswith('in-rfb-'):
            crumb_label = f'<a href="../in-rfb-em-foco.html">IN RFB em Foco</a> · {label}'
        body = (f'<div class="crumb">{seal}<a href="../index.html">Início</a> · {crumb_label}</div>'
                f'<article class="article">{md2html(it["md"])}</article>' + official_link(it) + pager)
        out = ROOT / it['sub'] / f'{it["stem"]}.html'
        out.parent.mkdir(exist_ok=True)
        out.write_text(page(it['title'], body, prefix='../', active=active,
                            desc=f"{it['title']} — {it['ementa']}",
                            path=f"{it['sub']}/{it['stem']}.html",
                            icon=seal_icon), encoding='utf-8')

def cards(items, featured_first=False):
    out = []
    for i, it in enumerate(items):
        lacuna = 'nao-confirmados' in it['stem']
        cls = 'card featured' if (featured_first and i == 0) else ('card lacuna' if lacuna else 'card')
        num = '24–26' if lacuna else (('30/12' if it['stem'].startswith('perguntas-') else 'Cart.' if it['stem'].startswith('cartilhas-') else '23/12') if it['sub'] == 'comunicados' else 'NT' if it['sub'] == 'notas-tecnicas' else f'{it["num"]:02d}')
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
    build_pages(notas, 'notas', 'Normas e Informes Técnicos', crumb_href='../notas-tecnicas.html')
    build_redirects()
    for extra in ['fontes', 'glossario', 'linha-do-tempo', 'notas-tecnicas', 'in-rfb-em-foco', 'resolucoes-cgibs']:
        p = ROOT / 'docs' / f'{extra}.md'
        if p.exists():
            md = p.read_text(encoding='utf-8')
            t = re.search(r'^#\s+(.*)', md, re.M).group(1)
            body = f'<article class="article">{md2html(md)}</article>'
            (ROOT / f'{extra}.html').write_text(page(t, body, active='fontes' if extra == 'fontes' else 'notas' if extra == 'notas-tecnicas' else 'outras' if extra in ('in-rfb-em-foco', 'resolucoes-cgibs') else 'inicio', desc=f'{t} — Atos, Portarias, outras normas e Notas Técnicas da Reforma Tributária (IBS/CBS).', path=f'{extra}.html'), encoding='utf-8')
    n_conj = len([c for c in conjuntos if 'nao-confirmados' not in c['stem']])
    ins = sorted([o for o in outras if o['stem'].startswith('in-rfb-')],
                 key=lambda o: int(re.search(r'in-rfb-(\d+)', o['stem']).group(1)))
    outras_sem_in = [o for o in outras if not o['stem'].startswith('in-rfb-')]
    in_search = html.escape((
        'in rfb em foco instrucao normativa instrucoes normativas receita federal ' +
        ' '.join(it['title'] + ' ' + it['ementa'] for it in ins)).lower())
    in_card = f'''<a class="card" href="in-rfb-em-foco.html" data-search="{in_search}">
<div class="num">IN</div><h3>IN RFB em Foco — índice das {len(ins)} instruções normativas</h3>
<p>IN RFB nº 2.055/2021 (restituição e compensação, com o PUC da CBS),
nº 2.353/2026 (Dirbi com 211 itens e CBS), nº 2.355/2026 (PUC do saldo de
PIS/Cofins contra a CBS), nº 2.356/2026 (retenções de IR e CSLL) e
nº 2.359/2026 (retenção conjunta de 4,65% até 28/02/2027), em ordem
de número, cada uma com página própria.</p>
<div class="meta">Índice criado em 30/12/2026 · IN RFB nº 2.359/2026 incluída em 31/12/2026</div>
<div class="open">Abrir índice →</div></a>'''
    cgibs_search = html.escape((
        'resolucoes cgibs resolucao cgibs regulamento do ibs comite gestor '
        'resolucao cgibs nº 6/2026 regulamenta o imposto sobre bens e servicos '
        'resolucoes vigentes nº 1 a 26/2026 revogadas nº 11 e 19/2026').lower())
    cgibs_card = f'''<a class="card" href="resolucoes-cgibs.html" data-search="{cgibs_search}">
<div class="num">CGIBS</div><h3>Resoluções CGIBS</h3>
<p>Índice das resoluções vigentes do CGIBS (nº 1 a 26/2026, com as
nº 11 e 19/2026 revogadas): destaque para a nº 6/2026, o Regulamento
do IBS, alterada pelas nº 13 e 23/2026, cada uma com link oficial.</p>
<div class="meta">Índice incluído em 01/01/2027 · conferência na lista oficial do CGIBS</div>
<div class="open">Abrir índice →</div></a>'''
    outras_cards = '\n'.join([
        cards([o for o in outras_sem_in if o['stem'] < 'in-rfb-']),
        in_card,
        cards([o for o in outras_sem_in if 'in-rfb-' < o['stem'] < 'resolucao-cgibs-23-2026']),
        cgibs_card,
        cards([o for o in outras_sem_in if o['stem'] >= 'resolucao-cgibs-23-2026'])])
    notas_search = html.escape((
        'notas tecnicas informes tecnicos diversos normas e informes tecnicos ' +
        ' '.join(it['title'] + ' ' + it['ementa'] for it in notas)).lower())
    body = f'''
<div class="hero"><div>
<p class="eyebrow">Publicado para estudo · Atualizado em 02/01/2027</p>
<h1>Atos Conjuntos e Técnicos RFB/CGIBS — e as demais normas da Reforma Tributária</h1>
<p class="lead">Análise didática e detalhada, para estudo e leitura posterior, dos
<strong>Atos Conjuntos RFB/CGIBS nº 1 a 33</strong> e dos <strong>Atos Técnicos
Conjuntos nº 1 a 18</strong>, das <strong>Portarias Conjuntas</strong> da Reforma
Tributária e da administração tributária e das <strong>Outras normas da Reforma
Tributária</strong> — com o índice <strong>IN RFB em Foco</strong>, que reúne
as instruções normativas da Receita Federal da seção, do índice
<strong>Resoluções CGIBS</strong>, que reúne as resoluções vigentes
do Comitê Gestor do IBS, e do índice
<strong>Normas e Informes Técnicos</strong>,
que reúne as Notas Técnicas, Informes Técnicos e Diversos do Portal da NF-e, e o
<strong>Comunicado Conjunto</strong> do adiamento, o
<strong>Perguntas e Respostas da RFB</strong> sobre a transição e as
<strong>Cartilhas da Reforma Tributária</strong> da Receita Federal e do
CGIBS, como documentos relacionados. Em cada página: o que a norma determina, quem é afetado,
vigência, o que ela <strong>não</strong> muda e o efeito para o Simples Nacional.
Sem inventar: confirmado, interpretação e lacuna vêm separados.</p>
<div class="seals"><span class="seal">✓ Fonte oficial CGIBS/RFB/DOU</span>
<span class="seal">▦ Quatro seções, índices NT/IT, IN RFB e Resoluções CGIBS e documentos relacionados, sem confundir os números</span>
<span class="seal">◷ Cobrança CBS/IBS: 01/03/2027</span></div>
</div>
<aside class="panel"><h3>Regra de leitura</h3>
<p>Esta página reúne <strong>quatro seções</strong> — Atos Conjuntos (nº 1 a 33),
Atos Técnicos Conjuntos (nº 1 a 18), Portarias Conjuntas e Outras normas da
Reforma Tributária. As 18 análises de Notas Técnicas, Informes Técnicos e
Diversos do Portal da NF-e ficam no índice
<a href="notas-tecnicas.html">Normas e Informes Técnicos</a>, sem listagem
duplicada aqui (consolidação de 30/12/2026). Dentro de Outras normas, as
{len(ins)} instruções normativas da Receita Federal ficam reunidas no índice
<a href="in-rfb-em-foco.html">IN RFB em Foco</a>, em ordem de número, também
sem listagem duplicada nesta página (consolidação de 30/12/2026). Os Atos Conjuntos nº 30 a 33, de 30/12/2026, e o Ato Técnico Conjunto nº 18, de 23/12/2026, publicados no DOU de 30/12/2026, foram incluídos em 31/12/2026; na consulta dessa data, as listas do CGIBS ainda terminavam nos nº 29 e 17, respectivamente. Em 01/01/2027 entraram a Resolução CHAT nº 1/2026,
em Outras normas, o Perguntas e Respostas da RFB sobre a transição
do PIS/Pasep e da Cofins para a CBS, como documento relacionado, e o
índice <a href="resolucoes-cgibs.html">Resoluções CGIBS</a>, com as
24 resoluções vigentes do Comitê Gestor (nº 1 a 26/2026, revogadas
as nº 11 e 19/2026), fora do contador da seção.
E há ainda o Comunicado
Conjunto e as Cartilhas da Reforma Tributária, também documentos
relacionados fora dos contadores, incluídas em 01/01/2027. São <strong>séries e espécies diferentes</strong>: a numeração das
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
</div></aside></div>

<section id="comunicados">
<p class="sec-eyebrow">Documentos relacionados · Comunicado incluído em 24/12/2026 · Perguntas e Respostas e Cartilhas incluídos em 01/01/2027 · Cartilhas corrigidas em 02/01/2027, lacunas encerradas</p>
<h2 class="sec">Documentos relacionados de orientação</h2>
<p class="sec-sub">Não são Ato Conjunto nem Ato Técnico Conjunto e não entram na
contagem das demais seções. O <strong>Comunicado Conjunto</strong> de orientação
da RFB e do CGIBS, de 23/12/2026, fixa a cobrança de CBS, IBS e Imposto
Seletivo a partir de <strong>01/03/2027</strong>, o destaque apenas em teste
até 28/02/2027 e a exceção expressa do Simples puro nesse período. O
<strong>Perguntas e Respostas da RFB</strong>, edição de 30/12/2026 incluída
em 01/01/2027, orienta sobre a transição do PIS/Pasep e da Cofins para a CBS
em nove questões — orientação, não norma, com divergência registrada na
questão do Simples Nacional. As <strong>Cartilhas da Reforma
Tributária</strong>, incluídas em 01/01/2027, reúnem a cartilha da CBS da
Receita Federal, de dezembro de 2026, e as cartilhas orientativas do IBS
do CGIBS, volumes 1 e 2 — orientação, não norma, com ressalva de
calendário na cartilha da CBS, anterior ao marco de 01/03/2027.
Correção de 02/01/2027: links diretos oficiais dos três arquivos
incluídos na página, com as lacunas encerradas.</p>
<div class="search"><label for="busca" class="visually-hidden">Buscar nas normas e no comunicado</label><input id="busca" type="search" aria-describedby="busca-resultado" placeholder="Buscar por número, tema ou palavra da ementa… (ex.: adiamento, CHAT, cartilha, estoque, split, DeRE, Simples, Dirbi, retenções)"></div><p id="busca-resultado" class="search-count" role="status" aria-live="polite"></p>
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
<p class="sec-eyebrow">Portarias conjuntas da Reforma Tributária e da administração tributária · incluídas em 25/12/2026 · Portarias Conjuntas MF/CGIBS nº 19 e 20/2026 em 31/12/2026</p>
<h2 class="sec">Portarias Conjuntas</h2>
<p class="sec-sub">Duas composições, sem confundir: as <strong>MF/CGIBS</strong>
(Ministro da Fazenda + CGIBS), da lista oficial do CGIBS — disposições comuns
dos regulamentos, metodologia das alíquotas de combustíveis, percentuais de
2027 do crédito presumido e, incluídas em 31/12/2026, a revisão da lista
de 116 insumos para fabricação de defensivos agropecuários com redução
de 60% de IBS e CBS da Portaria Conjunta MF/CGIBS nº 19/2026 e a lista
de 875 medicamentos com alíquota zero de IBS e CBS da Portaria Conjunta
MF/CGIBS nº 20/2026 — e as de <strong>outras composições</strong> ligadas
à Reforma Tributária e à administração tributária, incluídas em 25/12/2026:
STN/SOF nº 2 (código orçamentário do imposto pós-EC 132/2023), RFB/PGFN/MF
nº 6 (devedor contumaz) e STN/RFB/MF nº 18 (pré-autorização de pagamentos no
Siafi). A numeração é compartilhada entre composições: a Portaria Conjunta
nº 17 não é o Ato Conjunto nº 17 nem o Ato Técnico Conjunto nº 17.</p>
<div class="grid" id="grid-portarias">{cards(portarias)}</div>
</section>

<section id="outras-normas">
<p class="sec-eyebrow">Varredura por data no Normas da Receita · novembro–dezembro/2026 · incluídas em 25/12/2026, IN RFB nº 2.356/2026 em 26/12/2026, análise da IN RFB nº 2.353/2026 aprofundada, Parecer Cosit nº 23/2026, IN RFB nº 2.055/2021, IN RFB nº 2.355/2026 e Súmula Carf nº 250 em 28/12/2026, Lei nº 15.588/2026 e Resolução do Senado Federal nº 61/2026 em 30/12/2026 · índice IN RFB em Foco em 30/12/2026 · IN RFB nº 2.359/2026 em 31/12/2026 · Resolução CHAT nº 1/2026 e índice Resoluções CGIBS em 01/01/2027</p>
<h2 class="sec">Outras normas da Reforma Tributária</h2>
<p class="sec-sub">Normas de outras espécies — lei, decreto, resolução do Senado
Federal, resolução do CGIBS, instrução normativa, atos declaratórios e
portarias da Receita e do Ministério da Fazenda — localizadas na consulta por
data do sistema <strong>Normas da Receita Federal</strong> (novembro e dezembro
de 2026) e incluídas em 25/12/2026 por fazerem referência à Reforma Tributária —
mais a IN RFB nº 2.356/2026 (retenções de IR e CSLL), incluída em 26/12/2026,
a análise aprofundada da IN RFB nº 2.353/2026 (Dirbi),
de 28/12/2026, com card na aba Normas do HubFiscal, e
o Parecer Cosit nº 23/2026 (CBS não compensa com outros tributos federais),
a IN RFB nº 2.055/2021 (restituição, compensação, ressarcimento e reembolso)
e a IN RFB nº 2.355/2026 (PUC do saldo de PIS/Cofins contra a CBS), incluídos
em 28/12/2026 — mais a Súmula Carf nº 250 (dever do
adquirente de verificar os elementos substanciais do documento fiscal,
art. 62 da Lei nº 4.502/1964), incluída em 28/12/2026 e
fora do critério da reforma: não trata de IBS/CBS. Em 30/12/2026, a página da
MP nº 1.399/2026 foi atualizada para a <strong>Lei nº 15.588/2026</strong>
(CIDE-Digital, alíquotas do Imposto Seletivo de 2027 e CSLL de bancos), sem
duplicar, e entrou a <strong>Resolução do Senado Federal nº 61/2026</strong>
(referência da CBS de 10,5%, aplicável de 10,4%, e redutor de 39,7% das compras
públicas em 2027), levando a seção a 17 normas. Também em 30/12/2026, a
listagem individual das instruções normativas da Receita Federal foi
substituída nesta página pelo card único do índice
<a href="in-rfb-em-foco.html"><strong>IN RFB em Foco</strong></a>, com as INs
em ordem de número; em 31/12/2026 entrou a <strong>IN RFB
nº 2.359/2026</strong> (retenção conjunta de 4,65% mantida até
28/02/2027, com a vigência da IN RFB nº 2.356/2026 empurrada para
01/03/2027), depois da nº 2.356/2026 no índice. Nenhuma análise foi
apagada e cada IN continua na página própria, acessível pelo índice e
pela busca desta página, que remete ao índice, levando a seção a
18 normas. Em 01/01/2027 entrou a <strong>Resolução CHAT
nº 1/2026</strong>, que instala o Comitê de Harmonização das
Administrações Tributárias, define a composição inicial e a primeira
presidência e aprova o Regimento Interno — norma de governança comum
do IBS e da CBS, incluída por ampliação do critério registrada nessa
data. A seção passa a
<strong>19 normas</strong> no contador: são 14 cards individuais mais
dois cards-índice — o IN RFB em Foco, que reúne as 5 INs, e, incluído
em 01/01/2027, o <a href="resolucoes-cgibs.html"><strong>Resoluções
CGIBS</strong></a>, que reúne as 24 resoluções vigentes do Comitê
Gestor do IBS (nº 1 a 26/2026, com as nº 11 e 19/2026 revogadas em
seção própria), com destaque para a nº 6/2026, o Regulamento do IBS,
alterada pelas nº 13 e 23/2026 — nenhum dos dois índices entra na
contagem, e a análise da nº 23/2026 continua com card próprio. Não são Atos Conjuntos, Atos Técnicos Conjuntos nem Portarias Conjuntas e
não entram nos contadores das demais seções. Normas sem referência à reforma
ficaram fora; atos internos de governança só do CGIBS e normas de transição
apenas consequencial ficaram registrados como fila nas
<a href="fontes.html">fontes</a>.</p>
<div class="grid" id="grid-outras">{outras_cards}</div>
</section>

<section id="notas-tecnicas">
<p class="sec-eyebrow">Índice único · consolidação em 30/12/2026</p>
<h2 class="sec">Normas e Informes Técnicos</h2>
<p class="sec-sub">As <strong>{len(notas)} análises</strong> de Notas Técnicas (NT),
Informes Técnicos (IT) e Diversos do Portal da NF-e e dos portais dos demais
DF-e — especificações de leiaute, campos, validações, eventos e tabelas de
IBS, CBS e Imposto Seletivo — ficam reunidas no índice
<a href="notas-tecnicas.html">Normas e Informes Técnicos</a>, criado em
29/12/2026. Em 30/12/2026, a listagem duplicada dos cards foi removida desta
página inicial: cada análise continua na página própria, acessível pelo
índice, sem duplicação. Nota Técnica não é Ato Conjunto nem Ato Técnico
Conjunto: é o documento técnico que os atos técnicos aprovam, e a numeração
se repete por documento fiscal.</p>
<div class="grid" id="grid-notas"><a class="card" href="notas-tecnicas.html" data-search="{notas_search}">
<div class="num">NT/IT</div><h3>Normas e Informes Técnicos — índice das {len(notas)} análises</h3>
<p>14 Notas Técnicas, 3 Informes Técnicos e 1 análise de Diversos do Portal
da NF-e, agrupados por espécie, cada um com página própria.</p>
<div class="meta">Índice criado em 29/12/2026 · listagem da inicial removida em 30/12/2026</div>
<div class="open">Abrir índice →</div></a></div>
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
    urls = ['index.html', 'notas-tecnicas.html', 'in-rfb-em-foco.html', 'resolucoes-cgibs.html', 'fontes.html', 'glossario.html', 'linha-do-tempo.html']
    for items in (conjuntos, tecnicos, comunicados, portarias, outras, notas):
        urls += [f"{it['sub']}/{it['stem']}.html" for it in items]
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
               ''.join(f'<url><loc>{SITE}{u}</loc></url>\n' for u in urls) + '</urlset>\n')
    (ROOT / 'sitemap.xml').write_text(sitemap, encoding='utf-8')
    print(f'OK: {len(conjuntos)} atos conjuntos, {len(tecnicos)} atos técnicos, {len(portarias)} portarias conjuntas, {len(outras)} outras normas, {len(notas)} notas técnicas, {len(comunicados)} comunicado(s) -> index.html')

if __name__ == '__main__':
    main()

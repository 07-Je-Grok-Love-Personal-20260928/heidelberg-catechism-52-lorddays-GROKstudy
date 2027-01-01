# v15: render every <div class="mermaid"> to clean theme-adaptive static SVG (no black boxes, no filled arrow blobs)
import glob, re, os, html as _h
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
from common import SITE, HEXVAR

MJS = '/workspace/tools/node_modules/mermaid/dist/mermaid.min.js'

def recolor(svg):
    def h8(m):
        h = m.group(1).lower()
        a = max(14, min(32, int(m.group(2), 16) * 100 // 255))
        return f'color-mix(in srgb,{HEXVAR[h]} {a}%,var(--card))' if h in HEXVAR else m.group(0)
    svg = re.sub(r'(#[0-9a-fA-F]{6})([0-9a-fA-F]{2})\b', h8, svg)
    svg = re.sub(r'#[0-9a-fA-F]{6}\b', lambda m: HEXVAR.get(m.group(0).lower(), m.group(0)), svg)
    svg = re.sub(r'fill:#333333|fill:#333\b|fill:#000000|fill:#000\b', 'fill:var(--fg)', svg, flags=re.I)
    svg = re.sub(r'color:#333333|color:#333\b|color:#000000|color:#000\b', 'color:var(--fg)', svg, flags=re.I)
    svg = re.sub(r'stroke:#333333|stroke:#333\b|stroke:#000000|stroke:#000\b', 'stroke:var(--muted)', svg, flags=re.I)
    return svg

def main():
    files = [f for f in glob.glob(SITE + '/**/*.html', recursive=True) if 'class="mermaid"' in open(f).read()]
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1400, 'height': 900})
        pg.set_content('<html><body><div id="o"></div></body></html>')
        pg.add_script_tag(path=MJS)
        pg.evaluate("""()=>{mermaid.initialize({
            startOnLoad:false, theme:"default", securityLevel:"loose",
            flowchart:{useMaxWidth:true, htmlLabels:true, curve:"basis"},
            themeVariables:{fontFamily:"PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif", fontSize:"15px"}
        })}""")
        n = 0
        for f in files:
            s = BeautifulSoup(open(f, encoding='utf-8'), 'html.parser')
            for i, d in enumerate(s.select('div.mermaid')):
                raw_m = re.sub(r'<br\s*/?>', '___BR___', d.decode_contents(), flags=re.I)
                raw_m = re.sub(r'<[^>]+>', '', raw_m)
                src = _h.unescape(raw_m).replace('___BR___', '<br/>')
                svg = pg.evaluate('async([id,src])=>{const r=await mermaid.render(id,src);return r.svg}',
                                  [f'mm{os.path.basename(f)[:-5]}{i}', src])
                svg = recolor(svg)
                new = BeautifulSoup(f'<div class="mermaid-static" role="img" aria-label="流程图">{svg}</div>', 'html.parser')
                d.replace_with(new)
                n += 1
            open(f, 'w', encoding='utf-8').write(str(s))
        b.close()
    print('mermaid prerendered', n, 'in', [os.path.relpath(f, SITE) for f in files])

main()

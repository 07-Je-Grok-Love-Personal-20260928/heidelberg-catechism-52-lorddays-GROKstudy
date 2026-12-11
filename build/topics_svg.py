# v13 · SVG helpers for the 专题 pages: timelines, count charts, two-column contrasts, trees, mind maps, memory skeletons.
from common import esc

PAL=['--intro','--deliv','--grat','--gold','--teal','--misery','--hard','--key']

def _tw(t,fs): return sum((fs if ord(ch)>255 else fs*.56) for ch in t)

def timeline(items, label='时间线', W=680):
    """Vertical timeline. items: (when, title, text, color)."""
    rh=62; H=len(items)*rh+16; X=150
    o=[f'<svg class="tp-tl" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(label)}" style="width:100%;height:auto;max-width:100%">']
    o.append(f'<line x1="{X}" x2="{X}" y1="14" y2="{H-14}" style="stroke:var(--bd);stroke-width:4;stroke-linecap:round"/>')
    for i,(when,title,text,c) in enumerate(items):
        y=16+i*rh+rh/2-6
        o.append(f'<g class="tp-ev" style="--i:{i}">')
        o.append(f'<text x="{X-22}" y="{y+5:.0f}" text-anchor="end" style="fill:var({c});font-size:14px;font-weight:800">{esc(when)}</text>')
        o.append(f'<circle cx="{X}" cy="{y:.0f}" r="9" style="fill:var({c});stroke:var(--card);stroke-width:3"/>')
        o.append(f'<text x="{X+22}" y="{y-3:.0f}" style="fill:var(--fg);font-size:15px;font-weight:800">{esc(title)}</text>')
        o.append(f'<text x="{X+22}" y="{y+17:.0f}" style="fill:var(--muted);font-size:12.5px">{esc(text)}</text></g>')
    o.append('</svg>'); return ''.join(o)

def bars(rows, label='统计图', unit='', W=680, lw=190):
    """Horizontal bars. rows: (name, value, display, color)."""
    rh=32; H=len(rows)*rh+12; mx=max(r[1] for r in rows) or 1
    o=[f'<svg class="bars tp-bars" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(label)}" style="width:100%;height:auto">']
    for i,(n,v,disp,c) in enumerate(rows):
        y=i*rh+6; w=(W-lw-120)*v/mx
        o.append(f'<text x="{lw-10}" y="{y+18}" text-anchor="end" style="fill:var(--fg);font-size:13px">{esc(n)}</text>')
        o.append(f'<rect class="bar-grow" x="{lw}" y="{y+4}" width="{max(w,3):.0f}" height="19" rx="9" style="fill:var({c});--i:{i}"/>')
        o.append(f'<text x="{lw+w+8:.0f}" y="{y+18}" style="fill:var(--fg);font-size:12.5px;font-weight:800">{esc(disp)}{esc(unit)}</text>')
    o.append('</svg>'); return ''.join(o)

def contrast(left, right, rows, label='对照'):
    """Two-column contrast as an HTML table (responsive, wraps)."""
    h=(f'<div class="tbl tp-cmp"><table><thead><tr><th></th><th class="ca">{esc(left)}</th><th class="cb">{esc(right)}</th></tr></thead><tbody>')
    for k,a,b in rows:
        h+=f'<tr><th scope="row">{k}</th><td>{a}</td><td>{b}</td></tr>'
    return h+'</tbody></table></div>'

def mindmap(center, branches, label='思维导图', W=720):
    """Radial mind map. branches: list of (name, color, [subs])."""
    n=len(branches); rh=max(78, 0); 
    # two columns of branches, left and right of centre
    L=branches[:(n+1)//2]; R=branches[(n+1)//2:]
    rows=max(len(L),len(R))
    def bh(b): return 30+len(b[2])*19
    def colh(col): return sum(bh(b) for b in col)+12*max(len(col)-1,0)
    H=max(colh(L),colh(R),160)+24
    cx,cy=W/2,H/2
    o=[f'<svg class="tp-mm" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(label)}" style="width:100%;height:auto">']
    bw=250
    def draw(col, side):
        y=(H-colh(col))/2
        for b in col:
            name,c,subs=b; h=bh(b)
            x=14 if side<0 else W-14-bw
            bx=x+bw if side<0 else x
            o.append(f'<path d="M{cx:.0f},{cy:.0f} C{(cx+bx)/2:.0f},{cy:.0f} {(cx+bx)/2:.0f},{y+h/2:.0f} {bx:.0f},{y+h/2:.0f}" fill="none" style="stroke:var({c});stroke-width:2.5;opacity:.8"/>')
            o.append(f'<rect x="{x}" y="{y:.0f}" width="{bw}" height="{h}" rx="14" style="fill:var(--card);stroke:var({c});stroke-width:2"/>')
            o.append(f'<text x="{x+14}" y="{y+21:.0f}" style="fill:var({c});font-size:15px;font-weight:800">{esc(name)}</text>')
            for j,s in enumerate(subs):
                o.append(f'<text x="{x+16}" y="{y+42+j*19:.0f}" style="fill:var(--fg);font-size:12.5px">· {esc(s)}</text>')
            y+=h+12
    draw(L,-1); draw(R,1)
    cw=max(120,_tw(center,17)+30)
    o.append(f'<rect x="{cx-cw/2:.0f}" y="{cy-26:.0f}" width="{cw:.0f}" height="52" rx="26" style="fill:var(--deliv);stroke:var(--card);stroke-width:3"/>')
    o.append(f'<text x="{cx:.0f}" y="{cy+6:.0f}" text-anchor="middle" style="fill:var(--ink);font-size:17px;font-weight:900">{esc(center)}</text>')
    o.append('</svg>'); return ''.join(o)

def flow(steps, label='流程图', W=720):
    """Horizontal (wrapping to rows) flow of steps: list of (title, sub, color)."""
    per=min(len(steps),4) if len(steps)>4 else len(steps)
    rows=(len(steps)+per-1)//per
    gap=26; bw=(W-20-(per-1)*gap)/per; bh=64; rh=bh+34
    H=rows*rh-34+16
    o=[f'<svg class="tp-flow" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(label)}" style="width:100%;height:auto">']
    o.append('<defs><marker id="tp-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" style="fill:var(--muted)"/></marker></defs>')
    pos=[]
    for i,s in enumerate(steps):
        r=i//per; k=i%per
        if r%2==1: k=per-1-k
        x=10+k*(bw+gap); y=8+r*rh
        pos.append((x,y))
    for i,(s,_) in enumerate(zip(steps,pos)):
        if i+1<len(steps):
            x,y=pos[i]; x2,y2=pos[i+1]
            if y==y2:
                if x2>x: o.append(f'<line x1="{x+bw:.0f}" y1="{y+bh/2:.0f}" x2="{x2-3:.0f}" y2="{y2+bh/2:.0f}" style="stroke:var(--muted);stroke-width:2" marker-end="url(#tp-arr)"/>')
                else: o.append(f'<line x1="{x:.0f}" y1="{y+bh/2:.0f}" x2="{x2+bw+3:.0f}" y2="{y2+bh/2:.0f}" style="stroke:var(--muted);stroke-width:2" marker-end="url(#tp-arr)"/>')
            else:
                o.append(f'<line x1="{x+bw/2:.0f}" y1="{y+bh:.0f}" x2="{x2+bw/2:.0f}" y2="{y2-3:.0f}" style="stroke:var(--muted);stroke-width:2" marker-end="url(#tp-arr)"/>')
    for i,((t,sub,c),(x,y)) in enumerate(zip(steps,pos)):
        o.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{bw:.0f}" height="{bh}" rx="14" style="fill:var(--card);stroke:var({c});stroke-width:2"/>')
        o.append(f'<text x="{x+bw/2:.0f}" y="{y+27:.0f}" text-anchor="middle" style="fill:var({c});font-size:15px;font-weight:800">{esc(t)}</text>')
        o.append(f'<text x="{x+bw/2:.0f}" y="{y+48:.0f}" text-anchor="middle" style="fill:var(--muted);font-size:12px">{esc(sub)}</text>')
    o.append('</svg>'); return ''.join(o)

def tree(rows, label='家谱', W=700):
    """Genealogy spine. rows: (name, note, ref, color, side) side in '', 'L', 'R' for branch notes."""
    rh=50; H=len(rows)*rh+14; X=W/2
    o=[f'<svg class="tp-tree" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(label)}" style="width:100%;height:auto">']
    o.append(f'<line x1="{X:.0f}" x2="{X:.0f}" y1="12" y2="{H-12}" style="stroke:var(--bd);stroke-width:5;stroke-linecap:round"/>')
    for i,(name,note,ref,c,side) in enumerate(rows):
        y=14+i*rh+rh/2-4
        o.append(f'<circle cx="{X:.0f}" cy="{y:.0f}" r="8" style="fill:var({c});stroke:var(--card);stroke-width:3"/>')
        tx=X-26 if side!='L' else X+26
        # default: name left, note right; 'L' means branch on the left
        if side=='L':
            o.append(f'<text x="{X-26:.0f}" y="{y+5:.0f}" text-anchor="end" style="fill:var({c});font-size:15.5px;font-weight:800">{esc(name)}</text>')
            o.append(f'<text x="{X+26:.0f}" y="{y+5:.0f}" style="fill:var(--muted);font-size:12.5px">{esc(note)}　{esc(ref)}</text>')
        else:
            o.append(f'<text x="{X+26:.0f}" y="{y+5:.0f}" style="fill:var({c});font-size:15.5px;font-weight:800">{esc(name)}</text>')
            o.append(f'<text x="{X-26:.0f}" y="{y+5:.0f}" text-anchor="end" style="fill:var(--muted);font-size:12.5px">{esc(note)}　{esc(ref)}</text>')
    o.append('</svg>'); return ''.join(o)

def skeleton(items, label='记忆骨架', W=700):
    """Memory skeleton: numbered bones on a spine."""
    n=len(items); gap=W/(n+1) if n else W; H=150
    o=[f'<svg class="tp-sk" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(label)}" style="width:100%;height:auto">']
    o.append(f'<line x1="20" x2="{W-20}" y1="46" y2="46" style="stroke:var(--bd);stroke-width:6;stroke-linecap:round"/>')
    for i,(k,t,c) in enumerate(items):
        x=gap*(i+1)
        o.append(f'<circle cx="{x:.0f}" cy="46" r="18" style="fill:var({c})"/>')
        o.append(f'<text x="{x:.0f}" y="52" text-anchor="middle" style="fill:var(--ink);font-size:15px;font-weight:900">{esc(k)}</text>')
        # label split
        parts=t.split('|')
        for j,p in enumerate(parts):
            o.append(f'<text x="{x:.0f}" y="{90+j*20}" text-anchor="middle" style="fill:var(--fg);font-size:13px;font-weight:700">{esc(p)}</text>')
    o.append('</svg>'); return ''.join(o)

def timeline_html(items, label='时间线'):
    """HTML timeline so scripture refs become clickable RCUV popovers. items: (when, title, text, color)."""
    li=''.join(f'<li style="--c:var({c})"><span class="yr">{esc(when)}</span><div><b>{esc(title)}</b><br><span class="small muted">{esc(text)}</span></div></li>' for when,title,text,c in items)
    return f'<ol class="tl tp-tlh" aria-label="{esc(label)}">{li}</ol>'

def tree_html(rows, label='家谱'):
    li=''.join(f'<li style="--c:var({c})"><span class="tn" style="color:var({c})">{esc(name)}</span><span class="td small muted">{esc(note)}</span><span class="tr small">{esc(ref)}</span></li>' for name,note,ref,c,side in rows)
    return f'<ol class="tp-treeh" aria-label="{esc(label)}">{li}</ol>'

def bars_html(rows, label='计数图', unit='', lw=190, W=680):
    mx=max(r[1] for r in rows) or 1
    li=''.join(f'<li><span class="bn">{esc(n)}</span><span class="bb"><i style="width:{max(6,100*v/mx):.0f}%;background:var({c})"></i></span><b class="bv">{esc(disp)}{esc(unit)}</b></li>' for n,v,disp,c in rows)
    return f'<ul class="tp-barsh" aria-label="{esc(label)}">{li}</ul>'

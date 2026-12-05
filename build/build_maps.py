# v8 · 历史地图集 (maps.html) + 圣经地理 (geo-bible.html) + reusable map blocks for history.html and Lord's Day pages
from common import *
import re
import maps_data as MD, mapsvg, shutil
BOOKS={'创':'创','出':'出','徒':'徒','林前':'林前'}
def ldlink(n,pre): return f'<a class="chip ldc" href="{pre}ld/{n:02d}.html">{esc(ld_label(n))}</a>'
def mapdef(m):
    pk={p[0]:p for p in m['places']}
    d=dict(id=m['id'],bbox=m['bbox'],world=bool(m.get('world')),
      places=[dict(k=p[0],n=p[1],en=p[2],c=[p[3],p[4]],y=p[5],d=p[6],cv=p[7],i=i+1,**({'era':p[9]} if len(p)>9 else {})) for i,p in enumerate(m['places'])],
      routes=[dict(k=r[0],t=r[1],cv=r[2],s=r[3],pts=[pk[k][0] for k in r[4]]) for r in m['routes']],
      regions=[dict(n=r[0],c=[r[1],r[2]],km=r[3],cv=r[4]) for r in m.get('regions',[])],
      world_pts=[dict(n=w[0],c=[w[1],w[2]],y=w[3],d=w[4]) for w in m.get('worldpts',[])])
    return f'<script type="application/json" id="md-{m["id"]}">{json.dumps(d,ensure_ascii=False,separators=(",",":"))}</script>'
def live_box(m,P=None):
    P=P or mapsvg.Proj(m['bbox'])
    lay='<div class="lmbar" role="group" aria-label="底图"><button type="button" class="lb on" data-ml="auto" title="自动：按列表探测可用底图，失败时依次回退">🗺️ 自动</button><div class="lmsrc"><button type="button" class="lb" data-ms aria-haspopup="listbox" aria-expanded="false" title="选择底图来源（自动记住）">📚 底图</button><div class="lmspop" role="listbox"></div></div><button type="button" class="lb" data-ml="sat" title="卫星影像（Esri World Imagery）">🛰️ 卫星</button><button type="button" class="lb" data-ml="local" title="站内自托管矢量底图：离线、全球可用">🎨 主题</button><button type="button" class="lb" data-mfit title="复位视野">🎯</button>'+('<button type="button" class="lb" data-mworld title="全球视野">🌍</button>' if m.get('world') else '')+'</div>'
    return (f'<div class="lmap" data-map="{m["id"]}" style="aspect-ratio:{P.W}/{P.H}"><div class="lm-fb" aria-hidden="true"><svg viewBox="0 0 {P.W} {P.H}" class="cmap fbk"><use href="#cmg-{m["id"]}"/></svg></div>'
            f'<div class="lm-in"></div><div class="lm-st" role="status">🗺️ 靠近此处约 0.3 秒后加载实时地图…</div></div>{lay}')
def quote_html(m):
    return ''.join(f'<p class="vq">“<span class="mk-k">{esc(q)}</span>”（{b}{c}:{a}{"-"+str(z) if z!=a else ""}）</p>' for q,b,c,a,z in m.get('quotes',[]))
def map_section(m,pre='',num=None):
    P=mapsvg.Proj(m['bbox']); uid=m['id']
    short=m.get('short') or m['title']
    rtl='<div class="rtl" role="group" aria-label="路线开关">'+''.join(f'<button type="button" class="rtb on" data-rt="{uid}:{r[0]}" style="--c:var({r[2]})" aria-pressed="true" title="{esc(r[5] or r[1])}"><i class="sw {r[3]}"></i>{esc(r[1])}</button>' for r in m['routes'])+(f'<button type="button" class="rtb play" data-play="{uid}">▶ 播放路线</button>' if len(m['routes'])<6 or uid=='dort' else '')+'</div>'
    stops=hh(3,uid+'-stops','📍',esc(short)+'：站点')+'<ol class="stops">'+''.join(f'<li><button type="button" data-pk="{uid}:{p[0]}" style="--c:var({p[7]})"><b>{i+1}</b>{esc(p[1])}<small>{esc(p[5])}</small></button></li>' for i,p in enumerate(m['places']))+'</ol>'
    cap={'scene':'情景图','explainer':'讲解图','schematic':'示意图','concept':'概念示意图'}.get(m.get('art','schematic'),'概念示意图')
    pair=(f'<div class="mpair"><figure class="mcard lv">{hh(3,uid+"-live","🛰️",esc(short)+"：实时交互地图")}<p class="small muted" style="margin:0 0 6px">拖动 / 双指缩放 · 点击地点</p>{live_box(m,P)}</figure>'
          f'<figure class="mcard cm reveal">{hh(3,uid+"-art","🎨",esc(short)+"："+cap)}<p class="small muted" style="margin:0 0 6px">动画 · 编号地点</p>{mapsvg.illustrate(m)}</figure></div>')
    story='<ol class="tlm">'+''.join(f'<li><span class="y">{esc(y)}</span><span>{md(t)}</span></li>' for y,t in m['story'])+'</ol>'
    tbl='<div class="tbl"><table><thead><tr><th>#</th><th>地点</th><th>年代</th><th>意义</th></tr></thead><tbody>'+''.join(f'<tr><td><b style="color:var({p[7]})">{i+1}</b></td><td><b>{esc(p[1])}</b><br><span class="small muted">{esc(p[2])}</span></td><td class="nw">{esc(p[5])}</td><td>{esc(p[6])}</td></tr>' for i,p in enumerate(m['places']))+'</tbody></table></div>'
    lds='<div class="ldlinks">'+''.join(f'<div class="ldl">{ldlink(n,pre)}<span class="small">{esc(w)}</span></div>' for n,w in m['lds'])+'</div>'
    extra=''
    if m.get('worldpts'): extra+=f'<div class="card reveal">{hh(2,uid+"-world","🌍",esc(short)+"：走向全球（移民与宣教）")}<div class="chart">{mapsvg.world_inset(m)}</div><p class="small muted">示意：从海德堡出发的线条只表示传播方向，不表示实际航线。</p></div>'
    if m.get('deleg'): extra+=f'<div class="card reveal">{hh(2,uid+"-bars","📊",esc(short)+"：外国代表团人数（共 27 人）")}{deleg_bars(m)}</div>'
    if uid=='ref': extra+=f'<div class="card reveal">{hh(2,"ref-dots","📈","改教城市时间轴：一个世纪的接力")}{ref_dots(m)}</div>'
    if uid=='trans': extra+=f'<div class="card reveal">{hh(2,"trans-bars","📊","主要译本与年份（示意）")}{trans_bars()}</div>'
    if uid=='today': extra+=f'<div class="card reveal">{hh(2,"today-note","⚖️","两个改革宗家庭")}<p>{md("**欧陆改革宗**以三项联合信条为准则；**长老会改革宗**以威斯敏斯特准则为准则。二者同源（改革宗神学），文件与教会政治不同。本图标出的是仍认信或使用要理问答的若干地点，**不是世界改革宗的完整地图**。")}</p></div>'

    inner=(hh(2,uid+'-see','🖼️',esc(short)+'：示意图与实时地图')+pair+callout('core','本质',md(m['core']))+rtl+stops+extra+
      f'<div class="grid g2"><div class="card pan why reveal">{hh(2,uid+"-why","🏛️",esc(short)+"：为何写进要理问答")}<p>{md(m["why"])}</p>{quote_html(m)}</div>'
      f'<div class="card pan cov reveal">{hh(2,uid+"-story","⏳",esc(short)+"：时间线")}{story}</div></div>'
      f'<div class="grid g2"><div class="card pan app reveal">{hh(2,uid+"-cul","🏞️",esc(short)+"：文化侧写")}<ul class="clean">{"".join(f"<li>{md(x)}</li>" for x in m["culture"])}</ul></div>'
      f'<div class="card pan xref reveal">{hh(2,uid+"-ld","📅",esc(short)+"：相关主日")}{lds}</div></div>'
      f'<details class="card reveal ptbl"><summary>{hh(3,uid+"-tbl","📋",esc(short)+"：地点一览（"+str(len(m["places"]))+" 处）")}</summary>{tbl}</details>'
      +callout('hook','记忆钩',f'<b style="font-family:var(--serif);font-size:1.1em">{esc(m["hook"])}</b>')+mapdef(m))
    return sec('m-'+uid,m['ico'],m['title'],inner,'msec')
def deleg_bars(m):
    rows=m['deleg']; mx=max(r[1] for r in rows); W=560; rh=28; H=len(rows)*rh+10
    o=[f'<svg class="bars" viewBox="0 0 {W} {H}" role="img" aria-label="多特大会外国代表团人数" style="width:100%;height:auto">']
    for i,(n,v,c) in enumerate(rows):
        y=i*rh+4; w=(W-200)*v/mx if v else 0
        o.append(f'<text x="118" y="{y+17}" text-anchor="end" style="fill:var(--fg);font-size:13px">{esc(n)}</text><rect class="bar-grow" x="126" y="{y+3}" width="{max(w,3):.0f}" height="18" rx="9" style="fill:var({c});--i:{i}"/><text x="{132+w:.0f}" y="{y+17}" style="fill:var(--fg);font-size:13px;font-weight:800">{v if v else "空位"}</text>')
    o.append('</svg>'); return ''.join(o)
def ref_dots(m):
    pts=[(1517,'维滕堡','--gold'),(1519,'苏黎世','--grat'),(1523,'斯特拉斯堡','--teal'),(1529,'巴塞尔','--teal'),(1529,'马尔堡','--misery'),(1536,'日内瓦','--grat'),(1550,'伦敦','--intro'),(1563,'海德堡','--deliv'),(1571,'埃姆登','--intro'),(1619,'多特','--grat')]
    # v9: four label tiers (2 above, 2 below the axis), greedy placement so dense years (1517–1536) never overlap
    W=640;H=196;AY=96;X=lambda y:30+(y-1510)*(W-60)/115
    TI=[(60,46,-1),(136,150,1),(28,14,-1),(170,184,1)]  # (name y, year y, side)
    o=[f'<svg class="dots" viewBox="0 0 {W} {H}" role="img" aria-label="改教城市时间轴" style="width:100%;height:auto"><line x1="30" x2="{W-30}" y1="{AY}" y2="{AY}" style="stroke:var(--bd);stroke-width:3"/>']
    for yv in range(1510,1630,20): o.append(f'<text x="{X(yv):.0f}" y="{AY+18}" text-anchor="middle" style="fill:var(--muted);font-size:10.5px">{yv}</text><line x1="{X(yv):.0f}" x2="{X(yv):.0f}" y1="{AY-6}" y2="{AY+6}" style="stroke:var(--bd)"/>')
    right=[-1e9]*4
    for i,(y,n,c) in enumerate(pts):
        x=X(y);hw=max(12.5*len(n),30)/2+4
        k=next((t for t in range(4) if right[t]<x-hw),min(range(4),key=lambda t:right[t]));right[k]=x+hw
        ny,yy,sd=TI[k];ly=ny+8 if sd<0 else ny-13
        o.append(f'<g class="dot" style="--i:{i}"><line x1="{x:.0f}" x2="{x:.0f}" y1="{AY}" y2="{ly}" style="stroke:var({c});stroke-dasharray:2 3"/><circle cx="{x:.0f}" cy="{AY}" r="7" style="fill:var({c})"/><text x="{x:.0f}" y="{ny}" text-anchor="middle" style="fill:var(--fg);font-size:12px;font-weight:800">{n}</text><text x="{x:.0f}" y="{yy}" text-anchor="middle" style="fill:var({c});font-size:11px;font-weight:700">{y}</text></g>')
    if right[3]<-1e8: o[0]=o[0].replace(f'viewBox="0 0 {W} {H}"',f'viewBox="0 0 {W} 160"')
    o.append('</svg>'); return ''.join(o)
def trans_bars():
    rows=[('德文 / 拉丁文','1563',100,'--deliv'),('荷兰文','1563–66',86,'--intro'),('英文','1567',70,'--gold'),('多特公订','1619',100,'--grat'),('随荷兰教会出海','十七世纪',78,'--teal'),('汉语等近现代译本','近现代',64,'--misery')]
    W=640; rh=30; H=len(rows)*rh+8
    o=[f'<svg class="bars" viewBox="0 0 {W} {H}" role="img" aria-label="主要译本与年份" style="width:100%;height:auto">']
    for i,(n,y,v,c) in enumerate(rows):
        yy=i*rh+4; w=(W-240)*v/100
        o.append(f'<text x="150" y="{yy+17}" text-anchor="end" style="fill:var(--fg);font-size:13px">{esc(n)}</text><rect class="bar-grow" x="158" y="{yy+4}" width="{w:.0f}" height="18" rx="9" style="fill:var({c});--i:{i}"/><text x="{166+w:.0f}" y="{yy+17}" style="fill:var(--fg);font-size:12.5px;font-weight:700">{esc(y)}</text>')
    o.append('</svg><p class="small muted">长度只表示「这一步在传播史上的分量」的示意，不是印数或语种完备清单。</p>'); return ''.join(o)

def lanes_chart(maps):
    """Overview: one lane per map, year span of its story (history maps only)."""
    import re as _r
    W=640; rows=[m for m in maps if m['page']=='maps']; H=len(rows)*34+30; ysall=[int(x) for m in maps if m["page"]=="maps" for y,_ in m["story"] for x in _r.findall(r"1[4-9]\d\d",y)] or [1500,1650]; y0,y1=min(ysall)//25*25, (max(ysall)+24)//25*25; X=lambda y:110+(y-y0)*(W-130)/max(y1-y0,1)
    o=[f'<svg class="lanes" viewBox="0 0 {W} {H}" role="img" aria-label="历史地图的年代跨度" style="width:100%;max-width:100%;height:auto">']
    cols=['--deliv','--gold','--intro','--teal','--grat']
    for i,m in enumerate(rows):
        ys=[int(x) for y,_ in m['story'] for x in _r.findall(r'1[4-9]\d\d',y)]; a,b=(min(ys) if ys else y0),(max(ys) if ys else y1); y=i*34+6
        o.append(f'<a href="{map_href(m["id"])}"><text x="102" y="{y+16}" text-anchor="end" style="fill:var(--fg);font-size:12.5px;font-weight:700">{m["ico"]} {esc(m["short"])}</text><rect class="bar-grow" x="{X(a):.0f}" y="{y+3}" width="{max(X(b)-X(a),8):.0f}" height="18" rx="9" style="fill:var({cols[i%5]});--i:{i}"/>'
                 +''.join(f'<circle cx="{X(int(t)):.0f}" cy="{y+12}" r="3.2" style="fill:var(--ink)"/>' for yy,_ in m['story'] for t in _r.findall(r'1[4-9]\d\d',yy)[:1] if int(t)>=y0)+'</a>')
    for yv in range(y0,y1+1,max(25,(y1-y0)//6 or 25)): o.append(f'<text x="{X(yv):.0f}" y="{H-4}" text-anchor="middle" style="fill:var(--muted);font-size:11px">{yv}</text>')
    o.append('</svg>'); return ''.join(o)
# v12.3: themed sub-pages (about 2-3 concept+live pairs each)
THEMES=[
 dict(id='creeds',file='maps-creeds.html',ico='⛪',title='普世信经与大公会议',
      lead='从耶路撒冷到尼西亚、君士坦丁堡、亚历山太与罗马：三大信经在地中海沿岸被公开承认。',
      ids=['creeds'],kind='maps'),
 dict(id='pfalz',file='maps-pfalz.html',ico='🏰',title='普法尔茨与海德堡',
      lead='1563 年的选帝侯宫廷、海德堡城，以及后来三十年战争中普法尔茨的命运。',
      ids=['pal','hd1563','tyw'],kind='maps'),
 dict(id='reformation',file='maps-reformation.html',ico='🔥',title='改教传播与两位作者',
      lead='从维滕堡、苏黎世、日内瓦到海德堡的改教水流，以及乌尔西努与俄利维亚努走过的路。',
      ids=['ref','uo'],kind='maps'),
 dict(id='netherland',file='maps-netherland.html',ico='🌷',title='尼德兰、比利时信条与多特',
      lead='德布利的信条之路、难民的流亡，以及 1618–1619 多特大会如何确认三项联合信条。',
      ids=['belgic','dort','mig'],kind='maps'),
 dict(id='spread',file='maps-spread.html',ico='🌐',title='译本之路与今日认信',
      lead='要理问答怎样被译成多国语言走向世界，以及三项联合信条今天还在哪些教会被认信。',
      ids=['trans','today'],kind='maps'),
 dict(id='covenant',file='geo-covenant.html',ico='📜',title='圣约之路',
      lead='从吾珥到锡安：亚伯拉罕蒙召、出埃及——一约在多地施行。',
      ids=['cov','abr','exo'],kind='bible'),
 dict(id='gospel',file='geo-gospel.html',ico='✝️',title='福音地理与保罗旅程',
      lead='从伯利恒到加利利到耶路撒冷，再到保罗把福音带到外邦。',
      ids=['gal','paul'],kind='bible'),
]
FILE_BY_ID={mid:th['file'] for th in THEMES for mid in th['ids']}
HIST=[th for th in THEMES if th['kind']=='maps']
BIBL=[th for th in THEMES if th['kind']=='bible']

def map_file(mid):
    return FILE_BY_ID.get(mid, 'maps.html')

def map_href(mid, pre='', frag=None):
    return f"{pre}{map_file(mid)}#{frag or ('m-'+mid)}"

def redir_script(hub):
    """Early head script: maps.html#m-creeds (and sibling anchors) jump to the right sub-page."""
    payload=json.dumps(FILE_BY_ID,ensure_ascii=False)
    return (
        '<script>(function(){var BY='+payload+';'
        'var h=(location.hash||"").replace(/^#/,"");if(!h)return;'
        'var f=BY[h]||(h.slice(0,2)==="m-"&&BY[h.slice(2)])||(function(){var i=h.indexOf("-");return i>0&&BY[h.slice(0,i)]})();'
        'if(!f)return;var here=(location.pathname.split("/").pop()||"index.html");'
        'if(f!==here)location.replace(f+"#"+h)})();</script>'
    )

def theme_cards(themes, pre=''):
    cards=[]
    for th in themes:
        first=MD.BY[th['ids'][0]]
        thumb=mapsvg.illustrate(first,W=420,small=True,uid=th['id']+'-hub')
        thumb=re.sub(r'\sdata-cm="[^"]*"','',thumb).replace('class="cmap ','class="cmap fbk ')
        n=len(th['ids']); pls=sum(len(MD.BY[i]['places']) for i in th['ids'])
        cards.append(
            f'<a class="card lift mhcard" href="{pre}{th["file"]}" style="--c:var({first["places"][0][7]})">'
            f'<div class="mhthumb" aria-hidden="true">{thumb}</div>'
            f'<span class="ai">{th["ico"]}</span><b>{esc(th["title"])}</b>'
            f'<p class="small muted">{esc(th["lead"])}</p>'
            f'<span class="chip">{n} 组示意图 + 实时地图 · {pls} 个地点</span></a>'
        )
    return '<div class="mhgrid">'+''.join(cards)+'</div>'

def theme_chips(current, pre=''):
    items=[f'<a class="chip" href="{pre}maps.html">🗺️ 地图总览</a>']
    for th in THEMES:
        on=' on' if th['id']==current else ''
        items.append(f'<a class="chip{on}" href="{pre}{th["file"]}">{th["ico"]} {esc(th["title"])}</a>')
    return '<nav class="mhsub" aria-label="地图专题">'+''.join(items)+'</nav>'

def theme_pager(th, pre=''):
    seq=THEMES
    i=next(n for n,x in enumerate(seq) if x['id']==th['id'])
    prev=seq[i-1] if i>0 else None
    nxt=seq[i+1] if i+1<len(seq) else None
    left=f'<a href="{pre}{prev["file"]}">⬅ {prev["ico"]} {esc(prev["title"])}</a>' if prev else f'<a href="{pre}maps.html">⬅ 🗺️ 历史地图集</a>'
    right=f'<a class="r" href="{pre}{nxt["file"]}">{nxt["ico"]} {esc(nxt["title"])} ➡</a>' if nxt else f'<a class="r" href="{pre}maps.html">🗺️ 历史地图集 ➡</a>'
    return f'<div class="pager">{left}{right}</div>'

def atlas_cards(maps,pre=''):
    return '<div class="grid g4 atl">'+''.join(
        f'<a class="card lift atc" href="{map_href(m["id"],pre)}" style="--c:var({m["places"][0][7]})">'
        f'<span class="ai">{m["ico"]}</span><b>{esc(m["short"])}</b>'
        f'<span class="small muted">{len(m["places"])} 个地点 · {len(m["routes"])} 条路线</span></a>'
        for m in maps)+'</div>'
MAPJS=lambda pre:f'<script src="{pre}assets/js/map.js" defer data-root="{pre}"></script>'
SRCNOTE='<p class="small muted mapsrc">🧭 地图说明：示意图 / 情景图 / 讲解图与“主题”底图由 Natural Earth（公有领域）在本站构建时生成，<b>不依赖任何外部服务</b>。实时地图使用本站自带的 MapLibre GL 引擎。在线底图可在每张地图的「📚 底图」中手动选择（选择会自动记住），也可使用「🗺️ 自动」：按 Esri 街道 / 地形 / CARTO Voyager · Positron / OSM / OSM Humanitarian / OpenTopoMap / OpenFreeMap / Esri 国家地理 · 自然地貌 / USGS / GeoQ / 高德 的顺序探测，8 秒无瓦片或连续失败即改用下一个；全部失败则退回站内 Natural Earth 底图。卫星为 Esri World Imagery。Stadia / Stamen 现需密钥，本站未接入。高德与 GeoQ 为中国可达源，采用 GCJ-02 坐标，与本站 WGS-84 地点会有数百米偏移，仅作底图；高德无官方密钥，公开瓦片随时可能失效。浏览器不支持 WebGL 时显示同一幅示意图。历史区域圆圈仅为示意，不代表当时的精确疆界；圣经地点多为传统推测位置。</p>'

def build():
    os.makedirs(os.path.join(SITE,'assets','geo'),exist_ok=True)
    shutil.copy(os.path.join(os.path.dirname(__file__),'geo_out','base.json'),os.path.join(SITE,'assets','geo','base.json'))
    vd=os.path.join(SITE,'assets','vendor'); os.makedirs(vd,exist_ok=True)
    srcdir='/workspace/tools/node_modules/maplibre-gl/dist'
    if not os.path.exists(os.path.join(srcdir,'maplibre-gl.js')):
        srcdir=vd
    for f in ('maplibre-gl.js','maplibre-gl.css','LICENSE.txt'):
        src=os.path.join(srcdir, f if f!='LICENSE.txt' or os.path.exists(os.path.join(srcdir,'LICENSE.txt')) else 'maplibre-LICENSE.txt')
        dst=os.path.join(vd,('maplibre-' if f=='LICENSE.txt' else '')+f)
        if os.path.abspath(src)!=os.path.abspath(dst) and os.path.exists(src):
            shutil.copy(src,dst)
    H=[m for m in MD.MAPS if m['page']=='maps']; B=[m for m in MD.MAPS if m['page']=='bible']
    npl=sum(len(m['places']) for m in MD.MAPS); nrt=sum(len(m['routes']) for m in MD.MAPS)
    kpi=''.join(f'<div><b>{v}</b>{t}</div>' for v,t in [(len(THEMES),'个专题'),(len(MD.MAPS),'组地图'),(npl,'个地点'),(nrt,'条路线')])
    hero=('<section class="hero reveal hero-map"><span class="chip d">🗺️ 历史 · 地图 · 圣约</span>'
          '<h1>历史地图集：要理问答走过的路</h1>'
          '<p class="lead">按主题分成几个短页，每页大约 2–3 组<b>概念示意图 + 实时交互地图</b>。'
          '先选一条路线走进去；旧的 <code>maps.html#锚点</code> 会自动带到对应专题页。</p>'
          f'<div class="kpi">{kpi}</div></section>')
    ov=sec('m-overview','🧭','选一条路线',
        callout('core','怎么用','点下面的专题卡片进入分页。每页打开后，第一组地图就在首屏附近，滚动停下约 0.3 秒即加载实时地图。')
        +hh(2,'ov-hist','🏰','改教与教会历史')+theme_cards(HIST)
        +hh(2,'ov-bible','📜','圣经地理与圣约')+theme_cards(BIBL)
        +'<div class="card reveal" style="margin-top:14px">'+hh(2,'ov-all','🗂️','全部地图（按地点跳转）')+atlas_cards(MD.MAPS)+'</div>'
        +'<div class="card reveal" style="margin-top:14px">'+hh(2,'ov-lanes','📊','各图年代跨度（点击跳转）')+'<div class="chart mm">'+lanes_chart(MD.MAPS)+'</div></div>')
    body=hero+ov+'<div class="pager"><a href="history.html">⬅ 🗺️ 历史地理（时间线 · 人物 · 文化）</a><a class="r" href="geo-bible.html">📖 圣经地理 ➡</a></div>'
    note_src(SRCNOTE)
    page('maps.html','历史地图集',body,'海德堡要理问答历史地图集总览：普世信经、普法尔茨与海德堡、改教与作者、尼德兰与多特、译本与今日、圣约之路',head=redir_script('maps.html'))

    hb=('<section class="hero reveal hero-map"><span class="chip g">📖 圣经地理 · 圣约历史</span>'
        '<h1>圣经地理：恩典之约走过的路</h1>'
        '<p class="lead">要理问答的教义不是抽象的观念，而是神在<b>真实的时间与地点</b>中的作为。'
        '这里分成两个短页：<b>圣约之路</b>（吾珥到西奈）与<b>福音地理与保罗旅程</b>。</p></section>')
    ov2=sec('m-bov','🧭','选一张圣经地图',theme_cards(BIBL)+'<div class="card reveal" style="margin-top:14px">'+hh(2,'gb-all','🗂️','全部圣经地图')+atlas_cards(B)+'</div>')
    bb=hb+ov2+'<div class="pager"><a href="bible.html">⬅ 📖 圣经神学与圣约</a><a class="r" href="maps.html">🗺️ 历史地图集 ➡</a></div>'
    note_src(SRCNOTE)
    page('geo-bible.html','圣经地理',bb,'与海德堡要理问答相关的圣经地理：圣约之路、亚伯拉罕、出埃及、福音地理、保罗旅程',head=redir_script('geo-bible.html'))

    for th in THEMES:
        maps=[MD.BY[k] for k in th['ids']]
        kind='历史地图' if th['kind']=='maps' else '圣经地理'
        hero=('<section class="hero reveal hero-map short"><span class="chip">'+th['ico']+' '+kind+'</span>'
              '<h1>'+esc(th['title'])+'</h1><p class="lead">'+esc(th['lead'])+'</p>'+theme_chips(th['id'])+'</section>')
        body=hero+''.join(map_section(m) for m in maps)+theme_pager(th)+MAPJS('')
        note_src(SRCNOTE)
        page(th['file'],th['title'],body,th['lead'].rstrip('。')+'：'+'、'.join(MD.BY[k]['short'] for k in th['ids']))
    print('maps pages done',sum(len(mapsvg.concept(m)) for m in MD.MAPS)//1024,'KB svg ·',2+len(THEMES),'pages')

def ld_block(n):
    """Compact map card for a Lord's Day page (first linked map gets a small static illustration)."""
    items=MD.LDMAP.get(n)
    if not items: return ''
    mid,why=items[0]; m=MD.BY[mid]
    href=lambda mm: map_href(mm['id'], '../')
    more=''.join(f'<a class="chip" href="{href(MD.BY[i])}">{MD.BY[i]["ico"]} {esc(MD.BY[i]["short"])}：{esc(w)}</a>' for i,w in items[1:])
    inner=(f'<div class="grid g2 ldgeo"><a class="card reveal mthumb" href="{href(m)}" aria-label="打开地图：{esc(m["title"])}">{mapsvg.illustrate(m,W=420,small=True,uid=m["id"]+"-s")}</a>'
           f'<div class="card pan why reveal">{hh(2,"geo-why",m["ico"],esc(m["title"]))}{hh(3,"geo-art","🎨",esc(m.get("short") or m["title"])+"：舞台示意")}{callout("hist","历史",md(why+"。"))}<p>{md(m["core"])}</p><div class="btns"><a class="btn pri" href="{href(m)}">🗺️ 打开概念图 + 实时地图</a></div>{("<div class=tags style=margin-top:10px>"+more+"</div>") if more else ""}</div></div>')
    return sec('geo','🗺️','历史与地理：这一主日的舞台',inner)
if __name__=='__main__': build()

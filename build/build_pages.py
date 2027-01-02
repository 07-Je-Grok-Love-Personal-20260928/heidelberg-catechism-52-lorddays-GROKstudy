from common import *
from mindmaps_v18 import hc_interactive_mindmap
import svgs
def ldgrid_groups():
    out=[]
    for k,pn,a,b,t in GROUPS:
        out.append(f'<div class="grp" style="--k:{min(b-a+1,6)}"><h3 id="grp{a}" data-toc="{part(a)[3]} {pn} · {t}（主日{a}{"–"+str(b) if b!=a else ""}）" style="color:{part(a)[2]}">{part(a)[3]} {pn} · {t}<span class="small muted">　主日 {a}{"–"+str(b) if b!=a else ""}</span></h3><div class="ldgrid">')
        for n in range(a,b+1):
            ld=D['hc'][n-1];p=part(n);qa,qb=qrange(ld)
            out.append(f'<a class="ld reveal" data-ld-card="{n}" data-p="{p[0]}" href="ld/{n:02d}.html" style="--c:{p[2]}"><div class="n">{LDI[n]} 主日 {n} · Q{qa}{"–"+str(qb) if qb!=qa else ""}</div><div class="t">{esc(N[n]["t"])}</div><div class="k">{esc(N[n]["k"])}</div><div class="rv" aria-hidden="true"><b>💎 论题</b><br>{esc(re.sub(r"[*=~_:!]{2}","",T[n][0]))}</div></a>')
        out.append('</div></div>')
    return '<div class="grps">'+''.join(out)+'</div>'
def ldgrid_mini(pre=''):
    out=['<div class="ldgrid mini">']
    for ld in D['hc']:
        n=ld['n'];p=part(n)
        out.append(f'<a class="ld" data-ld-card="{n}" data-p="{p[0]}" href="{pre}ld/{n:02d}.html" style="--c:{p[2]}" title="{esc(N[n]["k"])}"><span class="n">{LDI[n]} {n}</span><span class="t">{esc(N[n]["t"])}</span></a>')
    out.append('</div>'); return ''.join(out)
def xheat():
    """v6: cross-reference heatmap — 52 LDs x (questions, Belgic, Dort, WSC)."""
    rows=[('问答','--intro',lambda n,ld:len(ld['qas'])),('比利时','--deliv',lambda n,ld:len(N[n]['bc'])),('多特','--grat',lambda n,ld:len(N[n]['cd'])),('威斯敏斯特','--gold',lambda n,ld:len(N[n]['wsc']))]
    cw,ch,lx=13,20,76; W=lx+52*cw+4; H=len(rows)*(ch+4)+26
    o=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="52 主日交叉引用热力图" style="width:100%;min-width:640px;height:auto">']
    for r,(lab,var,f) in enumerate(rows):
        vals=[f(ld['n'],ld) for ld in D['hc']]; mx=max(vals) or 1; y=r*(ch+4)
        o.append(f'<text x="0" y="{y+14}" style="fill:var(--fg);font-size:12px">{lab}</text>')
        for i,(ld,v) in enumerate(zip(D['hc'],vals)):
            op=0.08 if v==0 else round(.25+.75*v/mx,2)
            o.append(f'<a href="ld/{ld["n"]:02d}.html"><rect x="{lx+i*cw}" y="{y}" width="{cw-2}" height="{ch}" rx="3" style="fill:var({var});opacity:{op}"><title>主日{ld["n"]} {esc(N[ld["n"]]["t"])}：{lab} {v}</title></rect></a>')
    yb=len(rows)*(ch+4)+14
    for i in range(0,52,4): o.append(f'<text x="{lx+i*cw}" y="{yb}" style="fill:var(--muted);font-size:10px">{i+1}</text>')
    o.append('</svg>'); return ''.join(o)
def ldgrid(pre=''):
    out=['<div class="ldgrid">']
    for ld in D['hc']:
        n=ld['n'];p=part(n);a,b=qrange(ld)
        out.append(f'<a class="ld reveal" data-ld-card="{n}" data-p="{p[0]}" href="{pre}ld/{n:02d}.html" style="--c:{p[2]}"><div class="n">{LDI[n]} 主日 {n} · Q{a}{"–"+str(b) if b!=a else ""}</div><div class="t">{esc(N[n]["t"])}</div><div class="k">{esc(N[n]["k"])}</div><div class="rv" aria-hidden="true"><b>💎 论题</b><br>{esc(re.sub(r"[*=~_:!]{2}","",T[n][0]))}</div></a>')
    out.append('</div>'); return ''.join(out)
# ---------------- INDEX
legend='<div class="tags" style="display:flex;flex-wrap:wrap;gap:8px"><span class="chip i">💜 引言</span><span class="chip m">💔 罪与愁苦</span><span class="chip d">✝️ 得救</span><span class="chip g">🌿 感恩</span><span class="chip" style="border-color:var(--hard)">⚠️ 难点</span><span class="chip" style="border-color:var(--key)">🔑 重点</span></div>'
idx=''
idx+=sec('essence','💎','唯一的安慰：全书精华',f'''{callout('core','核心','《海德堡要理问答》的总论题是<span class="mk-k">“唯一的安慰”</span>：“或生或死，我的身体和灵魂都<span class="mk-b">不属于我自己</span>，而属于我信实的救主耶稣基督”（第1问）。全书按<span class="mk-u">罪（愁苦）→ 恩（得救）→ 谢（感恩）</span>展开，呼应罗马书 1:18–3:20、3:21–11 章与 12–16 章的福音次序。')}
{callout('gold','金句',f'“{esc(T[1][2])}”<span class="src">　—— 第1问原文</span>')}
{callout('trap','易错','把“感恩”理解为<span class="mk-r">赚取救恩的条件</span>：第三部的好行为是<span class="mk-u">得救的果子</span>而非根据（参第86、91问）。')}
{callout('hook','记忆钩','三件事：<b>罪多大 → 怎得救 → 怎感谢</b>（第2问）——<b>镜子 · 救主 · 生活</b>。')}
<div class="grid" style="margin-top:14px;grid-template-columns:1fr"><div class="card reveal">{hh(2,"ch-parts","📊","129 问的三部分比例")}{hh(3,"ch-parts-r","📐","罪 · 恩 · 谢占全书的份额")}<div class="chart">{svgs.parts_stack()}</div><p class="small muted">得救部分占 57%：要理问答把最多篇幅放在“基督为我做了什么”。</p></div>
<div class="card reveal">{hh(2,"ch-bars","📈","每个主日的问答数")}{hh(3,"ch-bars-r","🔢","按主日看问答密度")}<div class="chart mm"><div style="min-width:560px">{svgs.q_bars()}</div></div><p class="small muted">最长的是主日 16（第40–44问：受死、埋葬、下到阴间），共 5 问。</p></div></div>''')
idx+=sec('tri','🌈','三重结构：罪 · 恩 · 谢',f'''<div class="card reveal"><p style="margin:0 0 10px">一句话记住全书骨架：<span class="mn" style="display:inline-block;padding:4px 12px;font-size:20px">1 安慰 → 3 罪 → 27 恩 → 21 谢</span></p><p class="small muted" style="margin:0 0 12px">引言 1 + 愁苦 3 + 得救 27 + 感恩 21 = 52 主日；其中“得救”= 中保 2（5–6）+ 信心与使徒信经 16（7–22）+ 称义 2（23–24）+ 圣言·圣礼·钥匙 7（25–31）。</p><div class="mm">{svgs.tri()}</div></div>''')
idx+=sec('all52','📅','52 主日一览',f'<p class="muted small">点击任一主日进入原文与深度解析；分组与交叉引用见 <a href="lorddays.html">52 主日总览</a>。</p>{ldgrid_mini()}')
idx+=sec('three','🏛️','三大支柱：信经 · 十诫 · 主祷文','''<div class="grid">
<div class="card pan why reveal lift"><h3>📜 使徒信经 → 信什么</h3><p>主日 7–22（第 23–58 问）：按三位一体分为父与创造、子与救赎、圣灵与成圣。</p></div>
<div class="card pan core reveal lift"><h3>⚖️ 十诫 → 怎样活</h3><p>主日 34–44（第 92–115 问）：律法的第三功用——蒙恩者感恩生活的准则。</p></div>
<div class="card pan cov reveal lift"><h3>🙏 主祷文 → 怎样求</h3><p>主日 45–52（第 116–129 问）：祷告是“感恩中最重要的一部分”（第116问）。</p></div></div>
<p class="muted small">此外，圣言与圣礼（主日 25–31）把“信”连于教会生活：讲道、洗礼、圣餐、天国钥匙。古代教会的教理问答传统即以“信经—十诫—主祷文”为三大纲，海德堡继承而以“安慰”统摄。</p>''')
idx+=sec('mindmap','🧭','思维导图：52 主日的骨架',f'<div class="card reveal mm" style="color:var(--fg)">{svgs.mindmap()}</div>')
idx+=sec('drama','🎭','整本圣经的四幕剧',f'<div class="card reveal mm">{svgs.drama()}</div><p class="muted small">要理问答不是零散的教义清单，而是把“创造—堕落—救赎—完成”的圣经大故事，转化为一个人“或生或死”的安慰。</p>')
guide_sec=sec('guide','🛤️','学习路径与使用指南',f'''<div class="grid g4">
<a class="card lift reveal" href="essence.html"><h3>① 💎 本质</h3><p class="muted">一项认信、一条圣约、一种救恩</p></a>
<a class="card lift reveal" href="bible.html"><h3>② 🌍 整体</h3><p class="muted">圣经神学、圣约神学、多视角</p></a>
<a class="card lift reveal" href="topics.html"><h3>③ 🧩 专题</h3><p class="muted">地、家族、血脉、律法、祷告、圣礼等 14 个专题</p></a>
<a class="card lift reveal" href="history.html"><h3>④ 🗺️ 历史地图</h3><p class="muted">1563 海德堡、时间线、16 组地图</p></a>
<a class="card lift reveal" href="lorddays.html"><h3>⑤ 🔍 逐主日</h3><p class="muted">原文、逻辑链、难点、应用</p></a>
<a class="card lift reveal" href="compare.html"><h3>⑥ ⚖️ 对比</h3><p class="muted">三项联合信条与三大信经</p></a>
<a class="card lift reveal" href="memory.html"><h3>⑦ 🧠 速记</h3><p class="muted">口诀、129 张卡片、测验</p></a>
<a class="card lift reveal" href="texts/hc.html"><h3>⑧ 📜 原文</h3><p class="muted">干净阅读版与背诵模式</p></a></div>
<div class="grid g2" style="margin-top:14px"><div class="card reveal"><h3 id="lg-theme">🎨 十套配色主题</h3><div class="thstrip">{theme_buttons()}</div></div>
<div class="card reveal"><h3 id="lg-color">🌈 颜色、标记与快捷键</h3>{legend}<p class="small muted" style="margin:10px 0 0">笔记标记完整图例见 <a href="marks.html">🖍️ 笔记标记系统</a>；点击文中经文出处可弹出《和合本修订版 2010》经文。快捷键：<b>T</b> 隐藏/显示目录 · <b>M</b> 切换笔记标记 · <b>?</b> 查看全部快捷键。</p></div></div>''')
note_src('本站全部信条与信经原文一字不改引自 ccifellowship.org《中国改革宗敬拜手册》。')
note_src('配色说明：紫＝引言（主日1），红＝罪与愁苦（主日2–4），蓝＝得救（主日5–31），绿＝感恩（主日32–52）；绿框表示本机已标记学完。点击任一经文出处弹出《和合本修订版 2010》经文。')
# idx analytical sections moved into analysis.html (1.2)
# ---------------- BIBLE
bib=''
bib+=sec('story','📖','一、圣经的大故事',f'''<div class="card reveal mm">{svgs.drama()}</div><div class="grid g2" style="margin-top:16px">
<div class="card pan big reveal"><h3>🌅 创造：神的国度与形像</h3><p>神从无中藉圣言创造万有，造人有他的形像（第6问），在乐园中与人相交。人被赋予“治理”的使命，以敬拜和顺服反映神的荣耀。<b class="key">要理问答：主日3、9、10。</b></p></div>
<div class="card pan err reveal"><h3>🍎 堕落：背约与咒诅</h3><p>亚当作为全人类的盟约元首背叛（第7问），罪责与败坏传给众人。律法如镜子照出这一现实（主日2）。神的公义必须对罪施行刑罚（主日4）。</p></div>
<div class="card pan why reveal"><h3>✝️ 救赎：从乐园的应许到十字架与五旬节</h3><p>第19问是全书最“圣经神学”的一问：福音“在乐园中首先启示”，藉族长、先知宣告，以献祭和律法仪式预表，最后在爱子身上成全。基督作为真神真人的中保（主日5–6），以先知、祭司、君王三职（主日12）完成救赎；圣灵把救恩施行出来（主日20–31）。</p></div>
<div class="card pan core reveal"><h3>👑 完成：复活、审判、永生</h3><p>基督再来审判（主日19）、身体复活与永生（主日22）、国度完全（第123问）。整本要理问答以“阿们”（第129问）作结——神的应许比我的感觉更确实。</p></div></div>''')
LAD='<div class="cov-mobile"><div class="tl"><div class="ev reveal" style="--c:var(--gold)"><div class="card" style="padding:12px 14px"><b style="color:var(--gold)">🔺 救赎之约</b><div class="small">三一神永恒的定旨：父拣选 · 子担保 · 圣灵施行</div></div></div><div class="ev reveal" style="--c:var(--intro)"><div class="card" style="padding:12px 14px"><b style="color:var(--intro)">🌳 创造中的约（行为之约/生命之约）</b><div class="small">亚当为全人类盟约元首，要求完全顺服</div></div></div><div class="ev reveal" style="--c:var(--misery)"><div class="card" style="padding:12px 14px"><b style="color:var(--misery)">💔 背约堕落（创3）</b><div class="small">罪与愁苦——HC 主日2–4</div></div></div><div class="ev reveal" style="--c:var(--deliv)"><div class="card" style="padding:12px 14px"><b style="color:var(--deliv)">✝️ 恩典之约（创3:15 女人的后裔）</b><div class="small">一约多施行，本质合一</div></div></div><div class="ev reveal" style="--c:var(--deliv)"><div class="card" style="padding:12px 14px"><b style="color:var(--deliv)">🌈 挪亚之约</b><div class="small">保守世界，为救赎历史预备舞台</div></div></div><div class="ev reveal" style="--c:var(--deliv)"><div class="card" style="padding:12px 14px"><b style="color:var(--deliv)">⭐ 亚伯拉罕之约</b><div class="small">“我要作你和你后裔的神”；割礼 → 洗礼（HC 第74问）</div></div></div><div class="ev reveal" style="--c:var(--deliv)"><div class="card" style="padding:12px 14px"><b style="color:var(--deliv)">⛰️ 西奈之约</b><div class="small">律法给蒙救赎的百姓（HC 主日34 序言）</div></div></div><div class="ev reveal" style="--c:var(--deliv)"><div class="card" style="padding:12px 14px"><b style="color:var(--deliv)">👑 大卫之约</b><div class="small">永远的君王与国度</div></div></div><div class="ev reveal" style="--c:var(--key)"><div class="card" style="padding:12px 14px"><b style="color:var(--key)">🩸 新约：基督——唯一中保</b><div class="small">HC 主日5–19</div></div></div><div class="ev reveal" style="--c:var(--deliv)"><div class="card" style="padding:12px 14px"><b style="color:var(--deliv)">🕊️ 圣灵施行</b><div class="small">信心 · 称义 · 圣礼 · 教会——HC 主日20–31</div></div></div><div class="ev reveal" style="--c:var(--grat)"><div class="card" style="padding:12px 14px"><b style="color:var(--grat)">🌿 盟约的回应</b><div class="small">感恩 · 十诫 · 祷告——HC 主日32–52</div></div></div><div class="ev reveal" style="--c:var(--gold)"><div class="card" style="padding:12px 14px"><b style="color:var(--gold)">🏙️ 新天新地</b><div class="small">“神的帐幕在人间”（启21:3）</div></div></div></div></div>'
cov='''<div class="mermaid">flowchart TD
P["🔺 救赎之约（三一神永恒的定旨）<br/>父拣选 · 子担保 · 圣灵施行"]:::g --> W["🌳 创造中的约（行为之约/生命之约）<br/>亚当为盟约元首 · 完全顺服"]:::i
W -->|"背约堕落 创3"| F["💔 罪与愁苦<br/>HC 主日2–4"]:::m
F -->|"创3:15 女人的后裔"| G["✝️ 恩典之约（一约多施行）"]:::d
G --> N1["🌈 挪亚之约：保守世界"]:::d
G --> A["⭐ 亚伯拉罕之约：我要作你和你后裔的神<br/>割礼 → 洗礼（HC 第74问）"]:::d
G --> M["⛰️ 西奈之约：律法为蒙救赎者的生活准则<br/>（HC 主日34序言）"]:::d
G --> Dv["👑 大卫之约：永远的君王"]:::d
A --> C
M --> C
Dv --> C["🩸 新约：基督——唯一中保<br/>HC 主日5–19"]:::y
C --> S["🕊️ 圣灵施行：信心·称义·圣礼·教会<br/>HC 主日20–31"]:::d
S --> T["🌿 盟约的回应：感恩·十诫·祷告<br/>HC 主日32–52"]:::gr
T --> E["🏙️ 新天新地：神的帐幕在人间 启21:3"]:::g
classDef g fill:#f59e0b33,stroke:#f59e0b
classDef i fill:#a78bfa33,stroke:#a78bfa
classDef m fill:#fb718533,stroke:#fb7185
classDef d fill:#60a5fa33,stroke:#60a5fa
classDef y fill:#facc1544,stroke:#facc15
classDef gr fill:#34d39933,stroke:#34d399
</div>'''
def acts_matrix():
    head='<tr><th>教义主题 ＼ 圣经大戏</th>'+''.join(f'<th class="ac-{k}">{i} {t}<br><span class="small muted">{sum(1 for n in range(1,53) if ld_act(n)==k)} 个主日</span></th>' for k,i,t in ACTS)+'</tr>'
    rows=''
    for a,b,t in LOCI:
        rows+=f'<tr><th>{t}<br><span class="small muted">主日{a}{"–"+str(b) if b!=a else ""}</span></th>'
        for k,_,_ in ACTS:
            cs=''.join(f'<a class="chip {part(n)[0]}" href="ld/{n:02d}.html" title="{esc(ld_label(n))}">{LDI[n]} {n}</a>' for n in range(a,b+1) if ld_act(n)==k)
            rows+=f'<td class="{"has" if cs else ""}">{cs}</td>'
        rows+='</tr>'
    return f'<div class="tbl actm reveal"><table><thead>{head}</thead><tbody>{rows}</tbody></table></div><p class="small muted">每个主日按其主要重心归入一幕（学习分类，并非唯一的划分）：例如主日19（再来审判）与主日22（复活永生）指向“完成”，主日9–10（创造与护理）属于“创造”，第三部感恩（32–52）是蒙恩者的“回应”。点击芯片即进入该主日；同样的映射也出现在每个主日页的“六级缩放”中。</p>'
bib+=sec('acts','🧩','52 主日 × 圣经大戏：教义主题矩阵',acts_matrix())
bib+=sec('covenant','🤝','二、圣约神学（Covenant Theology）','<div class="cov-desktop">'+cov+'</div>'+LAD+f'''<div class="grid g2" style="margin-top:16px">
<div class="card pan cov reveal"><h3>📌 海德堡要理问答本身的“盟约”语言</h3><ul class="clean"><li>第74问：婴孩“与父母同属于神的圣约和教会”——“割礼已被洗礼所取代”。</li><li>第82问：不信者领圣餐是“亵渎神的圣约”。</li><li>第103问：安息日聚会“与会众一同求告与我们立约的神”。</li><li>主日1 的“属于”（belonging）本身就是盟约关系的语言。</li></ul></div>
<div class="card pan why reveal"><h3>🧑‍🏫 历史：乌尔西努与俄利维亚努是盟约神学的先驱</h3><p>乌尔西努在为海德堡做准备的《大要理问答》（Catechesis maior，1562）中已用“自然之约/创造之约”与“恩典之约”的框架；俄利维亚努后来著《论神与选民之间恩典之约的本质》（De substantia foederis gratuiti, 1585）。因此，海德堡虽然没有系统展开盟约教义，却是在盟约神学的土壤中写成的。</p></div>
<div class="card pan hard reveal"><h3>⚠️ 欧陆改革宗内部的细微差异（难点）</h3><p>威斯敏斯特信仰告白第7章明言“行为之约”（WSC第12问称“生命之约”）。欧陆改革宗各宗派在用语上有差别：一些加拿大改革宗（CanRC）神学家偏好“创造之约/恩宠之约”的说法；美国更正改革宗（PRCA）强调盟约是神与选民之间的“团契关系”，不以“条件”视之；URCNA 等则多接受“行为之约—恩典之约”的传统表述。三者都承认：亚当是全人类的元首、救恩唯独出于恩典、基督是恩典之约唯一的中保。</p></div>
<div class="card reveal"><h3>🏴 威斯敏斯特对照（英文原文，opc.org）</h3><blockquote lang="en" class="small" style="border-left:3px solid var(--gold);padding-left:10px">{esc(WSC_EN[12])}</blockquote><blockquote lang="en" class="small" style="border-left:3px solid var(--gold);padding-left:10px">{esc(WSC_EN[20])}</blockquote></div></div>''')
angles=[('🏛️','历史视角','1563 年普法尔茨的政治与信仰处境：在路德宗、罗马教与改革宗之间寻求圣经的合一。','history.html'),
('🧱','系统神学视角','神论、人论、基督论、救恩论、教会论、圣礼论、末世论、伦理学——全部在 129 问中出现。','compare.html#matrix'),
('📖','圣经神学视角','从乐园到新天新地的救赎历史线（第19问）。','#story'),
('🤝','圣约神学视角','神与他百姓之间的盟约关系：应许、记号、要求、福分。','#covenant'),
('💗','教牧/经验视角','以“安慰”为钥匙：教义是为了使人“或生或死”都得安慰（第1问）。','ld/01.html'),
('⛪','礼仪/敬拜视角','52 主日的划分本是为下午崇拜讲道；圣礼与主祷文直接塑造敬拜。','ld/25.html'),
('🛡️','护教/论辩视角','面对罗马教（第80问）、重洗派（第74问）、路德宗（第47–48问）、反三一论者（主日8）。','compare.html'),
('🏫','教育视角','“用于教导年轻人，也为牧师和教师提供教义指南”——教会、家庭、学校三位一体的盟约教育。','memory.html')]
bib+=sec('angles','🔭','三、八个视角看同一部要理问答','<div class="grid">'+''.join(f'<a class="card lift reveal" href="{h}"><h3>{i} {t}</h3><p class="muted">{esc(d)}</p></a>' for i,t,d,h in angles)+'</div>')
bib+=sec('core','💎','四、本质核心：一句话、三件事、一位基督','<div class="card reveal">'+hh(2,'core-parts','💎','一句话、三件事、一位基督')+hh(3,'core-one','💎','一句话：第1问')+'<p class="mn">“我的身体和灵魂都不属于我自己，而属于我信实的救主耶稣基督。”（第1问）</p>'+hh(3,'core-three','③','三件事：罪 · 恩 · 谢')+'<ol class="core"><li><b>罪</b>：我必须知道我的罪恶和愁苦有多么深重（第2问）。</li><li><b>恩</b>：我怎样才能得救，并脱离这一切的罪恶和愁苦——唯独藉着真心信靠耶稣基督（第60问）。</li><li><b>谢</b>：我当如何为这样的拯救而感谢神——以真归正、遵行十诫、恒切祷告。</li></ol>'+hh(3,'core-christ','✝️','一位基督：唯一的中保')+'<p>全书的中心不是一个概念，而是一位位格：<span class="key">耶稣基督，真神真人，唯一的中保</span>。要理问答的“安慰”是客观的（基督已成就）、个人的（“我”）、群体的（“我们的父”）、末世的（“阿们”）。</p></div>')
# ---- v7: covenant-chain statistics (from notes7.E) ----
from notes7 import E as E7
import collections as _co
OTB='创出利民申书士得撒上撒下王上王下代上代下拉尼斯伯诗箴传歌赛耶哀结但何珥摩俄拿弥鸿哈番该亚玛'
_OT=set('创 出 利 民 申 书 士 得 撒上 撒下 王上 王下 代上 代下 拉 尼 斯 伯 诗 箴 传 歌 赛 耶 哀 结 但 何 珥 摩 俄 拿 弥 鸿 哈 番 该 亚 玛'.split())
def _books(r): return list(dict.fromkeys(re.findall(r'([一-龥]{1,2})\s?\d',r)))
def _bars(cnt,col,top=10):
    it=cnt.most_common(top); mx=it[0][1]
    return ''.join(f'<div class="bst"><span class="small"><b>{esc(b)}</b></span><span class="t"><span class="barx" style="background:{col};width:{100*c/mx:.0f}%"></span></span><span class="pc small muted">{c}</span></div>' for b,c in it)
_ot=_co.Counter(b for n in E7 for b in _books(E7[n]['ch'][0][1]))
_nt=_co.Counter(b for n in E7 for b in _books(E7[n]['ch'][1][1]))
_tot=_co.Counter(b for n in E7 for i in range(3) for b in _books(E7[n]['ch'][i][1]))
_otn=sum(c for b,c in _tot.items() if b in _OT); _ntn=sum(c for b,c in _tot.items() if b not in _OT)
bib+=sec('chainstat','🧬','圣约链统计：52 个“应许 → 成全 → 今天”从哪里来',f'''<p class="muted">每个主日页面都有一条三环“圣约链”（旧约应许 → 在基督里成全 → 今天的教会与我）。下面统计这 52 条链所引用的书卷（每主日每卷只计一次），看整本圣经如何汇聚到要理问答。</p>
<div class="grid g2"><div class="card reveal"><h3>📜 旧约应许：前 10 卷</h3>{_bars(_ot,'var(--intro)')}</div><div class="card reveal"><h3>✝️ 基督成全：前 10 卷</h3>{_bars(_nt,'var(--misery)')}</div></div>
<div class="card reveal" style="margin-top:14px"><h3>⚖️ 全部引用：旧约 {_otn} 次 · 新约 {_ntn} 次</h3><div class="ostrip" role="img" aria-label="旧约 {_otn} 新约 {_ntn}"><span style="flex:{_otn};background:var(--intro)">旧约 {_otn}</span><span style="flex:{_ntn};background:var(--grat)">新约 {_ntn}</span></div></div>''')
note_src('本页书卷缩写依和合本。经文引用次数统计为本站学习笔记的引用，并非要理问答原文的经文脚注。')
note_src('本页「海德堡要理问答本身的“盟约”语言」所列第74、82、103问引语，一字不改出自本站所引 ccifellowship.org《中国改革宗敬拜手册》原文。')
note_src('本页威斯敏斯特小要理问答第12、20问英文原文引自 <a href="https://opc.org/sc.html" target="_blank" rel="noopener">The Orthodox Presbyterian Church · Shorter Catechism</a>。')
page('bible.html','圣经神学与圣约神学',bib,'从整本圣经与圣约神学看海德堡要理问答')
# ---------------- LORDDAYS
# v15: 1.1 52 主日总览 (index.html) — pure essence ONLY, NO hero, NO "一、全部主日" heading, directly listing all 52 LDs + every question
def ld_essence_all():
    grps=[('i','💜 引言（主日 1）',range(1,2)),('m','💔 第一部分：人的愁苦（主日 2–4）',range(2,5)),('d','✝️ 第二部分：人的得救（主日 5–31）',range(5,32)),('g','🌿 第三部分：感恩（主日 32–52）',range(32,53))]
    out=[]
    for code,label,rng in grps:
        cards=[]
        for n in rng:
            ld=D['hc'][n-1]; p=part(n)
            qblocks=[]
            for q in ld['qas']:
                qn=qnum(q)
                ps=mark_answer(qn, q['a'])
                ans=''.join(f'<p>{x}</p>' for x in ps)
                refs=''.join(f'<li>{esc(r)}</li>' for r in q['refs'])
                rd=f'<details class="qa-refs"><summary>📖 经文出处（{len(q["refs"])}）</summary><ol class="refs">{refs}</ol></details>' if q['refs'] else ''
                qblocks.append(f'<details class="qa-acc" id="q{qn}"><summary class="qa-acc-q">{esc(q["q"])}</summary><div class="qa-acc-body"><div class="a">{ans}</div>{rd}</div></details>')
            cards.append(f'<article class="ld-ess" data-ld-card="{n}" data-p="{p[0]}" style="--c:{p[2]}"><div class="ld-ess-top"><span class="ld-ess-ttl">{LDI[n]} 主日 {n} · {esc(N[n]["t"])}</span><a class="ld-ess-go" href="ld/{n:02d}.html">深度解析 →</a></div><p class="ld-ess-k">{esc(N[n]["k"])}</p><div class="ld-ess-qs">{"".join(qblocks)}</div></article>')
        out.append(f'<div class="ld-ess-grp" data-p="{code}"><h2 class="ld-ess-h" id="part-{code}">{label}</h2><div class="ld-ess-grid">{"".join(cards)}</div></div>')
    return ''.join(out)

home_11=ld_essence_all()
note_src('本站全部信条与信经原文一字不改引自 ccifellowship.org《中国改革宗敬拜手册》。')
page('index.html','52 主日总览',home_11,'海德堡要理问答 52 主日总览 · 129 问速查与背诵')
page('lorddays.html','52 主日总览',home_11,'海德堡要理问答 52 主日总览 · 129 问速查与背诵')

# v15: 1.2 52 主日分析 (analysis.html) — combined analytical content from old 1.1 + old 1.2
lds=idx
lds+=sec('hc-mm-v18','🧠','52 主日交互式思维导图与救赎动态流程图',hh(2,'hc-mm-flow','🌊','全书救赎结构动态流程图与 52 主日交互式思维导图（17 组 · 129 问要点）')+'<p class="muted small">点击流程图节点或下方四部分标签，即可按「引言 → 罪与愁苦 → 得救 → 感恩」聚焦展开对应分支；点击任意主日标题直接进入该主日精讲与原文页。</p>'+hc_interactive_mindmap())
rows=''.join(f'<tr><td><a href="ld/{ld["n"]:02d}.html">{LDI[ld["n"]]} 主日{ld["n"]}</a></td><td>第{qrange(ld)[0]}–{qrange(ld)[1]}问</td><td><span class="chip {part(ld["n"])[0]}">{part(ld["n"])[1]}</span></td><td>{esc(" › ".join(ld["crumbs"][1:]) or "—")}</td><td>{"、".join(str(x) for x in N[ld["n"]]["bc"]) or "—"}</td><td>{len(N[ld["n"]]["cd"]) or "—"}</td><td>{"、".join(str(x) for x in N[ld["n"]]["wsc"]) or "—"}</td></tr>' for ld in D['hc'])
def term_bars():
    """v9: where each core doctrine word is concentrated — counted in the verbatim Q&A text, stacked by the catechism's 4 parts."""
    TERMS=['基督','信','恩典','罪','圣灵','安慰','律法','祷告','赦免','永生','福音','悔改','感恩','圣礼','洗礼','圣餐','称义','顺服','邻舍','国度','爱','救赎']
    PC={'i':'var(--intro)','m':'var(--misery)','d':'var(--deliv)','g':'var(--grat)'}
    rows=[]
    for t in TERMS:
        c={k:0 for k in PC}
        for ld in D['hc']:
            k=part(ld['n'])[0]
            for q in ld['qas']: c[k]+=sum(re.sub('<[^>]+>','',x).count(t) for x in [q['q']]+q['a'])
        rows.append((t,c))
    rows=[r for r in rows if sum(r[1].values())]; rows.sort(key=lambda r:-sum(r[1].values()))
    mx=max(sum(c.values()) for _,c in rows)
    lab={k:f'{ic} {nm}' for k,ic,nm,_,_,_ in PARTS}
    out=''.join(f'<div class="tbar" style="--i:{i}"><b class="tw">{esc(t)}</b><span class="tt barx" style="width:{100*sum(c.values())/mx:.1f}%">'+''.join(f'<i style="flex:{v};background:{PC[k]}" title="{esc(t)} · {lab[k]} {v} 次"></i>' for k,v in c.items() if v)+f'</span><span class="tn small muted">{sum(c.values())}</span></div>' for i,(t,c) in enumerate(rows))
    leg=''.join(f'<span><i style="background:{PC[k]}"></i>{lab[k]}</span>' for k in PC)
    return f'<div class="card reveal"><div class="tleg small">{leg}</div><div class="tbars">{out}</div><p class="small muted" style="margin:8px 0 0">统计范围：129 问的问句 + 答句原文（逐字，不含脚注经文）。读法：第二部篇幅最长（27 个主日），多数词自然集中在那里；但“律法”在第一部最多（用律法认罪），“邻舍”“祷告”“顺服”几乎都在第三部（感恩的生活），“基督”“信”贯穿全书——“罪 · 恩 · 谢”的骨架在用词上也看得见。</p></div>'
lds+=sec('terms','📊','核心词分布：22 个教义词在全书各部分的出现次数',term_bars())
lds+=sec('heat','🔥','交叉引用热力图：哪些主日与其他信条联系最密',f'<div class="card reveal"><div class="chart mm">{xheat()}</div><p class="small muted" style="margin:6px 0 0">颜色越深＝本站为该主日列出的对照越多（比利时信条条数 / 多特信经段落 / 威斯敏斯特问数）；点击格子进入主日。</p></div>')
_qr=''.join(f'<tr><td><a href="ld/{n:02d}.html">{LDI[n]} {n}</a></td><td><span class="chip {part(n)[0]}" style="font-size:11px">{part(n)[1]}</span> {esc(E7[n]["q"])}</td>'+''.join(f'<td class="small">{esc(E7[n]["ch"][i][1])}</td>' for i in range(3))+'</tr>' for n in range(1,53))
lds+=sec('qchain','❓','52 个问题 · 圣约链一览',hh(2,'qc-how','🧬','怎么读这张表')+hh(3,'qc-cols','📑','五栏：主日 · 问题 · 应许 · 成全 · 今天')+f'<p class="muted small">每个主日回答一个问题；右边三栏是该主日“圣约链”的经文：📜 旧约应许 → ✝️ 在基督里成全 → ⛪ 今天的教会与我。</p><div class="tbl qct"><table><thead><tr><th>主日</th><th>本主日回答的问题</th><th>📜 应许</th><th>✝️ 成全</th><th>⛪ 今天</th></tr></thead><tbody>{_qr}</tbody></table></div>')
lds+=sec('table','📊','总表：结构与信条对照',f'<div class="tbl"><table><thead><tr><th>主日</th><th>问答</th><th>部分</th><th>子目</th><th>比利时信条</th><th>多特</th><th>WSC</th></tr></thead><tbody>{rows}</tbody></table></div>')
lds+=guide_sec
note_src('本页「圣约链」三栏为本站学习笔记，用以帮助记忆与对照圣经，并非要理问答原文的结构。本页「52 主日交互式思维导图与救赎动态流程图」参考整理自个人知识库《全年【海德堡问答】之「思维导图」全文上线 / 更新版》（主日—主题—要点—概况脉络），并结合本站 52 主日结构重制为原生交互矢量图。')
page('analysis.html','52 主日分析',lds,'海德堡要理问答 52 主日分析 · 精华、结构、思维导图与对照总表')
print('pages part1 done')

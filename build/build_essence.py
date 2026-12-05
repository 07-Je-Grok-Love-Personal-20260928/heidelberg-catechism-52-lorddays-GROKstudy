# v12.1 · essence-only study modules: one confession, one covenant, one ordo, means of grace
from common import *

def svg_3fu():
    return '''<svg class="diag-3fu" viewBox="0 0 640 340" role="img" aria-label="三项联合信条如何成为一项认信">
  <defs>
    <linearGradient id="gHC" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="var(--deliv)" stop-opacity=".95"/><stop offset="1" stop-color="var(--intro)" stop-opacity=".9"/></linearGradient>
    <linearGradient id="gBC" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="var(--grat)" stop-opacity=".95"/><stop offset="1" stop-color="var(--teal)" stop-opacity=".9"/></linearGradient>
    <linearGradient id="gCD" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--gold)" stop-opacity=".95"/><stop offset="1" stop-color="var(--hard)" stop-opacity=".9"/></linearGradient>
  </defs>
  <circle class="orb a" cx="320" cy="118" r="92" fill="url(#gHC)" opacity=".88"/>
  <circle class="orb b" cx="230" cy="230" r="92" fill="url(#gBC)" opacity=".88"/>
  <circle class="orb c" cx="410" cy="230" r="92" fill="url(#gCD)" opacity=".88"/>
  <text x="320" y="112" text-anchor="middle" fill="var(--ink)" font-size="18" font-weight="700">海德堡要理问答</text>
  <text x="320" y="134" text-anchor="middle" fill="var(--ink)" font-size="12">教导与安慰 · 问答</text>
  <text x="230" y="224" text-anchor="middle" fill="var(--ink)" font-size="18" font-weight="700">比利时信条</text>
  <text x="230" y="246" text-anchor="middle" fill="var(--ink)" font-size="12">公开告白 · 条款</text>
  <text x="410" y="224" text-anchor="middle" fill="var(--ink)" font-size="18" font-weight="700">多特信经</text>
  <text x="410" y="246" text-anchor="middle" fill="var(--ink)" font-size="12">保卫恩典 · 决议</text>
  <text x="320" y="200" text-anchor="middle" fill="var(--fg)" font-size="15" font-weight="800">一项认信</text>
</svg>'''

def svg_ordo():
    steps=[('拣选','弗1:4','--intro'),('有效恩召','罗8:30','--deliv'),('信心','来11:1','--gold'),('称义','罗3:24','--grat'),('成圣','罗6:22','--teal'),('坚忍','腓1:6','--hard'),('得荣耀','罗8:30','--key')]
    w,h,gap=88,54,8
    total=len(steps)*w+(len(steps)-1)*gap
    x0=(920-total)//2
    o=[f'<svg class="diag-ordo" viewBox="0 0 920 150" role="img" aria-label="救恩次序示意" style="width:100%;height:auto">']
    o.append(f'<path class="ordo-line" d="M{x0+w/2:.0f} 48 H{x0+total-w/2:.0f}" fill="none" stroke="var(--bd)" stroke-width="3"/>')
    o.append(f'<circle class="ordo-dot" r="7" cx="{x0+w/2:.0f}" cy="48"/>')
    for i,(n,ref,c) in enumerate(steps):
        x=x0+i*(w+gap)
        o.append(f'<g class="ordo-step" style="--d:{i*.12}s;--c:var({c})"><rect x="{x}" y="18" width="{w-2}" height="{h}" rx="14" fill="var(--card)" stroke="var({c})" stroke-width="2"/>')
        o.append(f'<text x="{x+w/2-1:.0f}" y="42" text-anchor="middle" font-size="16" font-weight="700" fill="var({c})">{n}</text>')
        o.append(f'<text x="{x+w/2-1:.0f}" y="60" text-anchor="middle" font-size="11" fill="var(--muted)">{ref}</text></g>')
    o.append('</svg>')
    return ''.join(o)

def film():
    frames=[
        ('🔑','唯一的安慰','或生或死，我属于信实的救主耶稣基督。不是自我鼓励，是客观的归属。','主日 1 · 第1问'),
        ('🪞','必须知道三件事','罪有多深，如何得救，如何感谢。镜子、救主、生活——次序不能颠倒。','主日 1 · 第2问'),
        ('💚','真信心','真信心是确知与确信：圣灵藉福音在心里做成，不是人的贡献。','主日 7 · 第21问'),
        ('⚖️','只因基督称义','在上帝面前被称为义，只因基督的完全补偿，不是因我里面的善。','主日 23 · 第60问'),
        ('🌿','感恩是果子','好行为不出自赚取，而出自已经被买赎的心。十诫与祷告是感谢的道路。','主日 32 · 第86问'),
    ]
    body=''.join(f'<figure class="film-fr{" on" if i==0 else ""}" data-i="{i}"><span class="film-ico">{ico}</span><p class="film-title">{t}</p><p>{esc(p)}</p><small>{s}</small></figure>' for i,(ico,t,p,s) in enumerate(frames))
    dots=''.join(f'<button type="button" class="film-dot{" on" if i==0 else ""}" data-i="{i}" aria-label="第{i+1}幕"></button>' for i in range(len(frames)))
    return f'<div class="film" data-film aria-label="唯一的安慰：五幕讲解"><div class="film-stage">{body}</div><div class="film-ctrl"><button type="button" class="film-play" aria-label="播放或暂停">▶</button><div class="film-dots">{dots}</div><span class="film-cap">自动循环 · 点按切幕</span></div></div>'

def mermaid_law():
    return '''<div class="mermaid">flowchart LR
  A[律法如镜子<br/>主日2–4] --> B[基督成全律法<br/>主日5–23]
  B --> C[律法为感恩准则<br/>主日32–44]
  D[律法也约束外在罪恶] -.-> A
  C --> E[祷告是感恩的一部分<br/>主日45–52]
  style A fill:#fb718533,stroke:#fb7185
  style B fill:#60a5fa33,stroke:#60a5fa
  style C fill:#34d39933,stroke:#34d399
  style E fill:#fbbf2433,stroke:#fbbf24
  style D fill:#2dd4bf22,stroke:#2dd4bf
</div>'''

def mermaid_means():
    return '''<div class="mermaid">flowchart TD
  S[圣灵] --> W[圣道：讲福音]
  S --> C[圣礼：洗礼与圣餐]
  W --> F[信心在心里被做成]
  C --> F
  F --> U[与基督联合：称义与新生命]
  style S fill:#a78bfa33,stroke:#a78bfa
  style W fill:#60a5fa33,stroke:#60a5fa
  style C fill:#34d39933,stroke:#34d399
  style F fill:#fbbf2433,stroke:#fbbf24
  style U fill:#fb718533,stroke:#fb7185
</div>'''

def mermaid_cov():
    return '''<div class="mermaid">flowchart TB
  D[三一上帝永恒的预旨] --> P[堕落中的人类]
  D --> C[恩典之约在基督里]
  C --> A[向堕落的世界发出应许<br/>女人的后裔]
  A --> T[诸时代的施行：族长 · 西奈 · 大卫]
  T --> N[新约：中保亲自成全]
  N --> K[圣灵用圣道与圣礼施行]
  style D fill:#a78bfa33,stroke:#a78bfa
  style C fill:#60a5fa33,stroke:#60a5fa
  style N fill:#fbbf2433,stroke:#fbbf24
  style K fill:#34d39933,stroke:#34d399
</div>'''

def build():
    hero='''<section class="hero reveal"><div class="tags"><span class="chip i">💎 本质核心</span><span class="chip d">欧陆改革宗 · 三项联合信条</span><span class="chip g">圣经神学 · 圣约神学</span></div>
<h1>一项认信 · 一条圣约 · 一种救恩</h1>
<p class="lead">不增加枝节，只把要理问答已经说清的事说透：教会公开认什么，圣经的故事怎样走完，圣灵怎样把基督施行在人身上。</p>
<div class="btns" style="margin-top:16px"><a class="btn pri" href="#film">🎬 五幕记住安慰</a><a class="btn" href="maps-creeds.html#m-creeds">⛪ 信经地理</a><a class="btn" href="geo-covenant.html#m-cov">📜 圣约之路</a><a class="btn" href="maps-netherland.html#m-belgic">🛡️ 比利时信条之路</a></div></section>'''

    body=hero
    body+=sec('film','🎬','一、三十秒记住：唯一的安慰（五幕讲解）',
        callout('core','核心','先记住这一条：安慰的根据是<span class="mk-k">我属于基督</span>，不是我属于自己的感觉。下面五幕按要理问答自己的次序推进，不另起炉灶。')
        +film()
        +'<p class="small muted">经文可点，查看和合本修订版：第1–2问的结构，对应（罗14:7-9）；真信心，（来11:1）（弗2:8）；称义，（罗3:24-26）；感恩，（罗12:1）。</p>')

    body+=sec('one','🏛️','二、三项联合信条如何是一项认信',
        hh(2,'one-why','🎯','为什么是三份，却是一项')
        +'<div class="grid g2"><div class="card reveal mm">'+svg_3fu()+'<p class="small muted" style="margin:8px 0 0">三圈交叠处才是「我们认」：不是三套彼此竞争的信仰。</p></div>'
        +'<div class="card reveal">'+hh(3,'one-div','🗂️','各自的职分')
        +'''<ul class="clean">
<li>🛡️ <b>比利时信条</b>：教会向世界公开「我们信」——条款式告白，写于逼迫之下，见 <a href="maps-netherland.html#m-belgic">比利时信条之路</a>。</li>
<li>📖 <b>海德堡要理问答</b>：教会向会友教导并安慰——52 主日问答，使人能背、能讲、能活。</li>
<li>🌷 <b>多特信经</b>：教会在争议中保卫恩典——针对阿民念派五项抗辩，守住拣选、代赎、恩典与坚忍。</li>
</ul>
<p>三大普世信经（使徒、尼西亚、亚他那修）是这三项的大公根基。主日 7–8 直接以使徒信经为真信心的内容；三一与「真神真人」与尼西亚、亚他那修所守的是同一信仰。地理见 <a href="maps-creeds.html#m-creeds">普世信经地理</a>。</p>
<p class="small muted">长老会传统以威斯敏斯特准则为认信文本，与三项联合信条同源、文件不同。对照有益，替代无益。</p></div></div>'''
        +hh(3,'one-view','🔭','三个角度看同一项认信')
        +'''<div class="grid g3">
<div class="card pan why reveal"><h3>📜 圣经的角度</h3><p>认信必须能被经文审问。（徒17:11）（提后3:16-17）要理问答几乎每一问都挂着经文，不是用经文装饰教义。</p></div>
<div class="card pan core reveal"><h3>⛪ 教会的角度</h3><p>认信是公开的、可追问的准则，不是私见。比利时信条与多特信经尤其显明：信仰在会众和会议里被承认。</p></div>
<div class="card pan cov reveal"><h3>💚 牧养的角度</h3><p>要理问答把同一信仰写成「我的安慰」。教义若不进入生死，就还没有被学会。</p></div></div>''')

    body+=sec('bt','📖','三、圣经神学：大故事怎样进到第1问',
        hh(2,'bt-line','🧵','创造 — 堕落 — 应许 — 成全 — 完成')
        +'''<div class="card reveal"><ol class="core">
<li><b>创造</b>：人被造为上帝的形像，本该在生命中与他相交。（创1:26-28）主日 3、9–10。</li>
<li><b>堕落</b>：亚当为全人类的代表背逆，罪与愁苦临到众人。（罗5:12）（罗3:23）主日 2–4。</li>
<li><b>应许</b>：恩典从「女人的后裔」说起，经族长、出埃及、大卫，指向一位中保。（创3:15）（撒下7:12-16）</li>
<li><b>成全</b>：耶稣基督，真神真人，一次献上自己。（加4:4-5）（来9:26）主日 5–19。</li>
<li><b>施行与完成</b>：圣灵用福音招聚教会，直到身体复活与新天新地。（徒2:39）（罗8:23）（启21:3）主日 20–22、52。</li>
</ol><p>要理问答的「罪—恩—谢」不是另一套故事，而是把这条故事线变成一个人或生或死的问题：我在何处、靠谁、怎样活。</p>
<p>把地点钉在地上，见 <a href="geo-covenant.html#m-cov">圣约之路</a>：吾珥、西奈、锡安、巴比伦、伯利恒。</p></div>''')

    body+=sec('covt','📜','四、圣约神学：一约，多施行，一位中保',
        hh(2,'cov-flow','🔗','欧陆改革宗的核心结构')
        +'<div class="grid g2"><div class="card reveal mm">'+mermaid_cov()+'</div>'
        +'''<div class="card reveal">'''+hh(3,'cov-ess','💎','必须抓住的五句话')
        +'''<ol class="core">
<li>恩典之约的本质是：上帝作他子民的神，他们作他的子民。（创17:7）（耶31:33）</li>
<li>这约在基督里立稳，也只在基督里成全。（加3:16）（路22:20）</li>
<li>诸时代的安排不同（族长、西奈、大卫、新约），约的本质不改。</li>
<li>记号跟着约走：割礼与逾越节指向洗礼与圣餐。（罗4:11）（林前10:1-4）（西2:11-12）</li>
<li>婴孩也在这约里被对待，因此可受洗——这是要理问答第74问的根据，不是后来的附加。（徒2:39）</li>
</ol></div></div>'''
        +callout('hook','要理问答怎样讲约','正文不以「行为之约 / 恩典之约」为纲，而以罪—恩—谢为纲。乌尔西努在讲解中使用「自然之约 / 恩典之约」的区分，与后来的改革宗经院讨论相连。长老会《威斯敏斯特信仰告白》把「行为之约 / 恩典之约」写进认信文本。对照有益；不可把威敏的章节结构读成海德堡原文的骨架。')
        +hh(3,'cov-ang','🔭','三个视角')
        +'''<div class="grid g3">
<div class="card reveal"><h3>📖 圣经神学</h3><p>约是故事的脊梁：应许、救赎、律法、君王、新约，一节扣一节。</p></div>
<div class="card reveal"><h3>📘 教理</h3><p>约解释圣礼与婴孩受洗，也解释为何十诫从「我领你出来」开始（主日34）。</p></div>
<div class="card reveal"><h3>🕊️ 牧养</h3><p>约的安慰是：上帝先作我们的神，然后我们才学习作他的子民。秩序不可颠倒。</p></div></div>''')

    body+=sec('ordo','🌱','五、救恩次序：圣灵怎样把基督给我们',
        hh(2,'ordo-chart','➡️','不是人往上爬的梯子，是基督被施行的次序')
        +'<div class="card reveal mm">'+svg_ordo()+'<p class="small muted">（罗8:30）把呼召、称义、得荣耀串在同一根线上；（弗1:4）把起点放在创立世界以前。多特信经所保卫的，正是这条线不被「人的意志先走一步」打断。</p></div>'
        +'''<div class="grid g2">
<div class="card pan core reveal">'''+hh(3,'ordo-hc','📖','要理问答的牧养次序')
        +'''<p>要理问答先给安慰（第1问），再问必须知道的三件事（第2问），再定义真信心（第21问），再讲称义（第60问），再讲感恩中的新生活（第86问）。这是牧养的次序：人先被安置在基督里，才被呼召去活。</p>
<p>信心不是人献给上帝的贡献，而是圣灵藉福音做成的。（弗2:8-9）（罗10:17）主日 7、25。</p></div>
<div class="card pan why reveal">'''+hh(3,'ordo-cd','🌷','多特的保卫')
        +'''<p>第一项：拣选是恩典，不是预见的信心。（弗1:4-5）<br>
第三、四项：败坏是深的，重生是上帝的作为。（约3:5）（弗2:1）<br>
第二项：基督的十字架有效地成就救赎。<br>
第五项：真信徒被保守，不是靠自己抓住。（约10:28-29）（腓1:6）</p>
<p>把多特读成与要理问答不同的宗教，就是把「保卫」从「教导」里拆走。二者说的是同一份恩典。</p></div></div>''')

    body+=sec('law','⚖️','六、律法的三重功用：镜子、约束、准则',
        hh(2,'law-flow','🔁','先被律法打倒，才被福音扶起，再回到律法去生活')
        +'<div class="card reveal mm">'+mermaid_law()+'</div>'
        +'''<div class="grid g3">
<div class="card pan err reveal"><h3>🪞 第一：镜子</h3><p>主日 2–4。律法显出我的罪与愁苦，把我赶到基督那里。（罗3:20）（罗7:7）</p></div>
<div class="card pan why reveal"><h3>🧱 第二：约束</h3><p>律法也限制外在的罪恶，维护地上的秩序。这不是称义的根据，却是上帝对世界的护理。</p></div>
<div class="card pan core reveal"><h3>🌿 第三：准则</h3><p>主日 32–44。已经被买赎的人，在感恩中以十诫为生活的规范。（罗12:1-2）（约14:15）</p></div></div>'''
        +callout('trap','易错','把第三功用当成「再用律法赚取或保持救恩」。第86、91问已经堵住这条路：好行为是果子，不是根。'))

    body+=sec('means','🕊️','七、蒙恩管道：圣道与圣礼',
        hh(2,'means-flow','🚰','信心从哪里来')
        +'<div class="grid g2"><div class="card reveal mm">'+mermaid_means()+'</div>'
        +'''<div class="card reveal">'''+hh(3,'means-65','🔑','第65问的逻辑')
        +'''<p>真信心从圣灵而来；圣灵藉着福音的宣讲在我们心里做成信心，又用圣礼证实。（罗10:14-17）（太28:19）（林前11:23-26）</p>
<ul class="clean">
<li>📢 <b>圣道</b>是上帝用来造出信心的工具，不是人的宗教演讲。</li>
<li>💧 <b>洗礼</b>把人明显纳入基督与教会，印证赦罪与更新。（罗6:3-4）（多3:5）</li>
<li>🍞 <b>圣餐</b>把已受洗的信徒反复指向被钉与复活的基督，喂养信心。（林前10:16）</li>
</ul>
<p>没有这些管道，人不必另寻内在的启示；有这些管道，人不可轻看聚会中的讲道与饼杯。</p></div></div>''')

    body+=sec('memo','🧠','八、带走的记忆骨架',
        '''<div class="card reveal"><p class="mn">一项认信（3FU + 三大信经）· 一条圣约（一约多施行）· 一种救恩（圣灵施行基督）· 两条管道（圣道与圣礼）· 三重律法（镜子、约束、准则）</p>
<ol class="core ess-check" style="margin-top:14px">
<li>我是否属于我的信实救主耶稣基督？（主日1 · 第1问）</li>
<li>这安慰是否来自圣灵藉圣道与圣礼把基督施行给我？（主日25 · 第65问）</li>
<li>我是否把感恩的好行为当成了赚取或保持救恩的根？（主日32 · 第86问）——要理问答说：好行为是果子，不是根。</li>
</ol>
<div class="grid g3" style="margin-top:12px">
<a class="card lift" href="texts/index.html"><h3>📜 回原文</h3><p class="muted">一字不差的三项联合信条与三大信经</p></a>
<a class="card lift" href="compare.html"><h3>⚖️ 去对照</h3><p class="muted">三份文件如何咬合，而非互相替代</p></a>
<a class="card lift" href="ld/01.html"><h3>📅 从主日1再读</h3><p class="muted">把骨架带回问答里验证</p></a>
</div></div>''')

    note_src('本页为欧陆改革宗学习提纲，不取代信条原文。凡涉及海德堡要理问答、比利时信条、多特信经与三大普世信经的表述，均以 ccifellowship.org《中国改革宗敬拜手册》原文为准；本页不改写官方文本，只作结构与记忆上的整理。圣约与救恩次序的讲解吸收乌尔西努讲解传统，并与威斯敏斯特准则作对照、不加替代。地图与地点见本站「普世信经地理」「比利时信条之路」「圣约之路」。')
    page('essence.html','本质核心：认信、圣约与救恩',body,'欧陆改革宗本质核心：三项联合信条如何是一项认信，圣约神学与救恩次序，律法功用与蒙恩管道')
    print('essence page done')

if __name__=='__main__':
    build()

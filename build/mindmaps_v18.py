"""v18: Native interactive & animated SVG mind maps & flowcharts synthesized from Yinxiang notes 07b12/07b13 (Heidelberg 52 LDs) and 09b15/09b16/09b17 (WSC 107 Qs)."""
from common import D, N, LDI, GROUPS, part, qrange, qnum, esc

# Accurate 31-module WSC hierarchy extracted from 09b15 / 09b16 / 09b17
WSC_MODULES = [
    # Part 1: 当信的真理 (第1–38问, 12 modules)
    ('belief', '1–3问', '引言：目的与准则', '第1问人生主要目的（荣耀神、以祂为乐直到永远）→ 第2问唯一准则（新旧约圣经）→ 第3问两大教导（当信的真理 + 当尽的本分）', 'var(--intro)'),
    ('belief', '4–6问', '神是怎样的神', '第4问神的属性（灵、无限、永恒、不变、智慧、权能、圣洁、公义、良善、诚实）→ 第5问独一真神 → 第6问三位一体（父、子、圣灵）', 'var(--intro)'),
    ('belief', '7–8问', '神的旨意', '第7问神永恒的预旨（按己意预定万事，为彰显荣耀）→ 第8问执行预旨的两大作为：创造与护理', 'var(--deliv)'),
    ('belief', '9–10问', '神的创造', '第9问六日从无造有、甚好 → 第10问照神形像造人（知识、公义、圣洁，管理受造物）', 'var(--deliv)'),
    ('belief', '11–12问', '神的护理', '第11问最圣洁、智慧、大能地托住并管理万有 → 第12问生命之约（行为之约：完全顺服则得生命，违背则死）', 'var(--deliv)'),
    ('belief', '13–15问', '人的堕落', '第13问始祖任意滥用自由背约 → 第14问罪是不遵行或违背神的律法 → 第15问吃禁果成为堕落之罪', 'var(--misery)'),
    ('belief', '16–19问', '人堕落的后果', '第16问全人类在亚当里一同堕落 → 第17–18问原罪与本罪（失去原义、本性全坏）→ 第19问失去与神相交、落在忿怒咒诅与死亡中', 'var(--misery)'),
    ('belief', '20–22问', '神的救恩', '第20问神凭美意拣选并立恩典之约 → 第21问唯一救赎主主耶稣基督（神永恒之子成为真人，二性一位）→ 第22问圣灵感孕童女所生无罪', 'var(--deliv)'),
    ('belief', '23–28问', '基督拯救的工作', '第23–26问三重职分（先知启示旨意 · 祭司献己代赎并代求 · 君王征服保护并掌权）→ 第27问降卑（降生·受苦·受死·埋葬）→ 第28问升高（复活·升天·坐右·再来）', 'var(--gold)'),
    ('belief', '29–31问', '圣灵拯救的工作', '第29–30问圣灵借生发信心使我们与基督联合，施行救赎 → 第31问有效恩召（光照悟性、更新意志、甘心接受基督）', 'var(--deliv)'),
    ('belief', '32–36问', '救恩在今生带来的益处', '第33问称义（白白赦罪、归算基督之义、唯独因信）· 第34问收养（收纳为神儿女）· 第35问成圣（更新全人、向罪死向义活）· 第36问确据、平安、喜乐、恩典长进与坚忍', 'var(--grat)'),
    ('belief', '37–38问', '救恩带来死后的益处', '第37问死时灵魂完全圣洁立刻与主同在，身体安息坟墓 → 第38问复活时荣光中公开得承认并永远享福', 'var(--gold)'),
    # Part 2: 当尽的本分与蒙恩之道 (第39–107问, 19 modules)
    ('duty', '39–44问', '人当尽的本分与十诫总纲', '第39问顺服神启示的旨意 → 第40–41问道德律总括于十诫 → 第42问爱神爱人总纲 → 第43–44问十诫序言（救赎主先救赎后颁律）', 'var(--grat)'),
    ('duty', '45–48问', '律法第一条（唯独真神）', '认识并承认独一真神，专心敬拜荣耀祂；禁止不信、假神与夺取神荣耀', 'var(--grat)'),
    ('duty', '49–52问', '律法第二条（纯正敬拜）', '按神所命定的方式领受、遵行并保守敬拜与蒙恩典章；禁止雕刻偶像与人意敬拜', 'var(--grat)'),
    ('duty', '53–56问', '律法第三条（尊神圣名）', '圣洁敬畏地使用神的名号、属性、圣言与作为；禁止亵渎与妄称', 'var(--grat)'),
    ('duty', '57–62问', '律法第四条（守安息日）', '七日守一日为圣（基督复活后为主日），专心公私敬拜，除必要与怜悯之工外歇息世务', 'var(--grat)'),
    ('duty', '63–66问', '律法第五条（孝敬父母）', '按各人位分（上、下、平辈）尽当尽之敬重与本分；附带长寿蒙福应许', 'var(--grat)'),
    ('duty', '67–69问', '律法第六条（不可杀人）', '合法竭力保全自己与邻舍生命；禁止一切非法夺命与导向杀害的仇恨', 'var(--grat)'),
    ('duty', '70–72问', '律法第七条（不可奸淫）', '在心思、言语、行为上保守自己与邻舍的贞洁；禁止一切不洁的意念言行', 'var(--grat)'),
    ('duty', '73–75问', '律法第八条（不可偷盗）', '合法增进并保护自己与邻舍的财物产业；禁止一切不义损人利己', 'var(--grat)'),
    ('duty', '76–78问', '律法第九条（不可作假见证）', '维护并促进真理以及自己与邻舍的好名声；禁止一切有害真理与诽谤之言', 'var(--grat)'),
    ('duty', '79–81问', '律法第十条（不可贪恋）', '对神所赐的境遇完全知足，以爱心待邻舍及其所有；禁止嫉妒与不满', 'var(--grat)'),
    ('duty', '82–84问', '犯罪违背律法的刑罚', '第82问堕落后无人能完全守律 → 第83问诸罪轻重有别 → 第84问每一罪在今生来世都配得神的忿怒与咒诅', 'var(--misery)'),
    ('duty', '85–88问', '得救的方法与外在蒙恩之道', '第85问逃避神怒：信靠耶稣基督、悔改得生、殷勤使用外在蒙恩之道 → 第86问得救信心 · 第87问得生悔改 · 第88问圣言、圣礼与祷告', 'var(--deliv)'),
    ('duty', '89–90问', '圣经是得救的工具', '第89问圣灵使读经听道（尤重讲道）使罪人知罪归正、信徒在圣洁安慰中得建立 → 第90问预备、祈祷、存信领受、谨记遵行', 'var(--deliv)'),
    ('duty', '91–93问', '圣礼是蒙恩之道', '第91问圣礼生效非靠自身或施礼者，乃靠基督赐福与圣灵在信徒心中运行 → 第92问有形记号印证基督与新约福益 → 第93问新约二礼：洗礼与圣餐', 'var(--teal)'),
    ('duty', '94–95问', '洗礼', '第94问奉三一神之名用水施洗，记号并印证与基督联合、领受恩约福益、归属主 → 第95问施与认信者及信徒婴孩', 'var(--teal)'),
    ('duty', '96–97问', '圣餐', '第96问按主设立领受饼与酒，信徒凭信心（非肉身）有分于基督体血得灵命喂养 → 第97问领受前省察知识、信心、悔改、爱心与新顺服', 'var(--teal)'),
    ('duty', '98–99问', '祷告是蒙恩之道', '第98问奉基督名向神倾心祈求合神旨意之事，承认罪过、感恩领受怜悯 → 第99问圣经全书指引祷告，主祷文为特别典范', 'var(--intro)'),
    ('duty', '100–107问', '主祷文（序言·六祈求·结语）', '序言（我们在天上的父）→ 前三祈求（尊名·降国·行旨）→ 后三祈求（日用饮食·免债·免试探救离凶恶）→ 结语（国度权柄荣耀与阿们）', 'var(--intro)'),
]


def hc_interactive_mindmap():
    """Interactive + animated native SVG flowchart + expandable 52-Lord's-Day mind-map tree for analysis.html."""
    # Animated Bezier overview flowchart SVG (theme-adaptive CSS vars, zero hardcoded dark/light clashes)
    flow_svg = '''<div class="mmv-flow-wrap">
<svg class="mmv-svg" viewBox="0 0 920 260" role="img" aria-label="海德堡要理问答五十二主日救赎结构动态流程图">
  <defs>
    <marker id="mmvArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M1 1.5 L8.5 5 L1 8.5 Z" class="mmv-arr"/>
    </marker>
  </defs>
  <!-- Animated curved Bezier connectors -->
  <path class="mmv-edge e-i" d="M196 130 C238 130, 240 52, 286 52" marker-end="url(#mmvArr)"/>
  <path class="mmv-edge e-d" d="M196 130 C238 130, 240 130, 286 130" marker-end="url(#mmvArr)"/>
  <path class="mmv-edge e-g" d="M196 130 C238 130, 240 208, 286 208" marker-end="url(#mmvArr)"/>
  <path class="mmv-edge e-m" d="M510 52 C552 52, 558 52, 600 52" marker-end="url(#mmvArr)"/>
  <path class="mmv-edge e-d" d="M510 130 C552 130, 558 130, 600 130" marker-end="url(#mmvArr)"/>
  <path class="mmv-edge e-g" d="M510 208 C552 208, 558 208, 600 208" marker-end="url(#mmvArr)"/>

  <!-- Root node -->
  <g class="mmv-nd nd-root" data-mm-jump="i" tabindex="0" role="button">
    <rect x="16" y="84" width="180" height="92" rx="16"/>
    <text x="106" y="114" class="t1">✝️ 唯一的安慰</text>
    <text x="106" y="136" class="t2">主日 1 · 第 1–2 问</text>
    <text x="106" y="156" class="t3">属主 · 得赎 · 保守 · 乐活</text>
  </g>
  <!-- Middle 3 Parts -->
  <g class="mmv-nd nd-m" data-mm-jump="m" tabindex="0" role="button">
    <rect x="288" y="18" width="222" height="68" rx="14"/>
    <text x="399" y="45" class="t1">💔 第一部：罪与愁苦</text>
    <text x="399" y="67" class="t2">主日 2–4 · 第 3–11 问（3 主日）</text>
  </g>
  <g class="mmv-nd nd-d" data-mm-jump="d" tabindex="0" role="button">
    <rect x="288" y="96" width="222" height="68" rx="14"/>
    <text x="399" y="123" class="t1">✝️ 第二部：人的得救</text>
    <text x="399" y="145" class="t2">主日 5–31 · 第 12–85 问（27 主日）</text>
  </g>
  <g class="mmv-nd nd-g" data-mm-jump="g" tabindex="0" role="button">
    <rect x="288" y="174" width="222" height="68" rx="14"/>
    <text x="399" y="201" class="t1">🌿 第三部：感恩回应</text>
    <text x="399" y="223" class="t2">主日 32–52 · 第 86–129 问（21 主日）</text>
  </g>
  <!-- Right key pillars -->
  <g class="mmv-nd nd-m" data-mm-jump="m" tabindex="0" role="button">
    <rect x="602" y="18" width="302" height="68" rx="14"/>
    <text x="753" y="45" class="t1">🪞 律法照罪 · 堕落败坏 · 公义必罚</text>
    <text x="753" y="67" class="t2">爱神爱人却恨 → 亚当背约 → 必须补赎</text>
  </g>
  <g class="mmv-nd nd-d" data-mm-jump="d" tabindex="0" role="button">
    <rect x="602" y="96" width="302" height="68" rx="14"/>
    <text x="753" y="123" class="t1">🔑 中保 · 三一 · 称义 · 圣礼 · 钥匙</text>
    <text x="753" y="145" class="t2">真神真人 → 使徒信经 → 唯独因信 → 洗礼圣餐</text>
  </g>
  <g class="mmv-nd nd-g" data-mm-jump="g" tabindex="0" role="button">
    <rect x="602" y="174" width="302" height="68" rx="14"/>
    <text x="753" y="201" class="t1">🪨 归正 · 十诫（34–44）· 主祷文（45–52）</text>
    <text x="753" y="223" class="t2">治死旧人活出新人 → 感恩准则 → 祈求赞美</text>
  </g>
</svg>
</div>'''

    # Build 17 interactive expandable sub-branches covering ALL 52 Lord's Days (linking directly to ld/01.html..ld/52.html)
    branches = []
    for pcode, pnm, s_, e_, gtitle in GROUPS:
        c = part(s_)[2]
        ld_nodes = []
        for n in range(s_, e_ + 1):
            ld = D['hc'][n - 1]
            a, b = qrange(ld)
            qr = f'第{a}–{b}问' if a != b else f'第{a}问'
            # Core points from N[n]['core'] (concise mind-map twigs)
            twigs = ''.join(f'<span>{esc(x)}</span>' for x in N[n]['core'][:3])
            ld_nodes.append(
                f'<div class="mmv-leaf" style="--c:{c}">'
                f'<div class="mmv-lf-hd"><a href="ld/{n:02d}.html">{LDI[n]} <b>主日 {n} · {esc(N[n]["t"])}</b></a><span class="mmv-qr">{qr}</span></div>'
                f'<div class="mmv-lf-k">{esc(N[n]["k"])}</div>'
                f'<div class="mmv-twigs">{twigs}</div>'
                f'</div>'
            )
        rng_lbl = f'主日 {s_}–{e_}' if s_ != e_ else f'主日 {s_}'
        open_attr = ' open' if s_ <= 2 else ''
        branches.append(
            f'<details class="mmv-br" data-mmp="{pcode}" style="--c:{c}"{open_attr}>'
            f'<summary><span class="mmv-br-t">{esc(gtitle)}</span><span class="mmv-br-m">{esc(pnm)} · {rng_lbl}</span></summary>'
            f'<div class="mmv-leaves">{"".join(ld_nodes)}</div>'
            f'</details>'
        )

    tabs = (
        '<div class="mmv-bar" data-mm-tabs="hc">'
        '<div class="mmv-tabs" role="tablist">'
        '<button type="button" class="on" data-mmf="all">全部 52 主日</button>'
        '<button type="button" data-mmf="i">💜 引言 (1)</button>'
        '<button type="button" data-mmf="m">💔 罪与愁苦 (2–4)</button>'
        '<button type="button" data-mmf="d">✝️ 得救 (5–31)</button>'
        '<button type="button" data-mmf="g">🌿 感恩 (32–52)</button>'
        '</div>'
        '<div class="mmv-acts">'
        '<button type="button" class="mmv-act" data-mm-exp="1">展开当前分支</button>'
        '<button type="button" class="mmv-act" data-mm-exp="0">收起全部</button>'
        '</div></div>'
    )
    return f'<div class="mmv-box reveal" id="hc-mindmap" data-mm-root="hc">{flow_svg}{tabs}<div class="mmv-tree">{"".join(branches)}</div></div>'


def wsc_interactive_mindmap():
    """Interactive + animated native SVG flowchart + 31-module expandable mind-map tree for compare.html."""
    flow_svg = '''<div class="mmv-flow-wrap">
<svg class="mmv-svg" viewBox="0 0 920 245" role="img" aria-label="威斯敏斯德小要理问答107问信仰与本分动态流程图">
  <defs>
    <marker id="mmvArrW" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M1 1.5 L8.5 5 L1 8.5 Z" class="mmv-arr"/>
    </marker>
  </defs>
  <path class="mmv-edge e-i" d="M214 122 C250 122, 256 62, 294 62" marker-end="url(#mmvArrW)"/>
  <path class="mmv-edge e-g" d="M214 122 C250 122, 256 182, 294 182" marker-end="url(#mmvArrW)"/>
  <path class="mmv-edge e-d" d="M532 62 C572 62, 578 62, 616 62" marker-end="url(#mmvArrW)"/>
  <path class="mmv-edge e-g" d="M532 182 C572 182, 578 182, 616 182" marker-end="url(#mmvArrW)"/>

  <g class="mmv-nd nd-root" data-mm-jump="all" tabindex="0" role="button">
    <rect x="16" y="70" width="198" height="104" rx="16"/>
    <text x="115" y="102" class="t1">👑 荣耀神 · 以祂为乐</text>
    <text x="115" y="125" class="t2">引言 · 第 1–3 问</text>
    <text x="115" y="147" class="t3">唯一准则：新旧约圣经</text>
  </g>
  <g class="mmv-nd nd-d" data-mm-jump="belief" tabindex="0" role="button">
    <rect x="296" y="20" width="236" height="84" rx="14"/>
    <text x="414" y="52" class="t1">✝️ 第一部：当信的真理</text>
    <text x="414" y="76" class="t2">第 4–38 问（12 组导图）</text>
  </g>
  <g class="mmv-nd nd-g" data-mm-jump="duty" tabindex="0" role="button">
    <rect x="296" y="140" width="236" height="84" rx="14"/>
    <text x="414" y="172" class="t1">🌿 第二部：当尽的本分</text>
    <text x="414" y="196" class="t2">第 39–107 问（19 组导图）</text>
  </g>
  <g class="mmv-nd nd-d" data-mm-jump="belief" tabindex="0" role="button">
    <rect x="618" y="20" width="286" height="84" rx="14"/>
    <text x="761" y="50" class="t1">神论 · 预旨 · 创造护理 · 堕落</text>
    <text x="761" y="74" class="t2">基督三重职分 · 圣灵恩召 · 今生与死后益处</text>
  </g>
  <g class="mmv-nd nd-g" data-mm-jump="duty" tabindex="0" role="button">
    <rect x="618" y="140" width="286" height="84" rx="14"/>
    <text x="761" y="170" class="t1">十诫（45–81）· 刑罚 · 悔改信心</text>
    <text x="761" y="194" class="t2">蒙恩之道：圣言 · 洗礼圣餐 · 主祷文</text>
  </g>
</svg>
</div>'''

    # Group the 31 WSC modules into 5 clean expandable macro-branches
    wsc_groups = [
        ('belief', '👑 神论、预旨、创造与护理（第 1–12 问）', WSC_MODULES[0:5], 'var(--intro)', True),
        ('belief', '💔 人的堕落与罪的后果（第 13–19 问）', WSC_MODULES[5:7], 'var(--misery)', False),
        ('belief', '✝️ 基督救赎与圣灵施行益处（第 20–38 问）', WSC_MODULES[7:12], 'var(--deliv)', True),
        ('duty', '🪨 人当尽的本分与十诫十条（第 39–84 问）', WSC_MODULES[12:24], 'var(--grat)', False),
        ('duty', '📖 得救方法与蒙恩之道：圣言·圣礼·主祷文（第 85–107 问）', WSC_MODULES[24:31], 'var(--teal)', False),
    ]
    branches = []
    for pcode, gtitle, mods, c, is_open in wsc_groups:
        leaves = ''.join(
            f'<div class="mmv-leaf" style="--c:{mc}">'
            f'<div class="mmv-lf-hd"><b>{esc(ttl)}</b><span class="mmv-qr">第 {esc(qr)}</span></div>'
            f'<div class="mmv-lf-k">{esc(desc)}</div>'
            f'</div>'
            for _, qr, ttl, desc, mc in mods
        )
        branches.append(
            f'<details class="mmv-br" data-mmp="{pcode}" style="--c:{c}"{" open" if is_open else ""}>'
            f'<summary><span class="mmv-br-t">{esc(gtitle)}</span><span class="mmv-br-m">{len(mods)} 组</span></summary>'
            f'<div class="mmv-leaves">{leaves}</div>'
            f'</details>'
        )

    tabs = (
        '<div class="mmv-bar" data-mm-tabs="wsc">'
        '<div class="mmv-tabs" role="tablist">'
        '<button type="button" class="on" data-mmf="all">全部 31 组（107 问）</button>'
        '<button type="button" data-mmf="belief">✝️ 当信的真理（1–38问）</button>'
        '<button type="button" data-mmf="duty">🌿 当尽的本分（39–107问）</button>'
        '</div>'
        '<div class="mmv-acts">'
        '<button type="button" class="mmv-act" data-mm-exp="1">展开全部</button>'
        '<button type="button" class="mmv-act" data-mm-exp="0">收起全部</button>'
        '</div></div>'
    )
    return f'<div class="mmv-box reveal" id="wsc-mindmap" data-mm-root="wsc">{flow_svg}{tabs}<div class="mmv-tree">{"".join(branches)}</div></div>'


def hc_vs_wsc_flowchart():
    """Animated side-by-side structural comparison flowchart: Continental Reformed (HC) vs Presbyterian Reformed (WSC)."""
    return '''<div class="mmv-box reveal" id="hc-wsc-flow">
<div class="mmv-flow-wrap">
<svg class="mmv-svg" viewBox="0 0 920 270" role="img" aria-label="海德堡要理问答与威斯敏斯德小要理问答结构对照流程图">
  <defs>
    <marker id="mmvArrC" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M1 1.5 L8.5 5 L1 8.5 Z" class="mmv-arr"/>
    </marker>
  </defs>
  <!-- Top lane: Heidelberg (1563 Continental Reformed) -->
  <path class="mmv-edge e-i" d="M196 66 H252" marker-end="url(#mmvArrC)"/>
  <path class="mmv-edge e-d" d="M446 66 H502" marker-end="url(#mmvArrC)"/>
  <path class="mmv-edge e-g" d="M696 66 H740" marker-end="url(#mmvArrC)"/>
  <g class="mmv-nd nd-root"><rect x="16" y="30" width="180" height="72" rx="14"/><text x="106" y="59" class="t1">🇩🇪 海德堡 (1563)</text><text x="106" y="81" class="t2">第1问：唯一的安慰</text></g>
  <g class="mmv-nd nd-m"><rect x="254" y="30" width="192" height="72" rx="14"/><text x="350" y="59" class="t1">💔 罪与愁苦</text><text x="350" y="81" class="t2">主日 2–4（律法照罪）</text></g>
  <g class="mmv-nd nd-d"><rect x="504" y="30" width="192" height="72" rx="14"/><text x="600" y="59" class="t1">✝️ 得救与圣礼</text><text x="600" y="81" class="t2">主日 5–31（信经·洗餐）</text></g>
  <g class="mmv-nd nd-g"><rect x="742" y="30" width="162" height="72" rx="14"/><text x="823" y="59" class="t1">🌿 感恩生活</text><text x="823" y="81" class="t2">主日 32–52（十诫·祷告）</text></g>

  <!-- Convergence bridge -->
  <path class="mmv-edge e-gold" d="M460 112 V154" marker-end="url(#mmvArrC)"/>
  <rect x="275" y="118" width="370" height="30" rx="15" class="mmv-pill"/>
  <text x="460" y="138" class="t2" text-anchor="middle" style="fill:var(--fg);font-weight:800">🤝 同源改革宗正统：唯独圣经 · 恩典之约 · 唯独基督 · 因信称义</text>

  <!-- Bottom lane: Westminster Shorter Catechism (1647 Presbyterian Reformed) -->
  <path class="mmv-edge e-i" d="M196 202 H252" marker-end="url(#mmvArrC)"/>
  <path class="mmv-edge e-d" d="M510 202 H566" marker-end="url(#mmvArrC)"/>
  <g class="mmv-nd nd-root"><rect x="16" y="166" width="180" height="72" rx="14"/><text x="106" y="195" class="t1">🇬🇧 威敏小问答 (1647)</text><text x="106" y="217" class="t2">第1问：荣耀神以祂为乐</text></g>
  <g class="mmv-nd nd-d"><rect x="254" y="166" width="256" height="72" rx="14"/><text x="382" y="195" class="t1">✝️ 当信的真理（第 4–38 问）</text><text x="382" y="217" class="t2">神论·预旨·创造护理·堕落·基督与圣灵</text></g>
  <g class="mmv-nd nd-g"><rect x="568" y="166" width="336" height="72" rx="14"/><text x="736" y="195" class="t1">🌿 当尽的本分（第 39–107 问）</text><text x="736" y="217" class="t2">十诫（45–81）· 悔改信心 · 蒙恩之道（圣言·圣礼·主祷文）</text></g>
</svg>
</div>
<div class="grid g2" style="margin-top:12px">
  <div class="card pan core"><p><b>欧陆改革宗视角（海德堡）：</b>以第一人称「我」的牧养安慰切入，按罗马书「罪 → 恩 → 谢」展开，把十诫放在「得救后的感恩」中，凸显律法的第三功用，全年 52 主日循环宣讲。</p></div>
  <div class="card pan cov"><p><b>长老会改革宗视角（威敏小问答）：</b>以客观精确的神学定义切入，先立「荣耀神、以祂为乐」的人生目的，再分「当信的真理」与「当尽的本分」，把圣言、圣礼、祷告统合为外在蒙恩之道。</p></div>
</div>
</div>'''

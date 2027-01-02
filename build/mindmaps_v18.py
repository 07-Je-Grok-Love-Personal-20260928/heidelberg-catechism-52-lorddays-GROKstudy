"""v19: Faithful original-layout tree-table + animated SVG overview mind maps for Heidelberg (52 LDs) and WSC (31 modules / 107 Qs).
Preserves the iconic 4-column (主日|主题|要点|概况) and 3-column (问|主题|概况) layout, crimson-red themes, emerald-green points,
curly-brace ({) branching, and multi-color highlighter pills from Yinxiang 07b13 & 09b16/09b17, adapted across all 16 light/dark themes."""
import re
from common import D, N, LDI, GROUPS, part, qrange, esc

# Highlight theological keywords with original-style pastel/jewel highlighter pills (theme-adaptive via CSS vars)
HL_RULES = [
    (re.compile(r'(荣耀神|唯一的安慰|主耶稣基督|基督的宝血|圣洁的福音|神人二性|唯独因信|恩典之约|三位一体|生命之约|唯一准则|独一真神)'), 'hl-y'),
    (re.compile(r'(以祂为乐|神的公义|神的忿怒|全然败坏|背约|堕落|咒诅|刑罚|死后的益处|罪恶和愁苦)'), 'hl-p'),
    (re.compile(r'(当信的真理|当尽的本分|神性能力|圣灵|有效恩召|称义|成圣|收养|圣洁|智慧|权能|启示|表明|预表|成就|洗礼|圣餐|主祷文)'), 'hl-b'),
    (re.compile(r'(神的道|新旧约圣经|保守|管理|公义和生命|十诫|感恩|顺服|蒙恩之道|祷告|信心|悔改|永生|复活)'), 'hl-g'),
]

def hl_text(s):
    out = esc(s)
    # Apply non-overlapping highlight spans safely (only outside existing tags)
    for rx, cls in HL_RULES:
        parts = re.split(r'(<[^>]+>)', out)
        for i in range(0, len(parts), 2):
            parts[i] = rx.sub(rf'<mark class="mmt-hl {cls}">\1</mark>', parts[i])
        out = ''.join(parts)
    return out


# Accurate 31-module WSC hierarchy extracted from 09b15 / 09b16 / 09b17 (with 23–28问 range fixed cleanly)
# Tuple: (part_code, q_range, topic, sub_branches_list)
WSC_MODULES = [
    ('belief', '1–3', '引言：人生目的与唯一准则', [
        ('第1问 · 人生主要目的', '荣耀神 ＋ 以祂为乐直到永远'),
        ('第2问 · 唯一准则', '神的道（旧约 ＋ 新约）→ 唯一准则'),
        ('第3问 · 圣经主要教导', '人对神当信的真理（1–38问）＋ 神要人当尽的本分（39–107问）'),
    ]),
    ('belief', '4–6', '神是怎样的神', [
        ('第4问 · 神的属性', '灵 · 无限 · 永恒 · 不变 · 智慧 · 权能 · 圣洁 · 公义 · 良善 · 诚实'),
        ('第5问 · 独一真神', '又真又活的神只有一位'),
        ('第6问 · 三位一体', '圣父 · 圣子 · 圣灵，同质、同权、同荣'),
    ]),
    ('belief', '7–8', '神的旨意（预旨）', [
        ('第7问 · 永恒预旨', '按己意永恒预定一切将要发生的事，为彰显神的荣耀'),
        ('第8问 · 执行作为', '① 创造之工 ＋ ② 护理之工'),
    ]),
    ('belief', '9–10', '神的创造', [
        ('第9问 · 创造万有', '藉全能之言六日从无造有，一切甚好'),
        ('第10问 · 造人形像', '照神形像造男造女：有知识、公义、圣洁，管理受造物'),
    ]),
    ('belief', '11–12', '神的护理', [
        ('第11问 · 护理之工', '神用至极的圣洁 · 智慧 · 权能 → 保守万物 ＋ 管理一切动作'),
        ('第12问 · 特别护理', '与人立生命之约（以完全顺服为条件，禁吃禁果，违背必死）'),
    ]),
    ('belief', '13–15', '人的堕落', [
        ('第13问 · 始祖背约', '任意滥用自由意志，违背神命令从原初地位堕落'),
        ('第14–15问 · 罪的定义', '罪是不遵行或违背神的律法；吃禁果成为堕落之罪'),
    ]),
    ('belief', '16–19', '人堕落的后果', [
        ('第16问 · 全人类同堕', '亚当为盟约元首，全人类在他里面一同犯罪堕落'),
        ('第17–18问 · 原罪与本罪', '失去原义、本性全然败坏 → 衍生一切本罪'),
        ('第19问 · 愁苦光景', '失去与神相交，落在神的忿怒、咒诅、今生愁苦与死亡中'),
    ]),
    ('belief', '20–22', '神的救恩', [
        ('第20问 · 恩典之约', '神凭美意从永恒拣选，立恩典之约藉救赎主拯救选民'),
        ('第21–22问 · 唯一救赎主', '主耶稣基督（神永恒之子成为真人，神人二性一位，圣灵感孕无罪）'),
    ]),
    ('belief', '23–28', '基督拯救的工作', [
        ('第23–26问 · 三重职分', '① 先知（启示旨意）· ② 祭司（献己代赎并代求）· ③ 君王（征服保护掌权）'),
        ('第27问 · 降卑地位', '降生为卑 · 生在律法下 · 受苦受怒 · 钉死埋葬'),
        ('第28问 · 升高地位', '第三日复活 · 升天 · 坐父右边 · 末日再来审判'),
    ]),
    ('belief', '29–31', '圣灵拯救的工作', [
        ('第29–30问 · 施行救赎', '圣灵在信徒心中生发信心，使我们与基督联合'),
        ('第31问 · 有效恩召', '使人知罪 → 光照悟性认识基督 → 更新意志甘心接受基督'),
    ]),
    ('belief', '32–36', '救恩在今生带来的益处', [
        ('第33问 · 称义', '白白恩典：赦免一切罪，归算基督之义，唯独因信领受'),
        ('第34–35问 · 收养与成圣', '收纳为神儿女 ＋ 圣灵更新全人、向罪死向义活'),
        ('第36问 · 伴随福益', '得蒙神爱确据 · 良心平安 · 圣灵喜乐 · 恩典长进 · 坚忍到底'),
    ]),
    ('belief', '37–38', '救恩带来死后的益处', [
        ('第37问 · 死时益处', '灵魂立刻完全圣洁与基督同在；身体与基督联合安息坟墓'),
        ('第38问 · 复活益处', '荣耀复活、审判日公开得承认、永远完全享福'),
    ]),
    ('duty', '39–44', '人当尽的本分与十诫总纲', [
        ('第39–41问 · 顺服与道德律', '神要人顺服祂启示的旨意；道德律总括于十诫'),
        ('第42–44问 · 总纲与序言', '爱神爱人 ＋ 救赎主先领出为奴之地，后颁十诫'),
    ]),
    ('duty', '45–48', '律法第一条（唯独真神）', [
        ('所吩咐的', '认识并承认独一真神，专心敬拜荣耀祂'),
        ('所禁止的', '不信、拜假神、未将当得荣耀归给真神'),
    ]),
    ('duty', '49–52', '律法第二条（纯正敬拜）', [
        ('所吩咐的', '按神所命定的方式领受、遵行并保守纯正敬拜与典章'),
        ('所禁止的', '雕刻敬拜偶像，或按人意虚妄敬拜神'),
    ]),
    ('duty', '53–56', '律法第三条（尊神圣名）', [
        ('所吩咐的', '圣洁敬畏地使用神的名号、属性、圣言与作为'),
        ('所禁止的', '一切亵渎、轻忽与妄称神圣名之言行'),
    ]),
    ('duty', '57–62', '律法第四条（守安息日）', [
        ('所吩咐的', '七日守一日为圣（基督复活后为主日），专心公私敬拜'),
        ('所禁止的', '除必要与怜悯之工外，世俗劳作、游乐与轻忽安息'),
    ]),
    ('duty', '63–66', '律法第五条（孝敬父母）', [
        ('所吩咐的', '按各人位分（上、下、平辈）尽当尽之敬重与本分'),
        ('附带应许', '若合乎神荣耀与自身益处，必在世长寿蒙福'),
    ]),
    ('duty', '67–69', '律法第六条（不可杀人）', [
        ('所吩咐的', '一切合法努力保全自己与邻舍的生命'),
        ('所禁止的', '非法夺去生命，以及导向杀害的仇恨与伤害'),
    ]),
    ('duty', '70–72', '律法第七条（不可奸淫）', [
        ('所吩咐的', '在心思、言语、行为上保守自己与邻舍的贞洁'),
        ('所禁止的', '一切不洁的心思、言语与行为'),
    ]),
    ('duty', '73–75', '律法第八条（不可偷盗）', [
        ('所吩咐的', '合法增进并保护自己与邻舍的财物产业'),
        ('所禁止的', '一切不义拦阻或损害自己与邻舍财物之举'),
    ]),
    ('duty', '76–78', '律法第九条（不可作假见证）', [
        ('所吩咐的', '维护并促进真理，保护自己与邻舍的好名声'),
        ('所禁止的', '一切有害真理与诽谤损毁名誉之言'),
    ]),
    ('duty', '79–81', '律法第十条（不可贪恋）', [
        ('所吩咐的', '对神所赐境遇完全知足，以爱心待邻舍及其所有'),
        ('所禁止的', '对自身境遇不满、嫉妒与贪恋邻舍所有'),
    ]),
    ('duty', '82–84', '犯罪违背律法的刑罚', [
        ('第82–83问 · 无力全守', '堕落后无人能完全守律，诸罪在神眼中轻重有别'),
        ('第84问 · 罪的刑罚', '每一罪在今生来世都配得神的忿怒与咒诅'),
    ]),
    ('duty', '85–88', '得救的方法与外在蒙恩之道', [
        ('第85–87问 · 信心与悔改', '逃避神怒：信靠主耶稣基督（得救信心）＋ 悔改得生'),
        ('第88问 · 外在蒙恩之道', '基督将救赎福益赐下的常设管道：圣言 · 圣礼 · 祷告'),
    ]),
    ('duty', '89–90', '圣经是得救的工具', [
        ('第89问 · 圣道功效', '圣灵使读经听道（尤重讲道）使罪人知罪归正、信徒得建立'),
        ('第90问 · 领受态度', '殷勤预备祈祷 → 存信心爱心领受 → 谨记于心、行于生活'),
    ]),
    ('duty', '91–93', '圣礼是蒙恩之道', [
        ('第91–92问 · 生效与定义', '非靠自身或施礼者，乃靠基督赐福与圣灵运行；有形记号印证恩约'),
        ('第93问 · 新约二礼', '① 洗礼 ＋ ② 圣餐'),
    ]),
    ('duty', '94–95', '洗礼', [
        ('第94问 · 意义', '奉三一神之名用水施洗，记号并印证与基督联合、领受恩约福益'),
        ('第95问 · 对象', '认信并顺服基督者，以及可见教会信徒的婴孩'),
    ]),
    ('duty', '96–97', '圣餐', [
        ('第96问 · 意义', '按主设立领受饼酒，凭信心（非肉身）有分于基督体血得灵命喂养'),
        ('第97问 · 省察', '领受前省察分辨主身、信心、悔改、爱心与新顺服'),
    ]),
    ('duty', '98–99', '祷告是蒙恩之道', [
        ('第98问 · 定义', '奉基督名向神倾心祈求合神旨意之事，认罪并感恩领受怜悯'),
        ('第99问 · 指引', '全本圣经指引祷告，主祷文为特别典范'),
    ]),
    ('duty', '100–107', '主祷文（序言 · 六祈求 · 结语）', [
        ('第100问 · 序言', '「我们在天上的父」→ 存儿女敬畏与信赖之心亲近神'),
        ('第101–103问 · 前三祈求', '愿神名被尊为圣 · 愿神国降临 · 愿神旨意行在地上'),
        ('第104–107问 · 后三祈求与结语', '日用饮食 · 免债 · 免试探救离凶恶 → 国度权柄荣耀与阿们'),
    ]),
]


def hc_interactive_mindmap():
    """ONE consolidated definitive Heidelberg Catechism mind map (07b13 updated tree-table + 07b12 branching intuition)."""
    flow_svg = '''<div class="mmv-flow-wrap">
<svg class="mmv-svg" viewBox="0 0 920 260" role="img" aria-label="海德堡要理问答五十二主日救赎结构动态流程图">
  <defs>
    <marker id="mmvArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M1 1.5 L8.5 5 L1 8.5 Z" class="mmv-arr"/>
    </marker>
  </defs>
  <path class="mmv-edge e-i" d="M196 130 C238 130, 240 52, 286 52" marker-end="url(#mmvArr)"/>
  <path class="mmv-edge e-d" d="M196 130 C238 130, 240 130, 286 130" marker-end="url(#mmvArr)"/>
  <path class="mmv-edge e-g" d="M196 130 C238 130, 240 208, 286 208" marker-end="url(#mmvArr)"/>
  <path class="mmv-edge e-m" d="M510 52 C552 52, 558 52, 600 52" marker-end="url(#mmvArr)"/>
  <path class="mmv-edge e-d" d="M510 130 C552 130, 558 130, 600 130" marker-end="url(#mmvArr)"/>
  <path class="mmv-edge e-g" d="M510 208 C552 208, 558 208, 600 208" marker-end="url(#mmvArr)"/>

  <g class="mmv-nd nd-root" data-mm-jump="i" tabindex="0" role="button">
    <rect x="16" y="84" width="180" height="92" rx="16"/>
    <text x="106" y="114" class="t1">✝️ 唯一的安慰</text>
    <text x="106" y="136" class="t2">主日 1 · 第 1–2 问</text>
    <text x="106" y="156" class="t3">属主 · 得赎 · 保守 · 乐活</text>
  </g>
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

    # Build faithful 4-column tree-tables (主日 | 主题 | 要点 | 概况) grouped by the 17 macro-branches
    branches = []
    for pcode, pnm, s_, e_, gtitle in GROUPS:
        c = part(s_)[2]
        rows = []
        for n in range(s_, e_ + 1):
            ld = D['hc'][n - 1]
            a, b = qrange(ld)
            qr = f'第{a}–{b}问' if a != b else f'第{a}问'
            # Build numbered green key points (要点) + curly-brace概况 from each Q&A and N[n]['core']
            pts = []
            for idx_q, q in enumerate(ld['qas'], 1):
                qclean = re.sub(r'^\d+[．.]\s*问[：:]?', '', q['q']).strip()
                if len(qclean) > 22:
                    qclean = qclean[:21] + '…'
                pts.append(f'<div class="mmt-pt"><span class="mmt-pn">({idx_q})</span> {esc(qclean)}</div>')
            cores = N[n]['core'][:4]
            brace_items = ''.join(f'<div class="mmt-bi"><span class="mmt-bi-n">{"①②③④"[i]}</span><span>{hl_text(x)}</span></div>' for i, x in enumerate(cores))
            rows.append(
                f'<tr>'
                f'<td class="mmt-c-num"><a href="ld/{n:02d}.html" title="进入主日 {n} 精讲"><b>{n}</b><span class="mmt-qtag">{qr}</span></a></td>'
                f'<td class="mmt-c-thm"><a href="ld/{n:02d}.html">{esc(N[n]["t"])}</a><div class="mmt-ksub">{hl_text(N[n]["k"])}</div></td>'
                f'<td class="mmt-c-pts">{"".join(pts)}</td>'
                f'<td class="mmt-c-ov"><div class="mmt-brace">{brace_items}</div></td>'
                f'</tr>'
            )
        rng_lbl = f'主日 {s_}–{e_}' if s_ != e_ else f'主日 {s_}'
        open_attr = ' open' if s_ <= 2 else ''
        branches.append(
            f'<details class="mmv-br mmt-br" data-mmp="{pcode}" style="--c:{c}"{open_attr}>'
            f'<summary><span class="mmv-br-t">{esc(gtitle)}</span><span class="mmv-br-m">{esc(pnm)} · {rng_lbl}</span></summary>'
            f'<div class="mmt-scroll"><table class="mmt-tbl mmt-hc">'
            f'<thead><tr><th class="th-num">主日</th><th class="th-thm">主 题</th><th class="th-pts">要 点</th><th class="th-ov">概 况（树状分支与重点标注）</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>'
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
    """ONE consolidated definitive WSC 107-Q mind map (faithful 09b16/09b17 colored banner + 3-column 问|主题|概况 tree-table)."""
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

    wsc_groups = [
        ('belief', '引 言 · 神 论 · 预 旨 · 创 造 与 护 理（第 1–12 问）', WSC_MODULES[0:5], 'var(--grat)', True),
        ('belief', '人 的 堕 落 与 罪 的 后 果（第 13–19 问）', WSC_MODULES[5:7], 'var(--misery)', False),
        ('belief', '基 督 救 赎 与 圣 灵 施 行 益 处（第 20–38 问）', WSC_MODULES[7:12], 'var(--deliv)', True),
        ('duty', '人 当 尽 的 本 分 与 十 诫 十 条（第 39–84 问）', WSC_MODULES[12:24], 'var(--grat)', False),
        ('duty', '得 救 方 法 与 蒙 恩 之 道：圣 言 · 圣 礼 · 主 祷 文（第 85–107 问）', WSC_MODULES[24:31], 'var(--teal)', False),
    ]
    branches = []
    for pcode, gtitle, mods, c, is_open in wsc_groups:
        rows = []
        for _, qr, ttl, subs in mods:
            brace_items = ''.join(
                f'<div class="mmt-bi"><span class="mmt-sublbl">{esc(sl)}</span><span>{hl_text(sv)}</span></div>'
                for sl, sv in subs
            )
            rows.append(
                f'<tr>'
                f'<td class="mmt-c-num mmt-red"><b>{esc(qr)}</b><span class="mmt-qtag">问</span></td>'
                f'<td class="mmt-c-wthm">{hl_text(ttl)}</td>'
                f'<td class="mmt-c-ov"><div class="mmt-brace">{brace_items}</div></td>'
                f'</tr>'
            )
        branches.append(
            f'<details class="mmv-br mmt-br" data-mmp="{pcode}" style="--c:{c}"{" open" if is_open else ""}>'
            f'<summary class="mmt-banner"><span class="mmv-br-t">{esc(gtitle)}</span><span class="mmv-br-m">{len(mods)} 组</span></summary>'
            f'<div class="mmt-scroll"><table class="mmt-tbl mmt-wsc">'
            f'<thead><tr><th class="th-num th-red">问</th><th class="th-pts">主 题</th><th class="th-ov">概 况（树状分支与重点标注）</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>'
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
  <path class="mmv-edge e-i" d="M196 66 H252" marker-end="url(#mmvArrC)"/>
  <path class="mmv-edge e-d" d="M446 66 H502" marker-end="url(#mmvArrC)"/>
  <path class="mmv-edge e-g" d="M696 66 H740" marker-end="url(#mmvArrC)"/>
  <g class="mmv-nd nd-root"><rect x="16" y="30" width="180" height="72" rx="14"/><text x="106" y="59" class="t1">🇩🇪 海德堡 (1563)</text><text x="106" y="81" class="t2">第1问：唯一的安慰</text></g>
  <g class="mmv-nd nd-m"><rect x="254" y="30" width="192" height="72" rx="14"/><text x="350" y="59" class="t1">💔 罪与愁苦</text><text x="350" y="81" class="t2">主日 2–4（律法照罪）</text></g>
  <g class="mmv-nd nd-d"><rect x="504" y="30" width="192" height="72" rx="14"/><text x="600" y="59" class="t1">✝️ 得救与圣礼</text><text x="600" y="81" class="t2">主日 5–31（信经·洗餐）</text></g>
  <g class="mmv-nd nd-g"><rect x="742" y="30" width="162" height="72" rx="14"/><text x="823" y="59" class="t1">🌿 感恩生活</text><text x="823" y="81" class="t2">主日 32–52（十诫·祷告）</text></g>

  <path class="mmv-edge e-gold" d="M460 112 V154" marker-end="url(#mmvArrC)"/>
  <rect x="275" y="118" width="370" height="30" rx="15" class="mmv-pill"/>
  <text x="460" y="138" class="t2" text-anchor="middle" style="fill:var(--fg);font-weight:800">🤝 同源改革宗正统：唯独圣经 · 恩典之约 · 唯独基督 · 因信称义</text>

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

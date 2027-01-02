"""v20: Wes3-style 3-Row Control Bar + 3-View Interactive Mind Maps (📖 原版排版导图 · 🌳 横向全景导图 · 🔄 动态流程图)
with true SVG curly braces, 📌 单图聚焦, ◀ 上一图/下一图 ▶ stepper, and color-coded quick-jump pill index
for BOTH Heidelberg Catechism (17 groups · 52 LDs · 129 Qs) and Westminster Shorter Catechism (31 topics · 107 Qs)."""
import re
from common import D, N, LDI, GROUPS, part, qrange, esc

SVG_BRACE_L = (
    '<svg class="mmb-brace" viewBox="0 0 18 100" preserveAspectRatio="none" aria-hidden="true">'
    '<path d="M16,3 C9,3 11,9 10,20 C9,39 10,46 2,50 C10,54 9,61 10,80 C11,91 9,97 16,97" fill="none" stroke="currentColor" '
    'stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/></svg>'
)

HL_RULES = [
    (re.compile(r'(荣耀神|唯一的安慰|主耶稣基督|基督的宝血|圣洁的福音|神人二性|唯独因信|恩典之约|三位一体|生命之约|唯一准则|独一真神|十条诫命|主祷文)'), 'hl-y'),
    (re.compile(r'(以祂为乐|神的公义|神的忿怒|全然败坏|背约|堕落|咒诅|刑罚|死后的益处|罪恶和愁苦|偶像|妄称|不可)'), 'hl-p'),
    (re.compile(r'(当信的真理|当尽的本分|神性能力|圣灵|有效恩召|称义|成圣|收养|圣洁|智慧|权能|启示|表明|预表|成就|洗礼|圣餐|天国钥匙|道德律)'), 'hl-b'),
    (re.compile(r'(神的道|新旧约圣经|保守|管理|公义和生命|十诫|感恩|顺服|蒙恩之道|祷告|信心|悔改|永生|复活|安息日|主日)'), 'hl-g'),
]

def hl_text(s):
    out = esc(s)
    for rx, cls in HL_RULES:
        parts = re.split(r'(<[^>]+>)', out)
        for i in range(0, len(parts), 2):
            parts[i] = rx.sub(rf'<mark class="mmt-hl {cls}">\1</mark>', parts[i])
        out = ''.join(parts)
    return out


# 31-topic WSC hierarchy (4 clean Wes3-aligned part buckets: intro, believe, duty1, duty2; 23–28问 fixed)
# Tuple: (part_key, q_range, short_chip, full_title, summary, [(q_no_or_lbl, topic, label, [sub_points])])
WSC_TOPICS = [
    ('intro', '1–3', '1-3 引言', '引言', '全书总纲：荣耀神、圣经准则、两大主轴', [
        ('1', '人生的主要目的', '核心', ['荣耀神', '永远以祂为乐']),
        ('2', '荣耀神、以祂为乐的准则', '神的道', ['旧约 ＋ 新约圣经', '唯一准则']),
        ('3', '圣经主要的教导', '两大主轴', ['人对神——当信的真理（4–38问）', '神要人——当尽的本分（39–107问）']),
    ]),
    ('believe', '4–6', '4-6 神是怎样的神', '神是怎样的神', '神的属性、独一性与三位一体', [
        ('4', '神的属性', '神是灵', ['本性 · 智慧 · 权能 · 圣洁 · 公义 · 良善 · 诚实', '无限、永恒、永不改变']),
        ('5', '独一真神', '唯独一位', ['又真又活的神只有一位']),
        ('6', '三位一体', '三个位格', ['圣父 · 圣子 · 圣灵', '同质、同权、同荣']),
    ]),
    ('believe', '7–8', '7-8 神的预旨', '神的预旨', '永恒旨意与两大执行', [
        ('7', '神的预旨', '永恒美意', ['按己意从永恒预定一切将要发生的事', '为彰显神自己的荣耀']),
        ('8', '执行预旨', '两大作为', ['① 创造之工', '② 护理之工']),
    ]),
    ('believe', '9–10', '9-10 创造', '神的创造', '六日从无造有与按神形像造人', [
        ('9', '创造之工', '六日造有', ['藉全能之言六日之内从无造出万有，一切甚好']),
        ('10', '造人形像', '形像权柄', ['照神形像（知识、公义、圣洁）造男造女，管理受造物']),
    ]),
    ('believe', '11–12', '11-12 护理', '神的护理', '保守管理万有与生命之约', [
        ('11', '护理之工', '至极三德', ['以至极的圣洁 · 智慧 · 权能', '保守所造万物，管理一切动作']),
        ('12', '特别护理', '生命之约', ['以完全顺服为条件与人立生命之约', '禁吃分别善恶树果子，违背必受死亡刑罚']),
    ]),
    ('believe', '13–15', '13-15 人如何堕落', '人的堕落', '始祖滥用自由背约与罪的定义', [
        ('13', '始祖背约', '滥用自由', ['任意滥用自由意志，违背神命令从原初地位堕落']),
        ('14', '罪的定义', '违背律法', ['罪就是不遵行或违背神的律法']),
        ('15', '堕落之罪', '吃禁果', ['始祖吃禁果成为从原初受造地位堕落之罪']),
    ]),
    ('believe', '16–19', '16-19 堕落的后果', '人堕落的后果', '在亚当里同堕、原罪本罪与愁苦光景', [
        ('16', '全人类同堕', '盟约元首', ['亚当为盟约代表，全人类在他里面一同犯罪堕落']),
        ('17–18', '原罪与本罪', '败坏根源', ['失去原义、本性全然败坏 → 衍生一切本罪']),
        ('19', '愁苦光景', '失去相交', ['失去与神相交，落在神的忿怒、咒诅、今生愁苦与死亡中']),
    ]),
    ('believe', '20–22', '20-22 救恩与中保', '神的救恩与中保', '永恒拣选、恩典之约与唯一救赎主', [
        ('20', '恩典之约', '美意拣选', ['神凭美意从永恒拣选，立恩典之约藉救赎主拯救选民']),
        ('21', '唯一救赎主', '神人二性', ['主耶稣基督：神永恒之子成为真人，二性一位直到永远']),
        ('22', '道成肉身', '圣灵感孕', ['圣灵感孕童女马利亚所生，全然无罪']),
    ]),
    ('believe', '23–28', '23-28 基督的救赎之工', '基督拯救的工作', '三重职分（先知·祭司·君王）与降卑升高', [
        ('23–26', '三重职分', '先知祭司君王', ['① 先知（启示神旨）· ② 祭司（献己代赎代求）· ③ 君王（征服保护掌权）']),
        ('27', '降卑地位', '降生至埋葬', ['降生为卑 · 生在律法下 · 受苦受怒 · 钉死埋葬']),
        ('28', '升高地位', '复活至再来', ['第三日复活 · 升天 · 坐父右边 · 末日再来审判']),
    ]),
    ('believe', '29–31', '29-31 圣灵的拯救工作', '圣灵拯救的工作', '施行救赎、生发信心与有效恩召', [
        ('29–30', '施行救赎', '与主联合', ['圣灵在信徒心中生发信心，使我们与基督联合领受救赎']),
        ('31', '有效恩召', '三步更新', ['使人知罪 → 光照悟性认识基督 → 更新意志甘心接受基督']),
    ]),
    ('believe', '32–36', '32-36 救恩在今生的益处', '救恩在今生带来的益处', '称义、收养、成圣与伴随福益', [
        ('33', '称义', '白白恩典', ['赦免一切罪，归算基督之义，唯独因信领受']),
        ('34–35', '收养与成圣', '儿女更新', ['收纳为神儿女 ＋ 圣灵更新全人、向罪死向义活']),
        ('36', '伴随福益', '确据坚忍', ['得蒙神爱确据 · 良心平安 · 圣灵喜乐 · 恩典长进 · 坚忍到底']),
    ]),
    ('believe', '37–38', '37-38 救恩在死后的益处', '救恩带来死后的益处', '死时灵魂成圣与末日荣耀复活', [
        ('37', '死时益处', '灵魂与身体', ['灵魂立刻完全圣洁与基督同在；身体与主联合安息坟墓']),
        ('38', '复活益处', '荣耀享福', ['荣耀复活、审判日公开得承认、永远完全享福']),
    ]),
    ('duty1', '39–44', '39-44 道德律与十诫总纲', '人当尽的本分与十诫总纲', '顺服神旨、道德律、爱神爱人与十诫序言', [
        ('39–41', '顺服与道德律', '十条诫命', ['神要人顺服祂启示的旨意；道德律总括于十诫']),
        ('42–44', '总纲与序言', '先救后律', ['爱神爱人 ＋ 救赎主先领出为奴之地，后颁十诫']),
    ]),
    ('duty1', '45–48', '45-48 第一诫', '律法第一条（唯独真神）', '除我以外，不可有别的神', [
        ('46', '所吩咐的', '正要求', ['认识并承认独一真神，专心敬拜荣耀祂']),
        ('47–48', '所禁止的', '反禁止', ['不信、拜假神、未将当得荣耀归给真神']),
    ]),
    ('duty1', '49–52', '49-52 第二诫', '律法第二条（纯正敬拜）', '不可雕刻和敬拜偶像', [
        ('50', '所吩咐的', '正要求', ['按神所命定的方式领受、遵行并保守纯正敬拜与典章']),
        ('51–52', '所禁止的', '反禁止', ['雕刻敬拜偶像，或按人意虚妄敬拜神']),
    ]),
    ('duty1', '53–56', '53-56 第三诫', '律法第三条（尊神圣名）', '不可妄称耶和华你神的名', [
        ('54', '所吩咐的', '正要求', ['圣洁敬畏地使用神的名号、属性、圣言与作为']),
        ('55–56', '所禁止的', '反禁止', ['一切亵渎、轻忽与妄称神圣名之言行']),
    ]),
    ('duty1', '57–62', '57-62 第四诫', '律法第四条（守安息日）', '当记念安息日，守为圣日', [
        ('58–60', '所吩咐的', '主日敬拜', ['七日守一日为圣（基督复活后为主日），专心公私敬拜']),
        ('61–62', '所禁止的', '歇息世务', ['除必要与怜悯之工外，禁止世俗劳作、游乐与轻忽安息']),
    ]),
    ('duty1', '63–66', '63-66 第五诫', '律法第五条（孝敬父母）', '当孝敬父母，使日子长久', [
        ('64', '所吩咐的', '位分本分', ['按各人位分（上、下、平辈）尽当尽之敬重与本分']),
        ('65–66', '禁止与应许', '长寿蒙福', ['禁止轻忽尊荣；附带合乎神荣耀之长寿蒙福应许']),
    ]),
    ('duty1', '67–69', '67-69 第六诫', '律法第六条（不可杀人）', '保全自己与邻舍的生命', [
        ('68', '所吩咐的', '正要求', ['一切合法努力保全自己与邻舍的生命']),
        ('69', '所禁止的', '反禁止', ['非法夺去生命，以及导向杀害的仇恨与伤害']),
    ]),
    ('duty1', '70–72', '70-72 第七诫', '律法第七条（不可奸淫）', '在心思言语行为上保守贞洁', [
        ('71', '所吩咐的', '正要求', ['在心思、言语、行为上保守自己与邻舍的贞洁']),
        ('72', '所禁止的', '反禁止', ['一切不洁的心思、言语与行为']),
    ]),
    ('duty1', '73–75', '73-75 第八诫', '律法第八条（不可偷盗）', '合法增进并保护财物产业', [
        ('74', '所吩咐的', '正要求', ['合法增进并保护自己与邻舍的财物产业']),
        ('75', '所禁止的', '反禁止', ['一切不义拦阻或损害自己与邻舍财物之举']),
    ]),
    ('duty1', '76–78', '76-78 第九诫', '律法第九条（不可作假见证）', '维护真理与好名声', [
        ('77', '所吩咐的', '正要求', ['维护并促进真理，保护自己与邻舍的好名声']),
        ('78', '所禁止的', '反禁止', ['一切有害真理与诽谤损毁名誉之言']),
    ]),
    ('duty1', '79–81', '79-81 第十诫', '律法第十条（不可贪恋）', '对神所赐境遇完全知足', [
        ('80', '所吩咐的', '正要求', ['对神所赐境遇完全知足，以爱心待邻舍及其所有']),
        ('81', '所禁止的', '反禁止', ['对自身境遇不满、嫉妒与贪恋邻舍所有']),
    ]),
    ('duty1', '82–84', '82-84 律法的刑罚', '犯罪违背律法的刑罚', '无人能完全守律，每罪配得忿怒咒诅', [
        ('82–83', '无力全守', '罪有轻重', ['堕落后无人能完全守律；诸罪在神眼中轻重有别']),
        ('84', '罪的刑罚', '忿怒咒诅', ['每一罪在今生来世都配得神的忿怒与咒诅']),
    ]),
    ('duty2', '85–88', '85-88 得救之法', '得救的方法与外在蒙恩之道', '信心、悔改与圣言·圣礼·祷告', [
        ('85–87', '信心与悔改', '逃避神怒', ['信靠主耶稣基督（得救信心）＋ 悔改得生']),
        ('88', '外在蒙恩之道', '三大管道', ['基督赐下救赎福益的常设管道：圣言 · 圣礼 · 祷告']),
    ]),
    ('duty2', '89–90', '89-90 圣经是蒙恩的凭借', '圣经是得救的工具', '圣灵使读经听道生发救恩与建立', [
        ('89', '圣道功效', '读经听道', ['圣灵使读经听道（尤重讲道）使罪人知罪归正、信徒得建立']),
        ('90', '领受态度', '预备遵行', ['殷勤预备祈祷 → 存信心爱心领受 → 谨记于心、行于生活']),
    ]),
    ('duty2', '91–93', '91-93 圣礼是蒙恩的凭借', '圣礼是蒙恩之道', '靠基督赐福与圣灵运行，新约二礼', [
        ('91–92', '生效与定义', '记号印证', ['非靠自身或施礼者，乃靠基督赐福与圣灵运行；有形记号印证恩约']),
        ('93', '新约二礼', '洗礼圣餐', ['① 洗礼 ＋ ② 圣餐']),
    ]),
    ('duty2', '94–95', '94-95 洗礼', '洗礼', '奉三一神之名用水施洗，归属主', [
        ('94', '洗礼意义', '联合印证', ['奉三一神之名用水施洗，记号并印证与基督联合、领受恩约福益']),
        ('95', '施洗对象', '信徒婴孩', ['认信并顺服基督者，以及可见教会信徒的婴孩']),
    ]),
    ('duty2', '96–97', '96-97 圣餐', '圣餐', '凭信心有分于基督体血得灵命喂养', [
        ('96', '圣餐意义', '灵命喂养', ['按主设立领受饼酒，凭信心（非肉身）有分于基督体血得喂养']),
        ('97', '领受省察', '省察预备', ['领受前省察分辨主身、信心、悔改、爱心与新顺服']),
    ]),
    ('duty2', '98–99', '98-99 祷告是蒙恩的凭借', '祷告是蒙恩之道', '奉基督名倾心祈求，主祷文为典范', [
        ('98', '祷告定义', '倾心祈求', ['奉基督名向神倾心祈求合神旨意之事，认罪并感恩领受怜悯']),
        ('99', '祷告指引', '主祷文', ['全本圣经指引祷告，主祷文为特别典范']),
    ]),
    ('duty2', '100–107', '100-107 主祷文（序言·六祈求·结语）', '主祷文（序言 · 六祈求 · 结语）', '我们在天上的父 → 六项祈求 → 颂荣与阿们', [
        ('100', '序言', '天上的父', ['「我们在天上的父」→ 存儿女敬畏与信赖之心亲近神']),
        ('101–103', '前三祈求', '神的荣耀', ['愿神名被尊为圣 · 愿神国降临 · 愿神旨意行在地上']),
        ('104–107', '后三祈求与结语', '日用保守颂荣', ['日用饮食 · 免债 · 免试探救离凶恶 → 国度权柄荣耀与阿们']),
    ]),
]


def _hc_panorama_svg():
    """Preserved panoramic horizontal Bezier mind map showing ALL 17 groups / 52 Lord's Days at a glance."""
    nodes = []
    edges = []
    # Root on left (x=18, y=280), 4 part hubs at x=230, 17 group leaves at x=495..890
    part_meta = [
        ('i', '💜 引言', '主日 1', 55, 'var(--intro)'),
        ('m', '💔 罪与愁苦', '主日 2–4', 155, 'var(--misery)'),
        ('d', '✝️ 人的得救', '主日 5–31', 350, 'var(--deliv)'),
        ('g', '🌿 感恩回应', '主日 32–52', 585, 'var(--grat)'),
    ]
    p_y = {k: y for k, _, _, y, _ in part_meta}
    # Root -> 4 part hubs
    for k, lbl, rng, y, col in part_meta:
        edges.append(f'<path class="mmv-edge e-{k}" d="M172 325 C208 325, 204 {y}, 244 {y}"/>')
        nodes.append(
            f'<g class="mmv-nd nd-{k if k!="i" else "root"}" data-mm-part-jump="{k}" tabindex="0" role="button">'
            f'<rect x="244" y="{y-24}" width="166" height="48" rx="12"/>'
            f'<text x="327" y="{y-3}" class="t1" style="font-size:13.5px">{lbl}</text>'
            f'<text x="327" y="{y+15}" class="t2" style="font-size:11.5px">{rng}</text></g>'
        )
    # 17 group leaves evenly distributed vertically
    total = len(GROUPS)
    step_y = 37
    top_y = 26
    for idx, (pcode, pnm, s_, e_, gtitle) in enumerate(GROUPS):
        y = top_y + idx * step_y
        hy = p_y[pcode]
        rng = f'主日 {s_}–{e_}' if s_ != e_ else f'主日 {s_}'
        edges.append(f'<path class="mmv-edge e-{pcode}" d="M410 {hy} C454 {hy}, 456 {y}, 498 {y}" style="stroke-width:1.8"/>')
        nodes.append(
            f'<g class="mmv-nd nd-{pcode if pcode!="i" else "root"}" data-mm-idx-jump="{idx}" tabindex="0" role="button">'
            f'<rect x="498" y="{y-14}" width="404" height="28" rx="8"/>'
            f'<text x="512" y="{y+4}" class="t1" style="text-anchor:start;font-size:12.5px">{esc(rng)} · {esc(gtitle)}</text></g>'
        )
    root = (
        '<g class="mmv-nd nd-root" data-mm-part-jump="all" tabindex="0" role="button">'
        '<rect x="14" y="278" width="158" height="94" rx="16"/>'
        '<text x="93" y="310" class="t1">✝️ 海德堡</text>'
        '<text x="93" y="332" class="t2">52 主日 · 129 问</text>'
        '<text x="93" y="352" class="t3">唯一的安慰全景</text></g>'
    )
    h = top_y + total * step_y + 16
    return (
        f'<div class="mmv-flow-wrap"><svg class="mmv-svg mmv-pano-svg" viewBox="0 0 920 {h}" '
        f'role="img" aria-label="海德堡要理问答52主日横向全景思维导图">'
        f'{"".join(edges)}{root}{"".join(nodes)}</svg></div>'
        f'<p class="small muted" style="margin:8px 2px 0">提示：点击全景图中的任意分支节点，即可自动切换至对应「📖 原版排版导图」卡片精读。</p>'
    )


def _wsc_panorama_svg():
    """Preserved panoramic horizontal Bezier mind map showing ALL 31 WSC topics across 4 part hubs."""
    part_meta = [
        ('intro', '🎯 引言', '1–3问', 50, 'i'),
        ('believe', '📘 当信的真理', '4–38问 (11组)', 240, 'd'),
        ('duty1', '📜 道德律与十诫', '39–84问 (12组)', 540, 'g'),
        ('duty2', '🙏 蒙恩之道与祷告', '85–107问 (7组)', 780, 'i'),
    ]
    p_y = {k: y for k, _, _, y, _ in part_meta}
    p_ec = {k: ec for k, _, _, _, ec in part_meta}
    edges = []
    nodes = []
    for k, lbl, rng, y, ec in part_meta:
        edges.append(f'<path class="mmv-edge e-{ec}" d="M174 440 C212 440, 208 {y}, 246 {y}"/>')
        ndc = 'root' if ec == 'i' else ec
        nodes.append(
            f'<g class="mmv-nd nd-{ndc}" data-mm-part-jump="{k}" tabindex="0" role="button">'
            f'<rect x="246" y="{y-24}" width="178" height="48" rx="12"/>'
            f'<text x="335" y="{y-3}" class="t1" style="font-size:13.5px">{lbl}</text>'
            f'<text x="335" y="{y+15}" class="t2" style="font-size:11.5px">{rng}</text></g>'
        )
    step_y = 28
    top_y = 22
    for idx, (pk, qr, chip, ttl, summ, _) in enumerate(WSC_TOPICS):
        y = top_y + idx * step_y
        hy = p_y[pk]
        ec = p_ec[pk]
        ndc = 'root' if ec == 'i' else ec
        edges.append(f'<path class="mmv-edge e-{ec}" d="M424 {hy} C462 {hy}, 466 {y}, 504 {y}" style="stroke-width:1.6"/>')
        nodes.append(
            f'<g class="mmv-nd nd-{ndc}" data-mm-idx-jump="{idx}" tabindex="0" role="button">'
            f'<rect x="504" y="{y-11}" width="400" height="22" rx="6"/>'
            f'<text x="516" y="{y+4}" class="t1" style="text-anchor:start;font-size:11.5px">{esc(chip)} · {esc(summ[:18])}</text></g>'
        )
    root = (
        '<g class="mmv-nd nd-root" data-mm-part-jump="all" tabindex="0" role="button">'
        '<rect x="14" y="392" width="160" height="96" rx="16"/>'
        '<text x="94" y="425" class="t1">👑 威敏小问答</text>'
        '<text x="94" y="447" class="t2">31 专题 · 107 问</text>'
        '<text x="94" y="467" class="t3">荣耀神 · 以祂为乐</text></g>'
    )
    h = top_y + len(WSC_TOPICS) * step_y + 16
    return (
        f'<div class="mmv-flow-wrap"><svg class="mmv-svg mmv-pano-svg" viewBox="0 0 920 {h}" '
        f'role="img" aria-label="威斯敏斯德小要理问答107问横向全景思维导图">'
        f'{"".join(edges)}{root}{"".join(nodes)}</svg></div>'
        f'<p class="small muted" style="margin:8px 2px 0">提示：点击全景图中的任意专题节点，即可自动切换至对应「📖 原版排版导图」卡片精读。</p>'
    )


def _wsc_hc(qr):
    """Choose the Heidelberg Lord's Day corresponding to a WSC topic."""
    preferred={'1–3':1,'4–6':8,'7–8':10,'9–10':9,'32–36':23,'82–84':4,'100–107':45}
    if qr in preferred: return preferred[qr]
    a,b=(int(x) for x in qr.split('–'))
    qs=set(range(a,b+1))
    return max(range(1,53),key=lambda n:(len(qs.intersection(N[n]['wsc'])),-n))


def hc_interactive_mindmap():
    """Heidelberg Catechism v20: Wes3-style 3-Row Control Bar + 3 Views (📖 原版排版导图 | 🌳 横向全景导图 | 🔄 动态流程图)."""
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

  <g class="mmv-nd nd-root" data-mm-part-jump="i" tabindex="0" role="button">
    <rect x="16" y="84" width="180" height="92" rx="16"/>
    <text x="106" y="114" class="t1">✝️ 唯一的安慰</text>
    <text x="106" y="136" class="t2">主日 1 · 第 1–2 问</text>
    <text x="106" y="156" class="t3">属主 · 得赎 · 保守 · 乐活</text>
  </g>
  <g class="mmv-nd nd-m" data-mm-part-jump="m" tabindex="0" role="button">
    <rect x="288" y="18" width="222" height="68" rx="14"/>
    <text x="399" y="45" class="t1">💔 第一部：罪与愁苦</text>
    <text x="399" y="67" class="t2">主日 2–4 · 第 3–11 问（3 主日）</text>
  </g>
  <g class="mmv-nd nd-d" data-mm-part-jump="d" tabindex="0" role="button">
    <rect x="288" y="96" width="222" height="68" rx="14"/>
    <text x="399" y="123" class="t1">✝️ 第二部：人的得救</text>
    <text x="399" y="145" class="t2">主日 5–31 · 第 12–85 问（27 主日）</text>
  </g>
  <g class="mmv-nd nd-g" data-mm-part-jump="g" tabindex="0" role="button">
    <rect x="288" y="174" width="222" height="68" rx="14"/>
    <text x="399" y="201" class="t1">🌿 第三部：感恩回应</text>
    <text x="399" y="223" class="t2">主日 32–52 · 第 86–129 问（21 主日）</text>
  </g>
  <g class="mmv-nd nd-m" data-mm-part-jump="m" tabindex="0" role="button">
    <rect x="602" y="18" width="302" height="68" rx="14"/>
    <text x="753" y="45" class="t1">🪞 律法照罪 · 堕落败坏 · 公义必罚</text>
    <text x="753" y="67" class="t2">爱神爱人却恨 → 亚当背约 → 必须补赎</text>
  </g>
  <g class="mmv-nd nd-d" data-mm-part-jump="d" tabindex="0" role="button">
    <rect x="602" y="96" width="302" height="68" rx="14"/>
    <text x="753" y="123" class="t1">🔑 中保 · 三一 · 称义 · 圣礼 · 钥匙</text>
    <text x="753" y="145" class="t2">真神真人 → 使徒信经 → 唯独因信 → 洗礼圣餐</text>
  </g>
  <g class="mmv-nd nd-g" data-mm-part-jump="g" tabindex="0" role="button">
    <rect x="602" y="174" width="302" height="68" rx="14"/>
    <text x="753" y="201" class="t1">🪨 归正 · 十诫（34–44）· 主祷文（45–52）</text>
    <text x="753" y="223" class="t2">治死旧人活出新人 → 感恩准则 → 祈求赞美</text>
  </g>
</svg>
</div>'''

    # Build 17 original-layout tree-table cards + quick-jump pill chips
    cards = []
    chips = []
    total = len(GROUPS)
    for idx, (pcode, pnm, s_, e_, gtitle) in enumerate(GROUPS):
        c = part(s_)[2]
        rng = f'主日{s_}–{e_}' if s_ != e_ else f'主日{s_}'
        q1 = qrange(D['hc'][s_ - 1])[0]
        q2 = qrange(D['hc'][e_ - 1])[1]
        qr_all = f'{q1}–{q2}问'
        chips.append(
            f'<button type="button" class="mmv-chip pc-{pcode}{" on" if idx==0 else ""}" '
            f'data-mm-idx="{idx}" data-mmp="{pcode}">{esc(rng)} {esc(gtitle)}</button>'
        )
        rows = []
        for n in range(s_, e_ + 1):
            ld = D['hc'][n - 1]
            a, b = qrange(ld)
            qr = f'第{a}–{b}问' if a != b else f'第{a}问'
            pts = []
            for iq, q in enumerate(ld['qas'], 1):
                qclean = re.sub(r'^\d+[．.]\s*问[：:]?', '', q['q']).strip()
                if len(qclean) > 22:
                    qclean = qclean[:21] + '…'
                pts.append(f'<div class="mmt-pt"><span class="mmt-pn">({iq})</span> {esc(qclean)}</div>')
            cores = N[n]['core'][:4]
            bis = ''.join(f'<div class="mmt-bi"><span class="mmt-bi-n">{"①②③④"[i]}</span><span>{hl_text(x)}</span></div>' for i, x in enumerate(cores))
            rows.append(
                f'<tr>'
                f'<td class="mmt-c-thm"><a href="ld/{n:02d}.html" title="直达主日 {n} 正文与精讲">{f'<span class="mmt-ldpill">主日 {n} · {qr}</span>' if s_ != e_ else ''}{esc(N[n]["t"])}</a><div class="mmt-ksub">{hl_text(N[n]["k"])}</div></td>'
                f'<td class="mmt-c-pts">{"".join(pts)}</td>'
                f'<td class="mmt-c-ov"><div class="mmb-wrap">{SVG_BRACE_L}<div class="mmb-list">{bis}</div></div></td>'
                f'</tr>'
            )
        cards.append(
            f'<div class="mmt-card" id="hc-mm-g{idx+1:02d}" data-mm-card="{idx}" data-mmp="{pcode}" style="--c:{c}">'
            f'<div class="mmt-card-hd mmt-sub">'
            f'<span class="mmt-hd-title">主日 {s_}{f"–{e_}" if s_ != e_ else ""}（第 {q1}{f"–{q2}" if q1 != q2 else ""} 问） · {esc(gtitle)}</span>'
            f'<a class="mmt-hd-link" href="ld/{s_:02d}.html">第 {s_} 主日原文 →</a>'
            f'</div>'
            f'<div class="mmt-scroll"><table class="mmt-tbl mmt-hc">'
            f'<thead><tr><th class="th-thm">主 题</th><th class="th-pts">要 点</th><th class="th-ov">概 况</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>'
            f'</div>'
        )

    title_bar = (
        '<div class="mmv-head">'
        '<div class="mmv-head-t">《海德堡要理问答》主题 · 概况</div>'
        '<div class="mmv-head-sub">终极精修一版（整合 07b12 / 07b13 · 保留原版真大括号色块排版（三栏去冗余：主题｜要点｜概况） · 点击主日直达正文 · 同步保留横向全景导图与动态流程图）</div>'
        '</div>'
    )
    row1 = (
        '<div class="mmv-r1">'
        '<div class="mmv-views" role="tablist">'
        '<button type="button" class="on" data-mm-view="orig">📖 原版排版导图</button>'
        '<button type="button" data-mm-view="pano">🌳 横向全景导图</button>'
        '<button type="button" data-mm-view="flow">🔄 动态流程图</button>'
        '</div>'
        '<div class="mmv-stepper">'
        '<button type="button" data-mm-prev>◀ 上一图</button>'
        f'<span class="mmv-cnt" data-mm-cnt>1 / {total}</span>'
        '<button type="button" data-mm-next>下一图 ▶</button>'
        '<button type="button" class="mmv-focus-btn" data-mm-focus>📌 单图聚焦</button>'
        '</div></div>'
    )
    row2 = (
        '<div class="mmv-r2" role="tablist">'
        '<button type="button" class="on" data-mmf="all">全部 17 组（52主日·129问）</button>'
        '<button type="button" data-mmf="i">💜 引言（主日1）</button>'
        '<button type="button" data-mmf="m">💔 第一部分 · 人的愁苦（主日2–4）</button>'
        '<button type="button" data-mmf="d">✝️ 第二部分 · 人的得救（主日5–31）</button>'
        '<button type="button" data-mmf="g">🌿 第三部分 · 感恩（主日32–52）</button>'
        '</div>'
    )
    row3 = f'<div class="mmv-r3">{"".join(chips)}</div>'

    return (
        f'<div class="mmv-box reveal" id="hc-mindmap" data-mm-root="hc" data-mm-total="{total}">'
        f'{title_bar}<div class="mmv-ctrl">{row1}{row2}{row3}</div>'
        f'<div class="mmv-pane on" data-mm-pane="orig"><div class="mmt-stack">{"".join(cards)}</div></div>'
        f'<div class="mmv-pane" data-mm-pane="pano">{_hc_panorama_svg()}</div>'
        f'<div class="mmv-pane" data-mm-pane="flow">{flow_svg}</div>'
        f'</div>'
    )


def wsc_interactive_mindmap():
    """WSC v20: Wes3-style 3-Row Control Bar + 3 Views (📖 原版排版导图 | 🌳 横向全景导图 | 🔄 动态流程图)."""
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

  <g class="mmv-nd nd-root" data-mm-part-jump="intro" tabindex="0" role="button">
    <rect x="16" y="70" width="198" height="104" rx="16"/>
    <text x="115" y="102" class="t1">👑 荣耀神 · 以祂为乐</text>
    <text x="115" y="125" class="t2">引言 · 第 1–3 问</text>
    <text x="115" y="147" class="t3">唯一准则：新旧约圣经</text>
  </g>
  <g class="mmv-nd nd-d" data-mm-part-jump="believe" tabindex="0" role="button">
    <rect x="296" y="20" width="236" height="84" rx="14"/>
    <text x="414" y="52" class="t1">📘 第一部：当信的真理</text>
    <text x="414" y="76" class="t2">第 4–38 问（11 专题）</text>
  </g>
  <g class="mmv-nd nd-g" data-mm-part-jump="duty1" tabindex="0" role="button">
    <rect x="296" y="140" width="236" height="84" rx="14"/>
    <text x="414" y="172" class="t1">🌿 第二部：当尽的本分</text>
    <text x="414" y="196" class="t2">第 39–107 问（19 专题）</text>
  </g>
  <g class="mmv-nd nd-d" data-mm-part-jump="believe" tabindex="0" role="button">
    <rect x="618" y="20" width="286" height="84" rx="14"/>
    <text x="761" y="50" class="t1">神论 · 预旨 · 创造护理 · 堕落</text>
    <text x="761" y="74" class="t2">基督三重职分 · 圣灵恩召 · 今生与死后益处</text>
  </g>
  <g class="mmv-nd nd-g" data-mm-part-jump="duty2" tabindex="0" role="button">
    <rect x="618" y="140" width="286" height="84" rx="14"/>
    <text x="761" y="170" class="t1">十诫（45–81）· 刑罚 · 悔改信心</text>
    <text x="761" y="194" class="t2">蒙恩之道：圣言 · 洗礼圣餐 · 主祷文</text>
  </g>
</svg>
</div>'''

    part_color = {'intro': 'var(--grat)', 'believe': 'var(--deliv)', 'duty1': 'var(--grat)', 'duty2': 'var(--intro)'}
    part_label = {'intro': '🎯 引言', 'believe': '📘 第一部分', 'duty1': '📜 第二部分(上)', 'duty2': '🙏 第二部分(下)'}
    chips = []
    cards = []
    total = len(WSC_TOPICS)
    for idx, (pk, qr, chip, ttl, summ, items) in enumerate(WSC_TOPICS):
        c = part_color[pk]
        chips.append(
            f'<button type="button" class="mmv-chip pc-{pk}{" on" if idx==0 else ""}" '
            f'data-mm-idx="{idx}" data-mmp="{pk}">{esc(chip)}</button>'
        )
        rows = []
        for qno, topic, blbl, subs in items:
            bis = ''.join(f'<div class="mmt-bi"><span>{hl_text(x)}</span></div>' for x in subs)
            rows.append(
                f'<tr>'
                f'<td class="mmt-c-wthm"><span class="mmt-qpill">第 {esc(qno)} 问</span>{hl_text(topic)}</td>'
                f'<td class="mmt-c-ov"><div class="mmb-wrap"><span class="mmb-lbl">{esc(blbl)}</span>{SVG_BRACE_L}<div class="mmb-list">{bis}</div></div></td>'
                f'</tr>'
            )
        cards.append(
            f'<div class="mmt-card" id="wsc-mm-s{idx+1:02d}" data-mm-card="{idx}" data-mmp="{pk}" style="--c:{c}">'
            f'<div class="mmt-card-hd mmt-sub">'
            f'<span class="mmt-hd-title">{esc(ttl)} · 第 {esc(qr)} 问</span>'
            f'<a class="mmt-hd-link" href="ld/{_wsc_hc(qr):02d}.html">对照海德堡第 {_wsc_hc(qr)} 主日 →</a>'
            f'</div>'
            f'<div class="mmt-scroll"><table class="mmt-tbl mmt-wsc">'
            f'<thead><tr><th class="th-pts">主 题</th><th class="th-ov">概 况</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>'
            f'</div>'
        )

    title_bar = (
        '<div class="mmv-head">'
        '<div class="mmv-head-t">《威斯敏斯德小要理问答》主题 · 概况</div>'
        '<div class="mmv-head-sub">终极精修一版（整合 09b15 / 09b16 / 09b17 · 保留原版绿标真大括号色块排版（两栏去冗余：主题｜概况） · 31 专题 107 问全景覆盖）</div>'
        '</div>'
    )
    row1 = (
        '<div class="mmv-r1">'
        '<div class="mmv-views" role="tablist">'
        '<button type="button" class="on" data-mm-view="orig">📖 原版排版导图</button>'
        '<button type="button" data-mm-view="pano">🌳 横向全景导图</button>'
        '<button type="button" data-mm-view="flow">🔄 动态流程图</button>'
        '</div>'
        '<div class="mmv-stepper">'
        '<button type="button" data-mm-prev>◀ 上一图</button>'
        f'<span class="mmv-cnt" data-mm-cnt>1 / {total}</span>'
        '<button type="button" data-mm-next>下一图 ▶</button>'
        '<button type="button" class="mmv-focus-btn" data-mm-focus>📌 单图聚焦</button>'
        '</div></div>'
    )
    row2 = (
        '<div class="mmv-r2" role="tablist">'
        '<button type="button" class="on" data-mmf="all">全部 31 专题（107问）</button>'
        '<button type="button" data-mmf="intro">🎯 引言 · 人生目的与圣经准则</button>'
        '<button type="button" data-mmf="believe">📘 第一部分 · 我们当信什么</button>'
        '<button type="button" data-mmf="duty1">📜 第二部分(上) · 道德律与十条诫命</button>'
        '<button type="button" data-mmf="duty2">🙏 第二部分(下) · 得救之法 · 蒙恩之道 · 主祷文</button>'
        '</div>'
    )
    row3 = f'<div class="mmv-r3">{"".join(chips)}</div>'

    return (
        f'<div class="mmv-box reveal" id="wsc-mindmap" data-mm-root="wsc" data-mm-total="{total}">'
        f'{title_bar}<div class="mmv-ctrl">{row1}{row2}{row3}</div>'
        f'<div class="mmv-pane on" data-mm-pane="orig"><div class="mmt-stack">{"".join(cards)}</div></div>'
        f'<div class="mmv-pane" data-mm-pane="pano">{_wsc_panorama_svg()}</div>'
        f'<div class="mmv-pane" data-mm-pane="flow">{flow_svg}</div>'
        f'</div>'
    )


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
  <g class="mmv-nd nd-d"><rect x="254" y="166" width="256" height="72" rx="14"/><text x="382" y="195" class="t1">📘 当信的真理（第 4–38 问）</text><text x="382" y="217" class="t2">神论·预旨·创造护理·堕落·基督与圣灵</text></g>
  <g class="mmv-nd nd-g"><rect x="568" y="166" width="336" height="72" rx="14"/><text x="736" y="195" class="t1">🌿 当尽的本分（第 39–107 问）</text><text x="736" y="217" class="t2">十诫（45–81）· 悔改信心 · 蒙恩之道（圣言·圣礼·主祷文）</text></g>
</svg>
</div>
<div class="grid g2" style="margin-top:12px">
  <div class="card pan core"><p><b>欧陆改革宗视角（海德堡）：</b>以第一人称「我」的牧养安慰切入，按罗马书「罪 → 恩 → 谢」展开，把十诫放在「得救后的感恩」中，凸显律法的第三功用，全年 52 主日循环宣讲。</p></div>
  <div class="card pan cov"><p><b>长老会改革宗视角（威敏小问答）：</b>以客观精确的神学定义切入，先立「荣耀神、以祂为乐」的人生目的，再分「当信的真理」与「当尽的本分」，把圣言、圣礼、祷告统合为外在蒙恩之道。</p></div>
</div>
</div>'''

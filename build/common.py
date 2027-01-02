import json,re,html,os,sys
sys.path.insert(0,os.path.dirname(__file__))
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE=os.path.join(ROOT,'site')
D=json.load(open(os.path.join(ROOT,'data.json')))
SER=json.load(open(os.path.join(ROOT,'sermons.json')))
from notes1 import N as _a; from notes2 import N as _b; from notes3 import N as _c
N={**_a,**_b,**_c}
VERSION='v16'; DATE='2027-01-01'
REPO='heidelberg-catechism-52-lorddays-GROKstudy'
CCI='https://ccifellowship.org'
def esc(s): return html.escape(s,quote=True)
def part(n):
    if n==1: return ('i','引言','var(--intro)','💜')
    if n<=4: return ('m','第一部 罪与愁苦','var(--misery)','💔')
    if n<=31: return ('d','第二部 得救','var(--deliv)','✝️')
    return ('g','第三部 感恩','var(--grat)','🌿')
GROUPS=[('i','引言',1,1,'唯一的安慰'),('m','第一部',2,2,'律法的镜子'),('m','第一部',3,3,'创造与堕落'),('m','第一部',4,4,'神的公义'),
 ('d','第二部',5,7,'中保与真信心'),('d','第二部',8,8,'三位一体'),('d','第二部',9,10,'父神与创造'),('d','第二部',11,19,'子神与救赎'),('d','第二部',20,22,'圣灵与成圣'),
 ('d','第二部',23,24,'因信称义'),('d','第二部',25,25,'圣言与圣礼'),('d','第二部',26,27,'圣洗礼'),('d','第二部',28,30,'圣餐'),('d','第二部',31,31,'天国钥匙'),
 ('g','第三部',32,33,'感恩与归正'),('g','第三部',34,44,'十诫'),('g','第三部',45,52,'主祷文')]
def qnum(q): return int(re.match(r'(\d+)',q['q']).group(1))
def qrange(ld):
    ns=[qnum(q) for q in ld['qas']]; return (ns[0],ns[-1])
BC={a['n']:a for a in D['bc']}
CDS={s['sec']:s for s in D['cd']}
SECMAP=[('第三、四项','section3-4'),('第一项','section1'),('第二项','section2'),('第五项','section5')]
def parse_cd(s):
    sec=None
    for k,v in SECMAP:
        if s.startswith(k): sec=v;break
    arts=CDS[sec]['arts']; res=[]
    rest=s.split('教义',1)[1]
    m=re.findall(r'第([\d、\-]+)条',rest.replace('错谬反驳第','X'))
    for grp in m:
        for piece in grp.split('、'):
            if '-' in piece:
                a,b=piece.split('-'); res+=list(range(int(a),int(b)+1))
            else: res.append(int(piece))
    found=[a for a in arts if a['n'] in res and a['title']!='错谬反驳']
    if '错谬反驳' in rest:
        found+= [a for a in arts if a['title']=='错谬反驳']
    return sec,CDS[sec]['title'],found
WSC_EN={1:"Q. 1. What is the chief end of man? A. Man’s chief end is to glorify God, and to enjoy him forever.",
20:"Q. 20. Did God leave all mankind to perish in the estate of sin and misery? A. God having, out of his mere good pleasure, from all eternity, elected some to everlasting life, did enter into a covenant of grace, to deliver them out of the estate of sin and misery, and to bring them into an estate of salvation by a redeemer.",
33:"Q. 33. What is justification? A. Justification is an act of God’s free grace, wherein he pardoneth all our sins, and accepteth us as righteous in his sight, only for the righteousness of Christ imputed to us, and received by faith alone.",
86:"Q. 86. What is faith in Jesus Christ? A. Faith in Jesus Christ is a saving grace, whereby we receive and rest upon him alone for salvation, as he is offered to us in the gospel.",
92:"Q. 92. What is a sacrament? A. A sacrament is an holy ordinance instituted by Christ; wherein, by sensible signs, Christ, and the benefits of the new covenant, are represented, sealed, and applied to believers.",
12:"Q. 12. What special act of providence did God exercise toward man in the estate wherein he was created? A. When God had created man, he entered into a covenant of life with him, upon condition of perfect obedience; forbidding him to eat of the tree of the knowledge of good and evil, upon pain of death."}
LOGO='<svg class="logo" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#a78bfa"/><stop offset=".5" stop-color="#60a5fa"/><stop offset="1" stop-color="#34d399"/></linearGradient></defs><rect x="4" y="4" width="56" height="56" rx="16" fill="url(#lg)"/><path d="M32 13v38M20 25h24" stroke="#fff" stroke-width="6" stroke-linecap="round"/><circle cx="32" cy="51" r="0"/></svg>'

from notes5 import KQ,T
from bs4 import BeautifulSoup, NavigableString
NAV_GROUPS=[
 ('①','📖','HB',[
  ('1.1','index.html','📅','52 主日总览','纯精华 · 52主日与129问速查'),
  ('1.2','analysis.html','📊','52 主日分析','唯一安慰 · 罪恩谢 · 词频与圣约链'),
  ('1.3','essence.html','💎','本质核心','一项认信 · 一条圣约 · 一种救恩'),
  ('1.4','bible.html','🌍','圣经与圣约','四幕剧 · 圣约链 · 书卷统计'),
 ]),
 ('②','🧩','专题',[
  ('2.1','topics.html','🧩','专题总览','14个专题 · 圣经与圣约线索'),
  ('2.2','topic-land.html','🌍','地','伊甸 · 应许之地 · 新天新地'),
  ('2.3','topic-family.html','👨‍👩‍👧','家族','家谱 · 圣约在家庭传承'),
  ('2.4','topic-seedline.html','🌱','血脉','应许后裔代代相传'),
  ('2.5','topic-two.html','⚖️','二分','行为与恩典 · 两亚当 · 律法福音'),
  ('2.6','topic-seed.html','🐍','女人后裔与蛇的后裔','两条线的争战与得胜'),
  ('2.7','topic-forty.html','🔢','40','圣经中的四十与计数图'),
  ('2.8','topic-kingdom.html','👑','王国','神的国 · 已经与尚未'),
  ('2.9','topic-adam.html','🧬','从亚当到基督','路加与马太两份家谱'),
  ('2.10','topic-comfort.html','💗','苦难与安慰','唯一安慰 · 罪恩谢展开'),
  ('2.11','topic-people.html','🧑‍🤝‍🧑','重要人物','圣经与改教关键人物'),
  ('2.12','topic-law.html','🪨','十诫与律法','律法三重功用 · 感恩准则'),
  ('2.13','topic-prayer.html','🙏','主祷文与祷告','感恩首要部分 · 六项祈求'),
  ('2.14','topic-sacraments.html','💧','圣礼：洗礼与圣餐','恩约记号印证 · 四派对照'),
  ('2.15','topic-charts.html','📊','各类图谱','全站时间线 · 流程 · 导图索引'),
 ]),
 ('③','🗺️','背景',[
  ('3.1','history.html','🏰','历史地理','1563海德堡与改教背景'),
  ('3.2','maps.html','🗺️','历史地图集','16组示意图与多源实时地图'),
  ('3.3','maps-creeds.html','⛪','普世信经地理','尼西亚 · 迦克墩 · 早期教会'),
  ('3.4','maps-pfalz.html','🏰','普法尔茨与海德堡','选侯腓特烈三世与1563'),
  ('3.5','maps-reformation.html','🔥','改教与作者','乌尔西努与俄利维亚努'),
  ('3.6','maps-netherland.html','🌷','尼德兰与多特','1618–1619多特大会'),
  ('3.7','maps-spread.html','🌐','译本与今日','全球传播与中文译本'),
  ('3.8','geo-bible.html','🏜️','圣经地理','圣经地理总览与地图'),
  ('3.9','geo-covenant.html','📜','圣约之路','从吾珥到迦南与锡安'),
  ('3.10','geo-gospel.html','✝️','福音与使徒','基督生平与保罗旅程'),
 ]),
 ('④','📜','相信',[
  ('4.1','texts/index.html','📜','原文中心','三项联合信条与三大信经'),
  ('4.2','texts/hc.html','📜','海德堡要理问答','52主日129问逐字原文'),
  ('4.3','texts/bc.html','🛡️','比利时信条','37条逐字原文'),
  ('4.4','texts/cd.html','🌷','多特信经','五项教义与错谬反驳'),
  ('4.5','texts/creeds.html','⛪','三大普世信经','使徒 · 尼西亚 · 亚他那修'),
  ('4.6','compare.html','⚖️','三项信条对比','交叉对照与独有重点'),
 ]),
 ('⑤','🧠','记忆',[
  ('5.1','memory.html','🧠','速记中心','骨架 · 口诀 · 卡片 · 测验 · 朗读'),
  ('5.2','search.html','🔎','全文搜索','跨全站即时检索'),
  ('5.3','marks.html','🖍️','标记体系','12套标记体系 × 12套配色'),
 ]),
 ('⑥','📚','资料',[
  ('6.1','sources.html','🔗','资料与说明','来源 · 参考书目 · 校验说明'),
  ('6.2','changelog.html','🆕','版本更新','v1–v16演进记录'),
 ]),
]
NAV=[(it[1],it[2],it[3]) for _,_,_,items in NAV_GROUPS for it in items]
GNAV=[(it[1],f'{it[2]} {it[3]}') for _,_,_,items in NAV_GROUPS for it in items]

# ---------- v4: ONE canonical title + icon table for all 52 Lord's Days ----------
LDI={1:'✝️',2:'🪞',3:'🍎',4:'⚖️',5:'🤝',6:'👑',7:'🔑',8:'🔺',9:'🌍',10:'🛡️',11:'🌟',12:'🫒',13:'👶',14:'🌱',15:'🩸',16:'⚰️',17:'🌅',18:'☁️',19:'🏛️',20:'🕊️',21:'⛪',22:'🌄',23:'📜',24:'🎁',25:'📖',26:'💧',27:'👪',28:'🍞',29:'🍷',30:'🚫',31:'🗝️',32:'🌿',33:'🔄',34:'🪨',35:'🗿',36:'🗣️',37:'🤚',38:'🕯️',39:'👨‍👩‍👧',40:'❤️‍🩹',41:'💍',42:'💰',43:'🗨️',44:'💭',45:'🙏',46:'👨‍👧',47:'✨',48:'🏰',49:'🧭',50:'🌾',51:'🤲',52:'⚔️'}
def ld_title(n): return N[n]['t']
def ld_label(n): return f'{LDI[n]} 主日{n} · {N[n]["t"]}'
PARTS=[('i','💜','引言','唯一的安慰',1,1),('m','💔','第一部','罪与愁苦',2,4),('d','✝️','第二部','得救',5,31),('g','🌿','第三部','感恩',32,52)]
def part_label(k):
    for kk,ic,a,b,s,e in PARTS:
        if kk==k: return f'{ic} {a} · {b}（主日{s}–{e}）' if s!=e else f'{ic} {a} · {b}（主日{s}）'
SUBI={'子神和我们的得赎':'🩸','圣灵神和我们的成圣':'🕊️','我们得称为义':'⚖️','圣言与圣礼':'📖','圣洗礼':'💧','圣餐':'🍞','十诫':'🪨','祷告':'🙏'}
BCG=[(1,1,'论神','👁️'),(2,7,'论启示与圣经','📖'),(8,11,'论三位一体','🔺'),(12,13,'论创造与护理','🌍'),(14,15,'论人与罪','🍎'),(16,17,'论拣选与应许','🌟'),(18,21,'论基督','✝️'),(22,26,'论救恩','🎁'),(27,32,'论教会','⛪'),(33,35,'论圣礼','💧'),(36,36,'论政府','🏛️'),(37,37,'论末后审判','⚖️')]
def bc_icon(k): return next(i for s,e,t,i in BCG if s<=k<=e)
CDI={'section1':'🌟','section2':'🩸','section3-4':'🔄','section5':'🛡️'}
def art_short(t): return re.sub(r'^第[一二三四五六七八九十]+条\s*','',t)
CN='一二三四五六七八九十'
def cnum(i):
    if i<=10: return CN[i-1]
    if i<20: return '十'+CN[i-11]
    return CN[i//10-1]+'十'+(CN[i%10-1] if i%10 else '')
def sec(id,ico,title,inner,cls=''):
    title=re.sub(r'^[一二三四五六七八九十]+、','',title)
    return f'<section class="sec {cls}"><h2 id="{id}"><span class="ico">{ico}</span>{title}</h2>{inner}</section>'
def hh(lv,id_,ico,title):
    """h2/h3/h4 with icon; number() maps them to TOC levels 1/2/3."""
    tag={1:'h2',2:'h3',3:'h4'}[lv]
    ic=f'<span class="ico">{ico}</span>' if ico else ''
    return f'<{tag} id="{id_}">{ic}{title}</{tag}>'
# ---------- marking system ----------
MD=[(r'\*\*(.+?)\*\*','mk-b'),(r'==(.+?)==','mk-k'),(r'~~(.+?)~~','mk-w'),(r'__(.+?)__','mk-u'),(r'::(.+?)::','mk-d'),(r'!!(.+?)!!','mk-r'),(r'@@(.+?)@@','mk-p'),(r'##(.+?)##','mk-l'),(r'%%(.+?)%%','mk-t'),(r'\^\^(.+?)\^\^','mk-bg'),(r';;(.+?);;','mk-e'),(r'\[\[(.+?)\]\]','mk-box'),(r'\+\+(.+?)\+\+','mk-band')]
def md(s):
    s=esc(s)
    for pat,c in MD: s=re.sub(pat,lambda m:f'<span class="{c}">{m.group(1)}</span>',s)
    return s
# ---------- v15: Continental Reformed semantic annotator (6 semantic categories, 0 text alteration) ----------
SEM_TERMS = (
    # 1. mk-core: 本质核心 / 神学枢轴
    [(w, 'mk mk-core') for w in [
        '唯独恩典','唯独信心','唯独基督','唯独圣经','唯一的安慰','信实的救主耶稣基督','救主耶稣基督',
        '完全偿还了我一切的罪债','完全偿还','白白地','白白','因信称义','唯独因信称义','称义','成圣','重生','收养',
        '三位一体','真神真人','神人二性','唯一的中保','唯一中保','中保','神的主权','神的荣耀','荣耀神',
        '真信心','圣灵保证','确保我得到永生','永生','得救的确据','救恩','代赎','归算','救赎主','大先知','大祭司','君王',
        '三重职分','律法的第三功用','蒙恩管道','天国的钥匙','教会纪律','身体复活','道成肉身','护理','预定','拣选',
        '神的形像','公义和圣洁','赦罪','平安','安慰','真神','永活的神','全能的父','独生子','圣灵'
    ]] +
    # 2. mk-cov: 圣约·基督·救赎关键概念
    [(w, 'mk mk-cov') for w in [
        '恩典之约','行为之约','工作之约','生命之约','救赎之约','圣约','盟约元首','盟约记号','盟约','记号与印记','记号与印证',
        '应许的后裔','女人的后裔','蛇的后裔','应许之地','应许','后裔','宝血','十字架','十架','流血','复活','升天','再来','代求',
        '洗礼','圣洗礼','圣餐','割礼','逾越节','圣礼','福音','新天新地','神的国','天国','教会','圣徒相通','降在阴间',
        '属灵的同在','神的帐幕','西奈山','伊甸','亚伯拉罕之约','大卫之约','新约','旧约'
    ]] +
    # 3. mk-warn: 对照·否定·警诫词
    [(w, 'mk mk-warn') for w in [
        '不属于我自己','脱离魔鬼一切的权势','魔鬼一切的权势','罪与愁苦','罪恶与愁苦','绝不能','决不能','断乎不可',
        '并非','不是……乃是','罗马天主教','罗马教','特伦托','重洗派','路德宗','路德派','亚米念','阿民念','抗辩派',
        '伯拉纠','苏西尼','亚流','变质说','同质说','弥撒','普救论','完美主义','律法主义','反律主义','神秘主义','自由主义',
        '偶像崇拜','背约','堕落','咒诅','刑罚','原罪','败坏','试探','凶恶','虚妄','假神','定罪'
    ]] +
    # 4. mk-action: 感恩·回应·生活实践
    [(w, 'mk mk-action') for w in [
        '甘心乐意地为他而活','甘心乐意','诚心感恩','真心悔改','治死旧人','活出新人','好行为','感恩','悔改','归正',
        '遵行十诫','顺服','祷告','敬拜','爱神','爱邻舍','彼此相爱','宣讲福音','传扬福音','荣神益人','省察己心','谦卑'
    ]] +
    # 5. mk-struct: 结构与层次词
    [(w, 'mk mk-struct') for w in [
        '第一件','第二件','第三件','三件事','第一部','第二部','第三部','第一','第二','第三','第四','第五','第六',
        '首先','其次','最后','一方面','另一方面','总纲','根基','果子','三重','两面','两块法版','序言','结语','颂荣','阿们'
    ]] +
    # 6. mk-logic: 逻辑连接词
    [(w, 'mk mk-logic') for w in [
        '因此','所以','故此','然而','可是','不过','因为','既然','唯独','惟独','借着','藉着','以致','免得','正如','照样',
        '虽然','不仅','而且','非但','反而','并且','的确','实在','于是','从而','换言之','就是说','也就是说','而是','乃是'
    ]]
)
# deduplicate keeping first (highest priority)
_SEM_MAP = {}
for _w, _c in SEM_TERMS:
    _SEM_MAP.setdefault(_w, _c)
SEM_RE = re.compile('|'.join(sorted((re.escape(w) for w in _SEM_MAP), key=len, reverse=True)))
REFRE = re.compile(r'(?<![\u4e00-\u9fa5])(?:创|出|利|民|申|书|士|得|撒上|撒下|王上|王下|代上|代下|拉|尼|斯|伯|诗|箴|传|歌|赛|耶|哀|结|但|何|珥|摩|俄|拿|弥|鸿|哈|番|该|亚|玛|太|可|路|约|徒|罗|林前|林后|加|弗|腓|西|帖前|帖后|提前|提后|多|门|来|雅|彼前|彼后|约壹|约贰|约叁|犹|启)\s?\d+[:：]\d+(?:[\-–,，]\d+)*')
SKIP_ANC = {'refs','srcdetails','cmap','stops','rtl','lmbar','ldlinks','tlm','sortq','clozebox','creed','fc','verb','co-gold','tbl','chip','mn','src','toc','gnav','nomk','legend','mermaid','tools','opt','ld','tabs','srcbox','src-common','src-list'}
def _skip(el):
    for p in el.parents:
        if p.name in ('a','h1','h2','h3','h4','script','style','svg','button','summary','blockquote','code','mark'): return True
        c = p.get('class') or []
        if any(x in SKIP_ANC or x.startswith('mk-') or x == 'mk' for x in c): return True
    return False
HIST_ON = [True]
def automark(soup):
    main = soup
    # Annotate all substantive study paragraphs, list items, callouts, AND Q&A answers (never mutating text, only wrapping phrases)
    for blk in main.select('.pan p, .pan li, .card > p, .card li, .tl .card p, .co, .qa .a p, .reading p, .tpsec p, .tpsec li'):
        if _skip(blk) and not ('co' in (blk.get('class') or [])): continue
        used = set()
        cat_cnt = {'mk-core':0, 'mk-cov':0, 'mk-warn':0, 'mk-action':0, 'mk-struct':0, 'mk-logic':0}
        # Budget per block: balanced, rich, never cluttered
        BUDGET = {'mk-core':3, 'mk-cov':2, 'mk-warn':2, 'mk-action':2, 'mk-struct':2, 'mk-logic':3}
        for tn in list(blk.find_all(string=True)):
            if not isinstance(tn, NavigableString) or _skip(tn): continue
            if tn.parent is not blk and any((x.startswith('mk-') or x == 'mk') for x in (tn.parent.get('class') or [])): continue
            s = str(tn)
            if len(s.strip()) < 2: continue
            out = []; pos = 0; changed = False
            matches = sorted(
                [('r', m) for m in REFRE.finditer(s)] + [('s', m) for m in SEM_RE.finditer(s)],
                key=lambda x: (x[1].start(), -(x[1].end() - x[1].start()))
            )
            for kind, m in matches:
                if m.start() < pos: continue
                w = m.group(0)
                if kind == 'r':
                    c = 'mk-ref'
                else:
                    # v16: strict word-boundary guards to prevent substring mis-marking
                    nxt = s[m.end():m.end()+2]
                    prv = s[max(0, m.start()-2):m.start()]
                    if w == '中保' and nxt[:1] in ('存','护','留','证','持','守'): continue
                    if w == '基督' and nxt[:1] in ('徒','教'): continue
                    if w == '约' and nxt[:1] in ('主','公','百','千','万','有','占','莫','略','定'): continue
                    if w == '教会' and prv.endswith('天主'): continue
                    if w == '圣灵' and nxt[:1] in ('感','恩') and False: continue
                    if w == '平安' and nxt[:1] in ('夜',): continue
                    if w == '安慰' and prv.endswith('假'): continue
                    if w in ('第一','第二','第三','第四','第五','第六') and nxt[:1] in ('天','日','年','月','次','章','节','卷','代','位','个','回','步','层'): continue
                    c = _SEM_MAP[w]
                    cat = c.split()[-1]
                    if w in used or cat_cnt[cat] >= BUDGET[cat]: continue
                    used.add(w); cat_cnt[cat] += 1
                out.append(esc(s[pos:m.start()]))
                out.append(f'<span class="{c}">{esc(w)}</span>')
                pos = m.end(); changed = True
            if changed:
                out.append(esc(s[pos:]))
                frag = BeautifulSoup(''.join(out), 'html.parser')
                tn.replace_with(frag)
def number(soup):
    els=[]
    for el in soup.find_all(True):
        if el.has_attr('data-lv'):
            # v11: TOC is 3 levels; h2/h3/h4 map to 1/2/3. Cap anything deeper.
            try:
                lv=int(el['data-lv'])
                if el.name=='h2': el['data-lv']='1'
                elif el.name=='h3': el['data-lv']='2'
                elif el.name=='h4': el['data-lv']='3'
                elif lv>3: el['data-lv']='3'
            except ValueError:
                pass
            els.append(el); continue
        if el.name in ('h2','h3','h4'):
            # v11: headings inside .art / details / summary belong in the TOC.
            # Only skip chrome in the site header, aside, footer, or a naked hero h1 sibling.
            if el.find_parent(['header','aside','footer']): continue
            el['data-lv']={'h2':'1','h3':'2','h4':'3'}[el.name]; els.append(el)
    c=[0,0,0,0,0]
    for i,el in enumerate(els):
        lv=int(el['data-lv'])
        if not el.get('id'): el['id']=f's{i}'
        if el.has_attr('data-nonum') and lv>1:
            for j in range(lv-1,5): c[j]=0 if j>=lv else c[j]
            continue
        c[lv-1]+=1
        for j in range(lv,5): c[j]=0
        if el.has_attr('data-fix'): c[lv-1]=int(el['data-fix'])
        if lv==1: no=cnum(c[0])+'、'
        elif el.has_attr('data-fix'): no=f"{c[lv-1]}."
        else: no='.'.join(str(x) for x in c[1:lv])+('.' if lv==2 else '')
        el['data-no']=no
        if el.name in ('h2','h3','h4') and not el.has_attr('data-nonum'):
            hn=soup.new_tag('span',attrs={'class':'hn'}); hn.string=no
            ico=el.find('span',class_='ico',recursive=False)
            if ico: ico.insert_after(hn)
            else: el.insert(0,hn)
def _noauto(el):
    for p in el.parents:
        c=p.get('class') or []
        if p.name in ('header','aside','footer','summary','a','details') or any(x in ('fc','quiz','qa','hero','art','nolv','pager') for x in c): return True
    return False

# ===== v6: theme-ify hardcoded colours (SVG presentation attrs + inline styles → CSS variables) =====
HEXVAR={'#a78bfa':'var(--intro)','#fb7185':'var(--misery)','#60a5fa':'var(--deliv)','#34d399':'var(--grat)','#fbbf24':'var(--gold)','#facc15':'var(--key)',
 '#2dd4bf':'var(--teal)','#f59e0b':'var(--gold)','#c084fc':'var(--intro)','#0b1020':'var(--ink)','#1e293b':'var(--card2)','#fde68a':'var(--gold)','#e2e8f0':'var(--fg)'}
_HX=re.compile(r'#[0-9a-fA-F]{6}\b')
_TAG=re.compile(r'<(svg|g|rect|circle|path|text|tspan|polygon|polyline|line|ellipse|stop|a|div|span|li|td|th|section|h2|h3|b)\b([^<>]*?)(/?)>',re.S)
_ATTR=re.compile(r'\s(fill|stroke|stop-color)="(#[0-9a-fA-F]{3,6})"')
def _fix_tag(m):
    tag,attrs,sl=m.group(1),m.group(2),m.group(3)
    add=[]
    def ra(a):
        k,v=a.group(1),a.group(2).lower()
        if tag in('svg','g','rect','circle','path','text','tspan','polygon','polyline','line','ellipse','stop'):
            if v in HEXVAR: add.append(f'{k}:{HEXVAR[v]}'); return ''
            if v=='#fff' and k=='fill' and tag in('text','tspan'): add.append('fill:var(--ink)'); return ''
        return a.group(0)
    attrs=_ATTR.sub(ra,attrs)
    if 'style="' in attrs:
        attrs=re.sub(r'style="([^"]*)"',lambda x:'style="'+_HX.sub(lambda h:HEXVAR.get(h.group(0).lower(),h.group(0)),x.group(1))+(';'+';'.join(add) if add else '')+'"',attrs,count=1)
    elif add: attrs+=' style="'+';'.join(add)+'"'
    return f'<{tag}{attrs}{sl}>'
def themeify(html):
    html=html.replace(' filter="url(#gl)"','')
    return _TAG.sub(_fix_tag,html)
def post(body):
    from refs import link_srefs
    soup=BeautifulSoup(body,'html.parser')
    number(soup); automark(soup); link_srefs(soup)
    return str(soup)
LEGEND_ITEMS=[('<span class="mk-p">人物</span>','人物'),('<span class="mk-l">地点</span>','地点'),('<span class="mk-t">1563年</span>','年代'),('<span class="mk-k">高亮</span>','核心词句'),('<span class="mk-b">粗体金</span>','重点'),('<span class="mk-u">蓝实线</span>','定义 / 术语'),('<span class="mk-w">橙波浪</span>','难点'),('<span class="mk-d">红虚线</span>','对比 / 错误立场'),('<span class="mk-r">红字</span>','警示'),('<span class="mk-ref">罗8:28</span>','经文')]
MKLV=[('① 核心层 · 先背这里',[('mk-k','荧光底 + 粗体','核心词句（答案主干，背诵首选）')]),
 ('② 重点层 · 有颜色的粗体',[('mk-b','金色粗体','重点概念 / 论题关键词'),('mk-g','绿色粗体','恩典 · 应许 · 安慰'),('mk-r','红色粗体','警示 · 审判 · 严重后果'),('mk-e','着重号','背诵关键字（字下圆点）'),('mk-box','线框','整句定义 / 要背的短句'),('mk-band','色条块','记忆条：一句核心')]),
 ('③ 语义线 · 线型代表含义',[('mk-u','蓝色实线','定义 / 术语（盟约、称义…）'),('mk-w','橙色波浪线','难点：需要细想'),('mk-d','红色虚线','对比 / 错误立场（罗马教、抗辩派…）'),('mk-bg','淡紫底纹','并列要点 / 结构词（三重职分、两部分…）')]),
 ('④ 史地层 · 人 · 地 · 时',[('mk-p','紫色人物','历史人物（乌尔西努、加尔文…）'),('mk-l','青色点线','地点（海德堡、多特…）'),('mk-t','时间徽章','年代（1563年…）'),('mk-ref','经文药丸','圣经出处')])]
CO_KINDS=[('co-core','核心','一句话论题'),('co-hard','难点','需要细想的地方'),('co-trap','易错','常见误解'),('co-gold','金句','原文逐字摘录'),('co-hook','记忆钩','一句口诀'),('co-bible','核心经文','原文脚注首条'),('co-hist','历史','背景与人物'),('co-geo','地理','地点与路线')]
MKSEG='<span class="mkseg" role="radiogroup" aria-label="笔记标记"><button type="button" role="radio" aria-checked="false" data-mk-set="all">🖍️ 全部</button><button type="button" role="radio" aria-checked="false" data-mk-set="core">⭐ 仅核心</button><button type="button" role="radio" aria-checked="false" data-mk-set="off">🧽 关</button></span><button type="button" class="mkrevb" data-mk-rev aria-pressed="false" title="复习模式：淡化未标记文字，只留下标记（Shift+M）">🎯 复习</button>'
def legend_html(full=True):
    if not full:
        it=''.join(f'<span class="it"><span class="{c}">{l}</span><span class="muted small">{d.split("（")[0]}</span><b class="mkn" data-mkc="{c}"></b></span>' for _,rows in MKLV for c,l,d in rows)
        return f'<div class="legend nomk">{it}'+MKSEG+'<span class="small muted">(M 键循环)</span></div>'
    lv=''.join(f'<div class="lv"><h5>{h}</h5>'+''.join(f'<button type="button" class="rw" data-mkf="{c}" title="只突出这一种标记（再点取消）"><span class="s"><span class="{c}">{l}</span></span><span class="small">{esc(d)}</span><b class="mkn" data-mkc="{c}"></b></button>' for c,l,d in rows)+'</div>' for h,rows in MKLV)
    co='<div class="grid g4" style="margin-top:10px">'+''.join(f'<div class="co {c} sample" style="margin:0"><b class="lab">{l}</b><span class="small">{d}</span></div>' for c,l,d in CO_KINDS)+'</div>'
    return f'<div class="mklg nomk">{lv}</div>{co}<div class="btns" style="margin-top:10px;align-items:center">'+MKSEG+'<span class="small muted">M 键循环：全部 → 仅核心 → 关 · 点击图例任一行＝只聚焦这一种标记</span></div><p class="small muted" style="margin:8px 0 0">规则：一种样式只表达一种含义；原文引文只加样式标签，文字一字不改（逐字校验 0 差异）；十套配色下颜色自动适配。</p>'
def callout(kind,label,html_):
    return f'<div class="co co-{kind} nolv"><b class="lab">{label}</b>{html_}</div>'
def _item_on(h, path):
    if h==path: return True
    if h=='index.html' and (path.startswith('ld/') or path=='lorddays.html'): return True
    if h=='texts/hc.html' and path=='texts/hc-all.html': return True
    return False

def topnav_html(pre, path):
    out=[]
    for gn,gi,gt,items in NAV_GROUPS:
        gon=any(_item_on(h,path) for _,h,_,_,_ in items)
        links=''.join(
            f'<a class="{"on" if _item_on(h,path) else ""}" href="{pre}{h}">'
            f'<span class="pn">{pn}</span><span class="nt"><b>{ic} {esc(tt)}</b><small>{esc(sub)}</small></span></a>'
            for pn,h,ic,tt,sub in items
        )
        out.append(
            f'<div class="ng{" on" if gon else ""}">'
            f'<button type="button" class="ngb" aria-expanded="false" aria-haspopup="true">'
            f'<span class="gn">{gn}</span><span class="gi">{gi}</span><span class="lb">{esc(gt)}</span><i>▾</i></button>'
            f'<div class="ndd" role="menu"><b class="ndh">{gn} {gi} {esc(gt)}</b>{links}</div></div>'
        )
    return ''.join(out)

def gnav(pre,path):
    out=['<h4>🧭 全站导航</h4><div id="gnav" class="gnav tocpages">']
    for gn,gi,gt,items in NAV_GROUPS:
        gon=any(_item_on(h,path) for _,h,_,_,_ in items)
        out.append(f'<div class="spg{" on" if gon else ""}"><b class="spgh"><span class="gn">{gn}</span>{gi} {esc(gt)}</b>')
        for pn,h,ic,tt,_ in items:
            out.append(f'<a href="{pre}{h}" class="{"on" if _item_on(h,path) else ""}"><span class="pn">{pn}</span><span class="gl">{ic} {esc(tt)}</span></a>')
        out.append('</div>')
    cur=int(path[3:5]) if path.startswith('ld/') else 0
    out.append(f'</div><details class="ldnav" style="margin:10px 4px"{" open" if cur else ""}><summary class="small muted" style="cursor:pointer">📅 52 个主日速览</summary><div class="gnav">')
    for k,ic,pa,pb,s_,e_ in PARTS:
        out.append(f'<div class="gpart" style="color:{part(s_)[2]}">{esc(part_label(k))}</div>')
        for n in range(s_,e_+1):
            out.append(f'<a href="{pre}ld/{n:02d}.html" class="{"on" if n==cur else ""}" title="{n}. {esc(ld_label(n))}"><span class="no">{n}.</span> {esc(ld_label(n))}</a>')
    out.append('</div></details>')
    return ''.join(out)
THEMES=[
 # 9 Refined Light Themes (default: dawn 晨曦米白)
 ('dawn','🌅','晨曦米白','#f6f1e7','#1d4ed8','#a15c07','#f6f1e7'),
 ('parchment','📜','羊皮纸','#f3ead8','#7c2d12','#92400e','#f3ead8'),
 ('ivory','🪶','象牙宣纸','#faf8f3','#1e3a8a','#9a3412','#faf8f3'),
 ('mist','🌫️','青岚雾白','#eef4f6','#0f4c81','#0e7490','#eef4f6'),
 ('sakura','🌸','樱雪粉雾','#fdf2f5','#a3195b','#7c3aed','#fdf2f5'),
 ('citrus','🍋','柑橘晨光','#f4f9ec','#166534','#a16207','#f4f9ec'),
 ('sage','🌿','松烟青纸','#edf3ee','#1b5e20','#2e6b4f','#edf3ee'),
 ('porcelain','🏺','天青瓷韵','#eef3f8','#1d4f91','#0f766e','#eef3f8'),
 ('slate','🪨','曜石深蓝','#0d1420','#7dd3fc','#fbbf24','#0d1420'),
 # 7 Refined Dark Themes
 ('night','🌌','深夜星空','#0b1020','#60a5fa','#fbbf24','#0b1020'),
 ('forest','🌲','密林墨绿','#08160f','#6ee7b7','#fde047','#08160f'),
 ('grape','🍇','葡萄夜韵','#140c22','#d8b4fe','#fbbf24','#140c22'),
 ('ocean','🌊','海雾晴蓝','#eaf4fa','#0461a8','#0c6a83','#eaf4fa'),
 ('ember','🔥','琥珀余烬','#170d08','#fdba74','#fb7185','#170d08'),
 ('aurora','🌠','极光夜幕','#05161b','#67e8f9','#c4b5fd','#05161b'),
 ('sumi','🖋️','水墨朱砂','#f4f2ec','#9f1d14','#7d5a14','#f4f2ec'),
]
THEME_DARK={'night','forest','grape','ember','aurora','slate'}
THEME_CARD={
 'dawn':'#fffdf8','parchment':'#fcf6e9','ivory':'#ffffff','mist':'#f9fcfd','sakura':'#fffafc','citrus':'#ffffff','sage':'#f8fbf8','porcelain':'#f9fbfd','slate':'#152033',
 'night':'#131c36','forest':'#11281e','grape':'#22173a','ocean':'#ffffff','ember':'#28180f','aurora':'#0b2830','sumi':'#fcfbf7'
}
THEME_FG={
 'dawn':'#2b2418','parchment':'#302315','ivory':'#1f232b','mist':'#152834','sakura':'#2e1520','citrus':'#17240f','sage':'#1a2b1e','porcelain':'#162638','slate':'#e7eef8',
 'night':'#e9edf8','forest':'#e4f3ea','grape':'#f3edfc','ocean':'#0e2436','ember':'#fbeee4','aurora':'#e3f7f8','sumi':'#1c1b19'
}
def theme_buttons(cls=''):
    return ''.join(
        f'<button type="button" role="radio" aria-checked="false" data-theme-set="{k}" class="thc" '
        f'style="--tbg:{a};--tcd:{THEME_CARD[k]};--tfg:{THEME_FG[k]};--tac:{b};--tac2:{c}"{cls}>'
        f'<span class="thdot"><i></i><i></i></span><span class="tn">{i} {t}</span></button>'
        for k,i,t,a,b,c,_ in THEMES
    )
MK_STYLES=[
 ('pastel','🌸','清雅荧光','柔和水彩底色 + 清爽彩字'),
 ('ink','🖋️','神学彩墨','宝石色文字 + 精细下划线'),
 ('pill','💊','结构胶囊','逻辑结构圆胶囊 + 核心暖底'),
 ('editorial','📰','双色底纹','杂志双色色带 + 左侧色条'),
 ('pen','✏️','手账划线','双线/波浪/虚线手账笔触'),
 ('typo','🔠','层级缩放','核心放大加粗 + 连接词微徽标'),
 ('morandi','🎨','日系莫兰迪','低饱和莫兰迪柔雅色系'),
 ('flash','⚡','高对比速背','强视觉区分 · 适合快读速背'),
 ('rubric','📜','古卷朱批','改教古卷朱红/靛青/古铜批注'),
 ('glow','✨','极简微光','核心半底荧光 + 轻柔文字着色'),
 ('block','🧱','重点区块','柔和色块包裹核心与圣约概念'),
 ('chain','🔗','逻辑箭链','突出逻辑连接词与因果脉络'),
 ('off','🧽','纯净无标','关闭全部标记，纯净阅读'),
]
MK_PALETTES=[
 ('reformed','改革宗典雅','#b45309','#1d4ed8','#0f766e','#7c3aed','#be123c','#15803d'),
 ('gold','海德堡暖金','#a16207','#1e40af','#0e7490','#6d28d9','#b91c1c','#166534'),
 ('rhine','莱茵翡翠','#047857','#0369a1','#0f766e','#4f46e5','#be123c','#15803d'),
 ('pfalz','普法尔茨深蓝','#1d4ed8','#4338ca','#0284c7','#7e22ce','#be185d','#0d9488'),
 ('geneva','日内瓦紫罗兰','#7c3aed','#2563eb','#0891b2','#9333ea','#e11d48','#059669'),
 ('coral','晨曦珊瑚','#c2410c','#0369a1','#0d9488','#7c3aed','#be123c','#15803d'),
 ('sepia','羊皮纸棕','#92400e','#78350f','#0f766e','#6b21a8','#991b1b','#3f6212'),
 ('morandi','莫兰迪柔雾','#8c6d46','#4a6b82','#4d7c74','#7a6385','#9e5858','#557a5c'),
 ('pine','高山松青','#1b5e20','#006064','#2e7d32','#4527a0','#ad1457','#33691e'),
 ('sakura','樱粉雾蓝','#be185d','#1d4ed8','#0e7490','#7e22ce','#c2410c','#15803d'),
 ('jewel','宝石高对比','#d97706','#2563eb','#0d9488','#7c3aed','#dc2626','#16a34a'),
 ('inkwash','水墨丹青','#991b1b','#1e3a5f','#335c67','#4a4e69','#7f1d1d','#2d6a4f'),
]
BIBLE_SOURCES=[
 ('rcuv_local','和合本修订版 2010（本地极速·主源）','离线预置 · 零延迟 · 100%可用'),
 ('fhl_rcuv','信望爱 FHL · 和合本修订版 2010','在线实时 · 失败自动回退本地 RCUV'),
 ('fhl_unv','信望爱 FHL · 和合本简体','在线实时 · 失败自动回退本地和合本'),
 ('bolls_cuvs','Bolls.life · 和合本（CUVS）','在线实时 · 失败自动回退本地和合本'),
 ('bolls_cnvs','Bolls.life · 新译本（CNVS）','在线实时 · 失败自动回退本地 RCUV'),
 ('cuv_local','本地和合本（离线备源）','离线预置 · 传统和合本简体'),
]
def mk_buttons():
    return ''.join(f'<button type="button" role="radio" aria-checked="false" data-mks-set="{k}"><span class="mki">{ic}</span><span class="mkt"><b>{esc(nm)}</b><small>{esc(desc)}</small></span></button>' for k,ic,nm,desc in MK_STYLES)
def mkc_buttons():
    return ''.join(
        f'<button type="button" role="radio" aria-checked="false" data-mkc-set="{k}" class="mkcc">'
        f'<span class="mkcd"><i style="background:{c1}"></i><i style="background:{c2}"></i><i style="background:{c3}"></i><i style="background:{c5}"></i></span>'
        f'<span class="mkcn">{esc(nm)}</span></button>'
        for k,nm,c1,c2,c3,c4,c5,c6 in MK_PALETTES
    )
def bsrc_buttons():
    return ''.join(
        f'<button type="button" role="radio" aria-checked="false" data-bsrc-set="{k}" class="bsb">'
        f'<b>{esc(nm)}</b><small>{esc(sub)}</small></button>'
        for k,nm,sub in BIBLE_SOURCES
    )
CFGPICK=(
 '<div class="cfgp" id="cfgp">'
 '<button class="ibtn" id="cfgBtn" aria-haspopup="true" aria-expanded="false" aria-controls="cfgpop" title="主题 · 标记 · 经文来源 · 阅读辅助" aria-label="设置与主题">⚙️</button>'
 '<div class="cfgpop" id="cfgpop" role="dialog" aria-label="阅读设置">'
 '<div class="cfgtabs" role="tablist">'
 '<button type="button" role="tab" aria-selected="true" data-cfgtab="theme">🎨 主题 (16)</button>'
 '<button type="button" role="tab" aria-selected="false" data-cfgtab="marks">✏️ 标记 (12×12)</button>'
 '<button type="button" role="tab" aria-selected="false" data-cfgtab="read">📖 经文与辅助</button>'
 '</div>'
 '<div class="cfgpane on" data-cfgpane="theme">'
 '<h5>☀️ 浅色雅致（默认晨曦米白） · 🌙 深色护眼</h5>'
 '<div class="thgrid" role="radiogroup" aria-label="16套配色主题">'+theme_buttons()+'</div>'
 '</div>'
 '<div class="cfgpane" data-cfgpane="marks">'
 '<h5>✏️ 标记体系（12 套风格 + 纯净无标 · M 键循环）</h5>'
 '<div class="mkgrid" role="radiogroup" aria-label="标记体系">'+mk_buttons()+'</div>'
 '<h5 style="margin-top:10px">🎨 标记配色（12 套独立色盘 · 自由组合）</h5>'
 '<div class="mkcgrid" role="radiogroup" aria-label="标记配色">'+mkc_buttons()+'</div>'
 '</div>'
 '<div class="cfgpane" data-cfgpane="read">'
 '<h5>📖 圣经经文弹出源（6 源可切 · 自动兜底）</h5>'
 '<div class="bslist" role="radiogroup" aria-label="圣经经文来源">'+bsrc_buttons()+'</div>'
 '<h5 style="margin-top:10px">🛠️ 阅读辅助</h5>'
 '<div class="raids">'
 '<div class="raid-row"><span>字号</span><div class="seg"><button type="button" data-fs-set="sm">小</button><button type="button" data-fs-set="md">标准</button><button type="button" data-fs-set="lg">大</button><button type="button" data-fs-set="xl">特大</button></div></div>'
 '<div class="raid-row"><span>行距</span><div class="seg"><button type="button" data-lh-set="tight">紧凑</button><button type="button" data-lh-set="normal">舒适</button><button type="button" data-lh-set="loose">宽松</button></div></div>'
 '<label class="raid-chk"><input type="checkbox" id="optProg" checked><span>顶部阅读进度条</span></label>'
 '<label class="raid-chk"><input type="checkbox" id="optFocus"><span>专注阅读（柔和聚焦当前段，全文可见）</span></label>'
 '<label class="raid-chk"><input type="checkbox" id="optRefOpen"><span>默认展开经文出处列表</span></label>'
 '<div class="raid-row" style="margin-top:6px"><button type="button" class="btn" id="cfgReset" style="width:100%;justify-content:center">↺ 恢复默认设置</button></div>'
 '</div>'
 '</div>'
 '</div></div>'
)
_TC=json.dumps({k:tc for k,_,_,_,_,_,tc in THEMES})
HEADJS=('try{var d=document.documentElement,L=localStorage,n=navigator,q=location.search;'
 'var mks=JSON.parse(L.getItem("hc-mks"));if(!/^(pastel|ink|pill|editorial|pen|typo|morandi|flash|rubric|glow|block|chain|off)$/.test(mks||""))mks="pastel";d.dataset.mks=mks;if(mks==="off")d.classList.add("mkoff");'
 'var mkc=JSON.parse(L.getItem("hc-mkc"));if(!/^(reformed|gold|rhine|pfalz|geneva|coral|sepia|morandi|pine|sakura|jewel|inkwash)$/.test(mkc||""))mkc="reformed";d.dataset.mkc=mkc;'
 'var fs=JSON.parse(L.getItem("hc-fs"));if(/^(sm|md|lg|xl)$/.test(fs||""))d.dataset.fs=fs;'
 'var lh=JSON.parse(L.getItem("hc-lh"));if(/^(tight|normal|loose)$/.test(lh||""))d.dataset.lh=lh;'
 'if(L.getItem("hc-prog")==="false")d.classList.add("noprog");'
 'if(L.getItem("hc-focus")==="true")d.classList.add("focusread");'
 'var t=JSON.parse(L.getItem("hc-theme"));t={dark:"night",light:"dawn"}[t]||t;'
 'if(!/^('+'|'.join(t[0] for t in THEMES)+')$/.test(t||""))t="dawn";d.dataset.theme=t;'
 'var TC='+_TC+';document.querySelector("meta[name=theme-color]").content=TC[t];'
 'var c=n.hardwareConcurrency||4,m=n.deviceMemory||8,sd=n.connection&&n.connection.saveData;'
 'var lite=/[?&]full/.test(q)?false:(/[?&]lite/.test(q)||M("(max-width:1024px)")||M("(pointer:coarse)")||M("(prefers-reduced-motion: reduce)")||sd||c<=4||m<=4);'
 'd.classList.add(lite?"lite":"full");'
 'if(!lite&&c>=8&&!/[?&]noanim/.test(q))d.classList.add("anim");'
 'if(!lite&&(window.devicePixelRatio||1)<2)d.classList.add("glass");'
 'var w=JSON.parse(L.getItem("hc-side-w"));if(w)d.style.setProperty("--side",w+"px")}catch(e){}')
# ===== v7: TOC rendered at build time (same structure the JS used to build) → no post-paint sidebar shift, less startup JS =====
# default icons when a heading has no .ico (v11: every TOC entry has an icon)
_TOC_ICO=[
    (r'时间线|年代|故事线|年表', '⏳'),
    (r'文化|风土|侧写', '🏞️'),
    (r'相关主日|本主日|主日', '📅'),
    (r'为什么|为何', '🏛️'),
    (r'地点|地理|地图', '📍'),
    (r'导览|概览|总览|目录', '🧭'),
    (r'记忆|背诵|口诀|闪卡', '🧠'),
    (r'应用|操练', '🏃'),
    (r'原文|问答|信条|信经', '📖'),
    (r'对比|对照', '⚖️'),
    (r'标记|图例', '🖍️'),
    (r'历史|人物', '📜'),
    (r'圣经|圣约|经文', '✝️'),
    (r'示意图|讲解|情景', '🖼️'),
    (r'实时|交互', '🗺️'),
]
def _toc_icon(label, explicit=''):
    if explicit: return explicit
    s=label or ''
    for pat,ico in _TOC_ICO:
        if re.search(pat,s): return ico
    return '▸'
def _toc_clean(label, ico='', no=''):
    s=re.sub(r'\s+',' ',label or '').strip()
    if ico: s=re.sub(r'^'+re.escape(ico)+r'\s*','',s)
    if no: s=re.sub(r'^'+re.escape(no)+r'\s*','',s)
    s=re.sub(r'^[一二三四五六七八九十百]+、\s*','',s)
    s=re.sub(r'^\d+\.\s*','',s)
    # collapse duplicated title chunks "导览：导览："
    s=re.sub(r'^(.{2,12})[:：]\s*\1','\\1',s)
    return s.strip() or label
def build_toc(html_):
    soup=BeautifulSoup(html_,'html.parser')
    heads=[h for h in soup.find_all(attrs={'data-lv':True}) if not h.find_parent('template')]
    root={'lv':0,'label':'','ico':'📑','kids':[]};stack=[root];n=0
    for h in heads:
        try: lv=int(h['data-lv'])
        except ValueError: continue
        if lv<1: continue
        if lv>3: lv=3
        while len(stack)>1 and stack[-1]['lv']>=lv: stack.pop()
        icel=h.find('span',class_='ico')
        ico=(icel.get_text().strip() if icel else '') or (h.get('data-ico') or '')
        label=h.get('data-toc')
        if not label:
            c=BeautifulSoup(str(h),'html.parser')
            for x in c.select('.ico,.hn,.tools,small,.small,a'): x.decompose()
            label=re.sub(r'\s+',' ',c.get_text()).strip()
        no=h.get('data-no','') if not ('qa' in (h.get('class') or []) or h.find_parent(class_='qa')) else ''
        label=_toc_clean(label, ico, no)
        ico=_toc_icon(label, ico)
        # L1 always numbered
        if lv==1 and not no:
            # temporary; re-numbered when rendering L1 siblings
            no=''
        node={'lv':lv,'id':h.get('id',''),'label':label,'no':no,'ico':ico,'kids':[]}
        stack[-1]['kids'].append(node);stack.append(node);n+=1
    if not n: return ''
    # number any L1 still missing 一、
    def cnum_safe(i):
        try: return cnum(i)
        except Exception: return str(i)
    def num_l1(nodes):
        k=0
        for x in nodes:
            if x['lv']==1:
                k+=1
                if not x['no']: x['no']=cnum_safe(k)+'、'
            num_l1(x['kids'])
    num_l1(root['kids'])
    # distinct titles: if a label appears more than once in the tree, prefix with the parent short name
    def walk(nodes, parent=None, acc=None):
        acc=[] if acc is None else acc
        for x in nodes:
            acc.append((x,parent)); walk(x['kids'], x, acc)
        return acc
    bag={}
    for x,parent in walk(root['kids']):
        key=re.sub(r'\s+','',x['label'])
        bag.setdefault(key,[]).append((x,parent))
    for key,grp in bag.items():
        if len(grp)<2: continue
        for x,parent in grp:
            if not parent or not parent.get('label'): continue
            short=re.sub(r'[：:].*','',parent['label'])
            short=re.sub(r'\s+','',short)[:16]
            if short and short not in x['label']:
                x['label']=f"{short} · {x['label']}"
    few=n<=14
    def r(nodes):
        out=[]
        for x in nodes:
            has=bool(x['kids']);cls='l'+str(x['lv'])+(' closed' if has and x['lv']!=1 and not few else '')
            tw='<button class="tw" type="button" aria-label="展开/折叠">▾</button>' if has else '<span class="tw sp" aria-hidden="true"></span>'
            nos=f'<span class="no">{esc(x["no"])}</span>' if x['no'] else ''
            ico=f'<span class="tico" aria-hidden="true">{esc(x["ico"])}</span>'
            full=(x['no']+' ' if x['no'] else '')+x['ico']+' '+x['label']
            tt=esc(full)
            out.append(f'<li class="{cls}"><div class="row">{tw}<a href="#{x["id"]}" title="{tt}">{nos}{ico}<span class="tlab">{esc(x["label"])}</span></a></div>'+(f'<ul>{r(x["kids"])}</ul>' if has else '')+'</li>')
        return ''.join(out)
    return '<ul>'+r(root['kids'])+'</ul>'


# Per-page source / provenance notes, flushed into a bottom section by page().
_PAGE_SRC=[]
def note_src(*parts):
    """Queue HTML fragments (usually <p> or bare text) for this page's 资料来源与说明."""
    for x in parts:
        if not x: continue
        _PAGE_SRC.append(x)

def src_section(pre):
    items=_PAGE_SRC[:]
    _PAGE_SRC.clear()
    lis=''.join(
        x if str(x).lstrip().startswith('<li') else f'<li>{x}</li>'
        for x in items
    )
    extra=f'<ul class="clean src-list">{lis}</ul>' if lis else ''
    common=(
        f'<div class="src-common"><p>📚 信条、信经原文一字不改地引自 '
        f'<a href="{CCI}/books/book-of-praise" target="_blank" rel="noopener">基督教华人网络团契 ccifellowship.org《中国改革宗敬拜手册》(2015)</a>'
        f'，版权归原出版委员会所有，此处仅作学习引用并逐条注明出处。解读、图表、圣约链、口诀与分组为本站原创学习笔记（未经神学家审阅），持守欧陆改革宗三项联合信条与三大普世信经。</p>'
        f'<p class="small muted">详见 <a href="{pre}sources.html">资料与说明</a> · '
        f'<a href="{pre}changelog.html">版本 {VERSION} · {DATE}</a> · '
        f'<a href="https://github.com/07-Je-Grok-Love-Personal-20260928/{REPO}">GitHub 源码</a></p></div>'
    )
    inner=f'<div class="card reveal srcbox"><details class="srcdetails"><summary>📂 展开本页资料来源、版权与说明</summary>{extra}{common}</details></div>'
    return sec('srcnotes','📚','资料来源与说明',inner)


def page(path,title,body,desc='',head=''):
    depth=path.count('/'); pre='../'*depth
    sect=path.split('/')[0] if '/' in path else path
    body=body+src_section(pre)
    navh=topnav_html(pre,path)
    body=themeify(post(body)); tochtml=build_toc(body)
    doc=f'''<!doctype html><html lang="zh-Hans" data-theme="night"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)} · 海德堡要理问答</title><meta name="description" content="{esc(desc or title)}"><meta name="theme-color" content="#0b1020"><script>{HEADJS}</script>
<link rel="icon" href="data:image/svg+xml,{esc(LOGO.replace('class="logo" ','').replace('#','%23'))}">
<link rel="stylesheet" href="{pre}assets/css/style.css"><script type="speculationrules">{{"prefetch":[{{"where":{{"and":[{{"href_matches":"/*"}},{{"not":{{"selector_matches":"a[href^='#'],a[target=_blank],a[download]"}}}}]}},"eagerness":"moderate"}}],"prerender":[{{"where":{{"and":[{{"href_matches":"/*"}},{{"not":{{"selector_matches":"a[href^='#'],a[target=_blank],a[download]"}}}}]}},"eagerness":"conservative"}}]}}</script>{head}</head><body>
<div class="sky" aria-hidden="true"><i></i></div>
<header class="topbar"><button class="ibtn" id="tocBtn" title="显示/隐藏目录 (T)" aria-label="目录">☰</button><a class="brand" href="{pre}index.html" title="52 主日总览" aria-label="52 主日总览">{LOGO}</a><nav class="nav" aria-label="全站导航">{navh}</nav>{CFGPICK}</header>
<div class="progress"></div><div class="backdrop"></div>
<div class="layout"><aside class="side" id="side"><div class="scroll"><div class="toch"><h4>📑 本页目录</h4><button type="button" class="tocx" id="tocClose" aria-label="隐藏目录" title="隐藏目录 (T)">✕</button></div><div class="toclv" role="group" aria-label="目录展开层级"><span>展开</span><button type="button" id="tocCollapse" data-lv="1" aria-pressed="false" title="只看一级">1级</button><button type="button" data-lv="2" aria-pressed="false" title="展开到二级">2级</button><button type="button" data-lv="3" aria-pressed="false" title="展开到三级">3级</button><button type="button" id="tocExpand" data-lv="9" aria-pressed="false" title="全部展开">全部</button></div><input id="tocSearch" class="tocsearch" placeholder="🔍 过滤目录与全站页面…" aria-label="过滤目录"><nav id="toc" class="toc" aria-label="本页目录">{tochtml}</nav><hr class="sdiv">{gnav(pre,path)}</div><div class="resizer" id="resizer" role="separator" aria-orientation="vertical" aria-label="拖动调整目录宽度" tabindex="0" title="拖动调整宽度（双击恢复默认）"></div></aside>
<main id="main"><div class="wrap">{body}
<footer class="foot"><a href="#srcnotes">📚 资料来源与说明</a> · <a href="{pre}sources.html">资料中心</a> · <a class="vbadge foot-vb" href="{pre}changelog.html" title="版本更新记录">{VERSION} · {DATE}</a> · <a href="https://github.com/07-Je-Grok-Love-Personal-20260928/{REPO}">GitHub 源码</a></footer>
</div></main></div>
<nav class="fab navc" id="navc" aria-label="快捷导航"><div class="nv-items" id="nvItems"><button type="button" class="nb" data-nv="back" title="后退 ( [ )" aria-label="后退">←</button><button type="button" class="nb" data-nv="fwd" title="前进 ( ] )" aria-label="前进">→</button><a class="nb" href="{pre}index.html" data-nv="home" title="主页 (H)" aria-label="主页">⌂</a><button type="button" class="nb" id="topBtn" data-nv="top" title="到顶部 (G)" aria-label="到顶部">↑</button><button type="button" class="nb" data-nv="bottom" title="到底部 (Shift+G)" aria-label="到底部">↓</button><button type="button" class="nb" data-nv="help" title="快捷键 (?)" aria-label="快捷键说明">⌨</button></div><button type="button" class="nb nv-tg" id="nvTg" aria-expanded="false" aria-controls="nvItems" title="快捷导航 (N)" aria-label="快捷导航"><span class="dots2" aria-hidden="true"><i></i><i></i></span></button></nav>
<div id="srefpop" role="dialog" aria-modal="true" aria-labelledby="sref-title" hidden></div>
<script src="{pre}assets/js/app.js" defer data-root="{pre}"></script></body></html>'''
    fp=os.path.join(SITE,path); os.makedirs(os.path.dirname(fp),exist_ok=True)
    open(fp,'w').write(doc)
def mark_answer(n,paras):
    ps=list(paras)
    for ph,t in KQ.get(n,[]):
        for i,p in enumerate(ps):
            j=p.find(ph)
            if j>=0:
                ps[i]=p[:j]+f'<span class="mk-{t}">{ph}</span>'+p[j+len(ph):]; break
        else: raise SystemExit(f'KQ miss Q{n}: {ph}')
    return ps
def qa_html(q,c,anchor=True,tools=True,lv=None,marks=True):
    n=qnum(q)
    qtext=esc(q['q'])
    ps=mark_answer(n,q['a']) if marks else q['a']
    a=''.join(f'<p>{p}</p>' for p in ps)
    refs=''.join(f'<li>{esc(r)}</li>' for r in q['refs'])
    rd=f'<details><summary>📖 经文出处（{len(q["refs"])}）</summary><ol class="refs">{refs}</ol></details>' if q['refs'] else ''
    t='<div class="tools"><button data-speak title="朗读">🔊</button><button data-copy title="复制">📋</button></div>' if tools else ''
    short=re.sub(r'^\d+[．.]\s*问：','',q['q'])
    lva=f' data-lv="{lv}" data-toc="Q{n} {esc(short)}"' if lv else ''
    return f'<div class="qa reveal" id="q{n}" style="--c:{c}"{lva}>{t}<div class="q"><span class="qn">Q{n}</span><span>{qtext}</span></div><div class="a">{a}</div>{rd}</div>'

# ===== v5: canonical whole-Bible mapping (study labels, not confessional text) =====
ACTS=[('cr','🌅','创造'),('fa','🍎','堕落'),('re','✝️','救赎'),('co','👑','完成'),('rs','🙌','回应')]
def ld_act(n):
    if n==1: return 're'
    if n<=4: return 'fa'
    if n in (9,10): return 'cr'
    if n in (19,22): return 'co'
    if n<=31: return 're'
    return 'rs'
def ld_cov(n):
    if n==1: return '恩典之约的总纲：我属于信实的救主'
    if n<=4: return '工作之约（生命之约）被违背：律法显明罪'
    if n<=7: return '恩典之约的中保与接受（真信心）'
    if n<=10: return '三一神：创造与护理之约的主'
    if n<=19: return '恩典之约的中保：基督的位格与职分、降卑与升高'
    if n<=22: return '圣灵施行恩典之约：教会、赦罪、复活与永生'
    if n<=24: return '恩典之约的福益：唯独因信称义'
    if n<=30: return '恩典之约的记号与印证：圣礼'
    if n==31: return '恩典之约群体的秩序：天国的钥匙'
    if n<=44: return '恩典之约中的感恩生活：十诫（律法第三功用）'
    return '恩典之约中的感恩生活：祷告与主祷文'
LOCI=[(1,1,'📖 序论（安慰）'),(2,4,'🧍 人论 · 罪论'),(5,7,'🌉 救恩论（中保与信心）'),(8,10,'👑 神论（三一 · 创造 · 护理）'),(11,19,'✝️ 基督论'),(20,20,'🕊️ 圣灵论'),(21,21,'⛪ 教会论'),(22,22,'⏳ 末世论'),(23,24,'⚖️ 救恩论（称义）'),(25,30,'🍞 圣礼论'),(31,31,'🗝️ 教会论（纪律）'),(32,44,'📜 伦理（十诫）'),(45,52,'🙏 祷告')]
def ld_locus(n): return next(t for a,b,t in LOCI if a<=n<=b)

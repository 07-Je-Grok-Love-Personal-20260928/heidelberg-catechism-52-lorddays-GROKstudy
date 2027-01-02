"""v16: Parse, wrap, and canonicalize Chinese scripture references (single-verse, verse-range, single-chapter, multi-chapter) for the multi-source Bible popover."""
import re
from bs4 import BeautifulSoup, NavigableString

# Protestant 66 books, FHL `chineses` codes (简体).
CANON = [
    ('创',50),('出',40),('利',27),('民',36),('申',34),('书',24),('士',21),('得',4),
    ('撒上',31),('撒下',24),('王上',22),('王下',25),('代上',29),('代下',36),('拉',10),('尼',13),
    ('斯',10),('伯',42),('诗',150),('箴',31),('传',12),('歌',8),('赛',66),('耶',52),
    ('哀',5),('结',48),('但',12),('何',14),('珥',3),('摩',9),('俄',1),('拿',4),
    ('弥',7),('鸿',3),('哈',3),('番',3),('该',2),('亚',14),('玛',4),
    ('太',28),('可',16),('路',24),('约',21),('徒',28),('罗',16),('林前',16),('林后',13),
    ('加',6),('弗',6),('腓',4),('西',4),('帖前',5),('帖后',3),('提前',6),('提后',4),
    ('多',3),('门',1),('来',13),('雅',5),('彼前',5),('彼后',3),('约一',5),('约二',1),
    ('约三',1),('犹',1),('启',22),
]
CHAPS = dict(CANON)
ALIAS = {
    '约壹':'约一','约贰':'约二','约叁':'约三',
    '约一':'约一','约二':'约二','约三':'约三',
    '約翰壹書':'约一','約翰貳書':'约二','約翰參書':'约三',
    '创世记':'创','出埃及记':'出','利未记':'利','民数记':'民','申命记':'申',
    '约书亚记':'书','士师记':'士','路得记':'得','诗篇':'诗','箴言':'箴',
    '传道书':'传','雅歌':'歌','以赛亚书':'赛','耶利米书':'耶','耶利米哀歌':'哀',
    '以西结书':'结','但以理书':'但','马太福音':'太','马可福音':'可','路加福音':'路',
    '约翰福音':'约','使徒行传':'徒','罗马书':'罗','加拉太书':'加','以弗所书':'弗',
    '腓立比书':'腓','歌罗西书':'西','希伯来书':'来','雅各书':'雅','启示录':'启',
}
TOKS = sorted(list(ALIAS) + [b for b, _ in CANON], key=len, reverse=True)
TOK = re.compile('|'.join(map(re.escape, TOKS)))

# Matches:
# 1) book + chap : verses (e.g. 罗9:11-13,15)
# 2) book + chap1-chap2[章] or chap1、chap2[章] (e.g. 创1-3, 罗1–11, 创15、17章)
# 3) book + chap[章] (e.g. 创3, 罗8, 诗23章)
UNIT = re.compile(
    r'(?P<bk>' + TOK.pattern + r')\s*(?P<ch>\d+)'
    r'(?:'
    r'\s*[:：]\s*(?P<vs>\d+(?:\s*[-–—~至到,，、]\s*\d+)*)'
    r'|\s*(?P<csep>[-–—~至到、,，])\s*(?P<ch2>\d+)\s*(?P<cz2>章)?'
    r'|\s*(?P<cz1>章)?'
    r')'
)
CHUNK = UNIT

# Strict Chinese false-positive guards for bare 1-char book + chapter (no colon, no 章)
BAD_PREV = set('全本该新旧大小前后第立守背圣盟恩行生救的之一二三四五六七八九十百千万每各某此其')
BAD_NEXT_RE = re.compile(r'^\s*(?:年|问|主日|条|点|幕|卷|部|个|次|人|位|天|日|月|岁|世纪|代|页|处|种|套|项|组|级|%|％|万|千|百|亿|元|米|公里|英里|倍|分|秒|小时)')
AMBIG_1CHAR = {'约','书','传','歌','得','多','门','来','但','何','拿','该','亚','玛','拉','尼','斯','伯','哀','结','民','利','出','士','可','路','加','西','雅','犹','启','诗','箴','赛','耶','摩','俄','弥','鸿','哈','番','太','徒','罗','弗','腓'}

def canon_book(b):
    return ALIAS.get(b, b)

def _verses(vs):
    if not vs: return None
    out = []
    for part in re.split(r'[,，、]', vs):
        part = part.strip()
        if not part: continue
        m = re.match(r'(\d+)\s*[-–—~至到]\s*(\d+)$', part)
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            if a > b: a, b = b, a
            out.extend(range(a, b + 1))
        elif part.isdigit():
            out.append(int(part))
    return out or None

def parse_chunk(s):
    found = []
    for m in UNIT.finditer(s):
        b = canon_book(m.group('bk'))
        if b not in CHAPS: continue
        ch = int(m.group('ch'))
        if ch < 1 or ch > CHAPS[b]: continue
        vs = _verses(m.group('vs'))
        ch2 = m.group('ch2')
        csep = m.group('csep')
        if vs:
            vs = [v for v in vs if 1 <= v <= 200]
            if not vs: continue
            found.append({'book': b, 'chap': ch, 'verses': vs, 'raw': m.group(0)})
        elif ch2:
            c2 = int(ch2)
            if c2 < 1 or c2 > CHAPS[b]: continue
            if csep in ('、', ',', '，'):
                found.append({'book': b, 'chap': ch, 'verses': None, 'raw': m.group(0)})
                if c2 != ch:
                    found.append({'book': b, 'chap': c2, 'verses': None, 'raw': m.group(0)})
            else:
                a, z = (ch, c2) if ch <= c2 else (c2, ch)
                # Cap single popover expansion at 6 chapters to keep payload & UI crisp
                for c_ in range(a, min(z, a + 5) + 1):
                    found.append({'book': b, 'chap': c_, 'verses': None, 'raw': m.group(0)})
        else:
            found.append({'book': b, 'chap': ch, 'verses': None, 'raw': m.group(0)})
    return found

def _range_str(vs):
    vs = sorted(set(vs))
    out = []; i = 0
    while i < len(vs):
        j = i
        while j + 1 < len(vs) and vs[j + 1] == vs[j] + 1: j += 1
        out.append(str(vs[i]) if i == j else f'{vs[i]}-{vs[j]}')
        i = j + 1
    return ','.join(out)

def data_ref(parts):
    bits = []
    for p in parts:
        if p['verses']:
            bits.append(f"{p['book']}.{p['chap']}.{_range_str(p['verses'])}")
        else:
            bits.append(f"{p['book']}.{p['chap']}")
    return '|'.join(bits)

def needed_keys(parts):
    keys = []
    for p in parts:
        if not p['verses']:
            keys.append((p['book'], p['chap'], 0))
        else:
            for v in p['verses']:
                keys.append((p['book'], p['chap'], v))
    return keys

SKIP_PARENT = {'script','style','svg','textarea','code','pre','button'}
SKIP_CLASS = {'sref','toc','gnav','nomk','tools','srcdetails','src-list'}

def _skip(el):
    if el is None: return True
    name = getattr(el, 'name', None)
    if name in SKIP_PARENT or name == 'a': return True
    c = el.get('class') if hasattr(el, 'get') else None
    if c and any(x in SKIP_CLASS or x == 'sref' for x in c): return True
    for p in getattr(el, 'parents', []):
        if p.name in SKIP_PARENT or p.name == 'a': return True
        pc = p.get('class') or []
        if any(x in ('sref','toc','gnav','srcdetails','src-list') for x in pc): return True
    return False

def _enhance_el(el, parts):
    if not parts: return
    el['class'] = list(dict.fromkeys((el.get('class') or []) + ['sref']))
    el['data-ref'] = data_ref(parts)
    el['role'] = 'button'
    el['tabindex'] = '0'
    el['aria-haspopup'] = 'dialog'
    el['aria-expanded'] = 'false'
    el['title'] = el.get('title') or '点击查看圣经经文（默认和合本修订版 2010）'

def _is_valid_bare_chap(m, s):
    raw = m.group(0)
    if m.group('vs') or m.group('cz1') or m.group('cz2'):
        return True
    prev_ch = s[m.start() - 1] if m.start() > 0 else ''
    next_str = s[m.end():m.end() + 6]
    if BAD_NEXT_RE.match(next_str):
        return False
    # Never match inside an ASCII/number token
    if prev_ch.isalnum() and prev_ch.isascii():
        return False
    bk = m.group('bk')
    # Full book names (length >= 2) are unambiguous!
    if len(bk) >= 2:
        return True
    # Single-char book without colon or 章: reject if preceded by common Chinese word particle
    if prev_ch in BAD_PREV:
        return False
    # Especially guard '约' (约30年/约1500/约3) unless inside parens/punctuation/list
    if bk == '约' and prev_ch and prev_ch not in '（(【[「《，,、；;：:· ·\n\t /':
        return False
    # For ambiguous 1-char words like '多','可','来','得','门','但','何','该','亚','加','西','路','出','利','民','书','传','歌'
    if bk in ('多','可','来','得','门','但','何','该','亚','加','西','路','出','利','民','书','传','歌','士','拉','尼','斯','伯','哀','结'):
        if prev_ch not in ('', '（', '(', '【', '[', '「', '，', ',', '、', '；', ';', '：', ':', '·', ' ', '　', '参', '见', '读'):
            return False
    return True

def link_srefs(soup):
    needed = []
    for el in list(soup.select('.mk-ref')):
        txt = el.get_text()
        parts = parse_chunk(txt)
        if parts:
            _enhance_el(el, parts)
            needed += needed_keys(parts)
    for tn in list(soup.find_all(string=True)):
        if not isinstance(tn, NavigableString): continue
        if _skip(tn.parent): continue
        if tn.parent and tn.parent.get('class') and any(x in ('sref','mk-ref') for x in tn.parent.get('class')):
            continue
        s = str(tn)
        real = []
        for m in CHUNK.finditer(s):
            if not _is_valid_bare_chap(m, s): continue
            parts = parse_chunk(m.group(0))
            if not parts: continue
            real.append((m, parts))
        if not real: continue
        frag = []; pos = 0
        for m, parts in real:
            if m.start() < pos: continue
            frag.append(s[pos:m.start()])
            lab = m.group(0)
            ref = data_ref(parts)
            frag.append(
                f'<span class="mk-ref sref" data-ref="{ref}" role="button" tabindex="0" '
                f'aria-haspopup="dialog" aria-expanded="false" title="点击查看圣经经文（默认和合本修订版 2010）">{lab}</span>'
            )
            needed += needed_keys(parts)
            pos = m.end()
        frag.append(s[pos:])
        tn.replace_with(BeautifulSoup(''.join(frag), 'html.parser'))
    return needed

__all__ = ['CANON','CHAPS','canon_book','parse_chunk','data_ref','needed_keys','link_srefs']

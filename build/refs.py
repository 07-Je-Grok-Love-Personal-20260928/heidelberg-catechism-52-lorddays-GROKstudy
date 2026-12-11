"""Parse, wrap, and canonicalize Chinese scripture references for the RCUV popover."""
import re
from bs4 import BeautifulSoup, NavigableString

# Protestant 66 books, FHL `chineses` codes (简体). Longer aliases first.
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
CHAPS=dict(CANON)
ALIAS={
    '约壹':'约一','约贰':'约二','约叁':'约三',
    '约一':'约一','约二':'约二','约三':'约三',
    '約翰壹書':'约一','約翰貳書':'约二','約翰參書':'约三',
}
# display/search tokens (aliases + canon), longer first
TOKS=sorted(list(ALIAS)+[b for b,_ in CANON], key=len, reverse=True)
TOK=re.compile('|'.join(map(re.escape,TOKS)))
# A single ref unit: 罗9:11-13 / 罗 9：11，13 / 罗9章 / 罗9
UNIT=re.compile(
    r'(?P<bk>'+TOK.pattern+r')\s*(?P<ch>\d+)\s*(?:章)?'
    r'(?:[:：]\s*(?P<vs>\d+(?:\s*[-–—~至到,，、]\s*\d+)*))?'
)
# Each UNIT is one clickable chip (e.g. 罗9:11-13 or 诗23章).
CHUNK=UNIT

def canon_book(b):
    return ALIAS.get(b,b)

def _verses(vs):
    """'11-13,15' → [11,12,13,15]; empty → None (whole chapter)."""
    if not vs: return None
    out=[]
    for part in re.split(r'[,，、]', vs):
        part=part.strip()
        if not part: continue
        m=re.match(r'(\d+)\s*[-–—~至到]\s*(\d+)$', part)
        if m:
            a,b=int(m.group(1)),int(m.group(2))
            if a>b: a,b=b,a
            out.extend(range(a,b+1))
        elif part.isdigit():
            out.append(int(part))
    return out or None

def parse_chunk(s):
    """Return list of dicts {book,chap,verses|None,raw} for one chunk string."""
    found=[]
    for m in UNIT.finditer(s):
        b=canon_book(m.group('bk'))
        if b not in CHAPS: continue
        ch=int(m.group('ch'))
        if ch<1 or ch>CHAPS[b]: continue
        vs=_verses(m.group('vs'))
        if vs:
            vmax=200
            vs=[v for v in vs if 1<=v<=vmax]
            if not vs: continue
        found.append({'book':b,'chap':ch,'verses':vs,'raw':m.group(0)})
    return found

def data_ref(parts):
    bits=[]
    for p in parts:
        if p['verses']:
            # compress ranges
            vs=p['verses']
            bits.append(f"{p['book']}.{p['chap']}.{_range_str(vs)}")
        else:
            bits.append(f"{p['book']}.{p['chap']}")
    return '|'.join(bits)

def _range_str(vs):
    vs=sorted(set(vs))
    out=[]; i=0
    while i<len(vs):
        j=i
        while j+1<len(vs) and vs[j+1]==vs[j]+1: j+=1
        out.append(str(vs[i]) if i==j else f'{vs[i]}-{vs[j]}')
        i=j+1
    return ','.join(out)

def needed_keys(parts):
    """(book, chap, verse_or_0_for_whole) triples to fetch. verse=0 means whole chapter."""
    keys=[]
    for p in parts:
        if not p['verses']:
            keys.append((p['book'],p['chap'],0))
        else:
            for v in p['verses']:
                keys.append((p['book'],p['chap'],v))
    return keys

SKIP_PARENT={'script','style','svg','textarea','code','pre','button'}
SKIP_CLASS={'sref','toc','gnav','nomk','tools','srcdetails','src-list'}  # still wrap mk-ref themselves

def _skip(el):
    if el is None: return True
    name=getattr(el,'name',None)
    if name in SKIP_PARENT: return True
    c=el.get('class') if hasattr(el,'get') else None
    if c and any(x in SKIP_CLASS or x=='sref' for x in c): return True
    if name=='a': return True
    for p in getattr(el,'parents',[]):
        if p.name in SKIP_PARENT: return True
        if p.name=='a': return True  # v13: a ref inside a link would navigate away instead of opening the popover
        pc=p.get('class') or []
        if any(x in ('sref','toc','gnav') for x in pc): return True
    return False

def _enhance_el(el, parts):
    if not parts: return
    el['class']=list(dict.fromkeys((el.get('class') or [])+['sref']))
    el['data-ref']=data_ref(parts)
    el['role']='button'
    el['tabindex']='0'
    el['aria-haspopup']='dialog'
    el['aria-expanded']='false'
    el['title']=el.get('title') or '查看和合本修订版经文'

def link_srefs(soup):
    """Wrap / enhance scripture refs. Returns list of needed (book,chap,verse) keys."""
    needed=[]
    # 1) existing .mk-ref pills
    for el in list(soup.select('.mk-ref')):
        txt=el.get_text()
        parts=parse_chunk(txt)
        if parts:
            _enhance_el(el, parts)
            needed += needed_keys(parts)
    # 2) text nodes (including ol.refs, tables, qa)
    for tn in list(soup.find_all(string=True)):
        if not isinstance(tn, NavigableString): continue
        if _skip(tn.parent): continue
        # already inside sref or mk-ref (handled)
        if tn.parent and (tn.parent.get('class') and any(x in ('sref','mk-ref') for x in tn.parent.get('class'))):
            continue
        s=str(tn)
        matches=list(CHUNK.finditer(s))
        # keep only matches that actually parse to verses or explicit chapter
        real=[]
        for m in matches:
            parts=parse_chunk(m.group(0))
            if not parts: continue
            # chapter-only: require 章 or enclosing parens or a colon in the match
            raw=m.group(0)
            ctx=s[max(0,m.start()-1):min(len(s),m.end()+1)]
            if all(p['verses'] is None for p in parts) and ('章' not in raw) and not any(x in ctx for x in '（()）'):
                continue
            real.append((m,parts))
        if not real: continue
        frag=[]
        pos=0
        for m,parts in real:
            if m.start()<pos: continue
            frag.append(s[pos:m.start()])
            lab=m.group(0)
            # preserve surrounding parens as part of the label
            ref=data_ref(parts)
            frag.append(
                f'<span class="mk-ref sref" data-ref="{ref}" role="button" tabindex="0" '
                f'aria-haspopup="dialog" aria-expanded="false" title="查看和合本修订版经文">{lab}</span>'
            )
            needed += needed_keys(parts)
            pos=m.end()
        frag.append(s[pos:])
        new=BeautifulSoup(''.join(frag),'html.parser')
        tn.replace_with(new)
    return needed

__all__=['CANON','CHAPS','canon_book','parse_chunk','data_ref','needed_keys','link_srefs']

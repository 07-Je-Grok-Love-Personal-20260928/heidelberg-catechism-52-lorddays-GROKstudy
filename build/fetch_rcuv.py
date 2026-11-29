"""Fetch 和合本修订版 (RCUV / FHL version=rcuv, labeled 和合本2010) by chapter, cache, write site JSON."""
import json,os,re,sys,time,urllib.parse,urllib.request
from pathlib import Path
from collections import defaultdict
ROOT=Path('/workspace/hc52-20261020')
CACHE=ROOT/'build/cache/rcuv_chap.json'
OUT=ROOT/'site/assets/data/rcuv'
UA='Mozilla/5.0 (hc52 study; rcuv v12)'

def load_cache():
    if CACHE.exists():
        return json.loads(CACHE.read_text())
    return {}

def save_cache(c):
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(c,ensure_ascii=False,separators=(',',':')))

def strip(t):
    t=re.sub(r'<[^>]+>','',t or '')
    t=t.replace('\u3000',' ').replace('　','')
    return re.sub(r'[ \t]+','',t).strip()

def fetch_chap(book, chap, cache, sleep=0.12):
    k=f'{book}{chap}'
    if k in cache: return cache[k]
    u='https://bible.fhl.net/json/qb.php?'+urllib.parse.urlencode({'chineses':book,'chap':chap,'gb':1,'version':'rcuv'})
    req=urllib.request.Request(u,headers={'User-Agent':UA})
    last=None
    for i in range(3):
        try:
            j=json.load(urllib.request.urlopen(req,timeout=25))
            rec=j.get('record') or []
            if j.get('status')!='success' and not rec:
                last=j.get('status') or 'empty'
                time.sleep(0.6*(i+1)); continue
            d={str(r['sec']):strip(r.get('bible_text','')) for r in rec}
            cache[k]=d
            save_cache(cache)
            time.sleep(sleep)
            return d
        except Exception as e:
            last=repr(e); time.sleep(0.8*(i+1))
    print('FAIL', book, chap, last, flush=True)
    cache[k]=cache.get(k) or {}
    save_cache(cache)
    return cache[k]

def keys_from_site():
    """Scan built HTML data-ref attributes and also raw ref-like text as backup."""
    sys.path.insert(0,str(ROOT/'build'))
    from refs import parse_chunk, needed_keys
    need=set()
    for p in (ROOT/'site').rglob('*.html'):
        t=p.read_text(errors='replace')
        for m in re.finditer(r'data-ref="([^"]+)"', t):
            # 罗.9.11-13,15|弗.1.4
            for bit in m.group(1).split('|'):
                # book.chap or book.chap.verses
                parts=bit.split('.')
                if len(parts)<2: continue
                b,ch=parts[0],parts[1]
                if not ch.isdigit(): continue
                ch=int(ch)
                if len(parts)==2:
                    need.add((b,ch,0))
                else:
                    vs=parts[2]
                    for seg in vs.split(','):
                        if '-' in seg:
                            a,b_=seg.split('-',1)
                            if a.isdigit() and b_.isdigit():
                                for v in range(int(a),int(b_)+1): need.add((b,ch,v))
                        elif seg.isdigit():
                            need.add((b,ch,int(seg)))
    return need

def write_books(cache, need):
    OUT.mkdir(parents=True, exist_ok=True)
    # group by book
    books=defaultdict(dict)
    ok=miss=0
    chaps=set((b,c) for b,c,v in need)
    for b,c in sorted(chaps):
        d=fetch_chap(b,c,cache)
        books[b].setdefault(str(c), {})
        books[b][str(c)].update(d)
    for b,c,v in need:
        d=books[b].get(str(c),{})
        if v==0:
            if d: ok+=1
            else: miss+=1
        else:
            if str(v) in d and d[str(v)]: ok+=1
            else: miss+=1
    # prune empty and write
    for b,chaps_d in books.items():
        (OUT/f'{b}.json').write_text(json.dumps(chaps_d,ensure_ascii=False,separators=(',',':')))
    cov=dict(needed=len(need),resolved=ok,unresolved=miss,books=len(books),chapters=len(chaps))
    (ROOT/'build/cache/rcuv_coverage.json').write_text(json.dumps(cov,ensure_ascii=False,indent=1))
    print('RCUV coverage', cov, 'wrote', OUT)
    return cov

def main():
    cache=load_cache()
    need=keys_from_site()
    print('need keys',len(need),'cached chaps',len(cache))
    return write_books(cache, need)

if __name__=='__main__':
    main()

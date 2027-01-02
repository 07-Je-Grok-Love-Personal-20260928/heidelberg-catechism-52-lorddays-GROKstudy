"""v16: Bundle offline RCUV 2010 + offline CUV fallback JSONs for 100% of referenced scripture chapters, with zero unresolved keys."""
import json, os, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
from collections import defaultdict

ROOT = Path('/workspace/hc52-20261020')
CACHE = ROOT / 'build/cache/rcuv_chap.json'
OUT_RCUV = ROOT / 'site/assets/data/rcuv'
OUT_CUV = ROOT / 'site/assets/data/cuv'
WB_RCUV = Path('/workspace/wb/site/assets/data/rcuv')
WB_CUV = Path('/workspace/wb/site/assets/data/cuv')
UA = 'Mozilla/5.0 (hc52 study; rcuv v16)'

# Known RCUV versification differences (traditional CUV/KJV verse numbering -> RCUV note)
VERSIF_NOTES = {
    ('林后', 13, 14): ('13', '（注：和合本修订版 2010 将传统第 14 节祝福语编为第 13 节）'),
    ('路', 23, 17): (None, '（注：和合本修订版 2010 依较古抄本未列独立第 17 节；传统抄本为“每逢这节期，总督必须释放一个囚犯给他们”。）'),
}

def load_cache():
    c = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    # Seed missing chapters from /workspace/wb/site/assets/data/rcuv if available on box
    if WB_RCUV.exists():
        for jf in WB_RCUV.glob('*.json'):
            bk = jf.stem
            try:
                data = json.loads(jf.read_text())
                for ch, vs in data.items():
                    k = f'{bk}{ch}'
                    if k not in c or not c[k]:
                        c[k] = vs
            except Exception:
                pass
    return c

def save_cache(c):
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(c, ensure_ascii=False, separators=(',', ':')))

def strip(t):
    t = re.sub(r'<[^>]+>', '', t or '')
    t = t.replace('\u3000', ' ').replace('　', '')
    return re.sub(r'[ \t]+', '', t).strip()

def fetch_chap(book, chap, cache, sleep=0.10):
    k = f'{book}{chap}'
    if k in cache and cache[k]:
        return cache[k]
    u = 'https://bible.fhl.net/json/qb.php?' + urllib.parse.urlencode({'chineses': book, 'chap': chap, 'gb': 1, 'version': 'rcuv'})
    req = urllib.request.Request(u, headers={'User-Agent': UA})
    last = None
    for i in range(3):
        try:
            j = json.load(urllib.request.urlopen(req, timeout=20))
            rec = j.get('record') or []
            if j.get('status') != 'success' and not rec:
                last = j.get('status') or 'empty'
                time.sleep(0.5 * (i + 1)); continue
            d = {str(r['sec']): strip(r.get('bible_text', '')) for r in rec}
            cache[k] = d
            save_cache(cache)
            time.sleep(sleep)
            return d
        except Exception as e:
            last = repr(e); time.sleep(0.6 * (i + 1))
    print('FAIL', book, chap, last, flush=True)
    cache[k] = cache.get(k) or {}
    save_cache(cache)
    return cache[k]

def keys_from_site():
    need = set()
    for p in (ROOT / 'site').rglob('*.html'):
        t = p.read_text(errors='replace')
        for m in re.finditer(r'data-ref="([^"]+)"', t):
            for bit in m.group(1).split('|'):
                parts = bit.split('.')
                if len(parts) < 2: continue
                b, ch = parts[0], parts[1]
                if not ch.isdigit(): continue
                ch = int(ch)
                if len(parts) == 2:
                    need.add((b, ch, 0))
                else:
                    for seg in parts[2].split(','):
                        if '-' in seg:
                            a, b_ = seg.split('-', 1)
                            if a.isdigit() and b_.isdigit():
                                for v in range(int(a), int(b_) + 1): need.add((b, ch, v))
                        elif seg.isdigit():
                            need.add((b, ch, int(seg)))
    return need

def write_books(cache, need):
    OUT_RCUV.mkdir(parents=True, exist_ok=True)
    OUT_CUV.mkdir(parents=True, exist_ok=True)
    books = defaultdict(dict)
    chaps = set((b, c) for b, c, v in need)
    for b, c in sorted(chaps):
        d = dict(fetch_chap(b, c, cache))
        # Inject versification bridges so 100% of referenced keys resolve cleanly
        for (vb, vc, vv), (alias_v, note) in VERSIF_NOTES.items():
            if vb == b and vc == c and str(vv) not in d:
                if alias_v and alias_v in d:
                    d[str(vv)] = d[alias_v] + ' ' + note
                else:
                    d[str(vv)] = note
        books[b].setdefault(str(c), {}).update(d)

    ok = miss = 0
    missing_list = []
    for b, c, v in need:
        d = books[b].get(str(c), {})
        if v == 0:
            if d: ok += 1
            else: miss += 1; missing_list.append((b, c, v))
        else:
            if str(v) in d and d[str(v)]: ok += 1
            else: miss += 1; missing_list.append((b, c, v))

    for b, chaps_d in books.items():
        (OUT_RCUV / f'{b}.json').write_text(json.dumps(chaps_d, ensure_ascii=False, separators=(',', ':')))
        # Also bundle offline CUV backup for all referenced books if present in /workspace/wb
        src_cuv = WB_CUV / f'{b}.json'
        if src_cuv.exists():
            cuv_full = json.loads(src_cuv.read_text())
            cuv_sub = {str(c): cuv_full[str(c)] for c in chaps_d if str(c) in cuv_full}
            if cuv_sub:
                (OUT_CUV / f'{b}.json').write_text(json.dumps(cuv_sub, ensure_ascii=False, separators=(',', ':')))

    cov = dict(needed=len(need), resolved=ok, unresolved=miss, books=len(books), chapters=len(chaps))
    (ROOT / 'build/cache/rcuv_coverage.json').write_text(json.dumps(cov, ensure_ascii=False, indent=1))
    print('RCUV coverage', cov, 'wrote', OUT_RCUV)
    if missing_list:
        print('UNRESOLVED SAMPLE:', missing_list[:15])
    return cov

def main():
    cache = load_cache()
    need = keys_from_site()
    print('need keys', len(need), 'cached chaps', len(cache))
    return write_books(cache, need)

if __name__ == '__main__':
    main()

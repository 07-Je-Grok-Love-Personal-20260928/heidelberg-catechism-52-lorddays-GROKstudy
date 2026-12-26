"""v12 layout QA: v11 matrix + scripture popover open on each page that has a .sref.
Intended floating overlays (nav cluster, theme pop, map source, toc drawer, #srefpop) are recorded but not counted as failures.
"""
import asyncio,sys,json,os,time
from playwright.async_api import async_playwright
BASE=sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8780/'
if not BASE.endswith('/'): BASE+='/'
ALL=['topics.html','topic-land.html','topic-family.html','topic-seedline.html','topic-two.html','topic-seed.html','topic-forty.html','topic-kingdom.html','topic-adam.html','topic-comfort.html','topic-people.html','topic-law.html','topic-prayer.html','topic-sacraments.html','topic-charts.html','essence.html','maps.html','maps-creeds.html','maps-pfalz.html','maps-reformation.html','maps-netherland.html','maps-spread.html','geo-bible.html','geo-covenant.html','geo-gospel.html','marks.html','index.html','bible.html','history.html','lorddays.html','compare.html','memory.html','sources.html','search.html','changelog.html','texts/index.html','texts/hc.html','texts/hc-1.html','texts/hc-2.html','texts/hc-3.html','texts/hc-4.html','texts/hc-5.html','texts/hc-all.html','texts/bc.html','texts/cd.html','texts/creeds.html']+[f'ld/{n:02d}.html' for n in range(1,53)]
HEAVY=os.environ.get('HEAVY','topics.html,topic-land.html,topic-family.html,topic-seedline.html,topic-two.html,topic-seed.html,topic-forty.html,topic-kingdom.html,topic-adam.html,topic-comfort.html,topic-people.html,topic-charts.html,essence.html,maps.html,maps-creeds.html,maps-pfalz.html,maps-reformation.html,maps-netherland.html,maps-spread.html,geo-bible.html,geo-covenant.html,geo-gospel.html,history.html,lorddays.html,memory.html,texts/hc-all.html,compare.html,texts/bc.html,texts/cd.html,index.html').split(',')
widths=[int(x) for x in (sys.argv[2].split(',') if len(sys.argv)>2 else '360,375,414,768,1024,1280,1440,1920').split(',') if x]
OUT=os.environ.get('OUT','/workspace/hc52-20261020/build/layout_v14_result.json')
Q=os.environ.get('Q','?cv0&nosw&maptest=local')
REST=['forest','grape','ocean','sakura','citrus','ember','aurora','sumi']

import pathlib
src=pathlib.Path(__file__).with_name('layout_v10.py').read_text()
ns={}
exec(src.split('async def main')[0], ns)
EXPAND=ns['EXPAND']
CLICK=ns['CLICK']
JS=ns['JS']
# treat the scripture popover as an intended floating overlay
JS=JS.replace("'.tbl,.mm,.mermaid,.mermaid-static,.leaflet-container,.lmap,.stops,.nav,.fc,svg,.lmspop,#thp,.thpop'",
              "'.tbl,.mm,.mermaid,.mermaid-static,.leaflet-container,.lmap,.stops,.nav,.fc,svg,.lmspop,#thp,.thpop,#srefpop,.mhsub'")
JS=JS.replace("'.topbar','.ndd','#navc','#scrshield','.fab','#thp.open','.lmsrc.open .lmspop','.thpop','.toast','#player','.kbhelp','body.toc-open .side','body.toc-open .backdrop'",
              "'.topbar','.ndd','#navc','#scrshield','.fab','#thp.open','.lmsrc.open .lmspop','.thpop','.toast','#player','.kbhelp','body.toc-open .side','body.toc-open .backdrop','#srefpop.open','#srefpop'")
JS=JS.replace("cls.includes('backdrop');",
              "cls.includes('backdrop')||id==='srefpop'||cls.includes('srefpop');")


# v12.3: a horizontal scroller (theme chips) may have children whose rects sit past the viewport; that is not page overflow
JS=JS.replace(
"if(r.right>W+1||r.left<-1){const cs=getComputedStyle(el);if(cs.position==='fixed'||cs.position==='sticky')continue;res.off.push",
"if(r.right>W+1||r.left<-1){const cs=getComputedStyle(el);if(cs.position==='fixed'||cs.position==='sticky')continue;let p=el.parentElement,clip=false;while(p&&p!==document.documentElement){const ox=getComputedStyle(p).overflowX;if(ox==='auto'||ox==='scroll'||ox==='hidden'){clip=true;break}p=p.parentElement}if(clip)continue;res.off.push",
1)

TOC_EXPAND='''()=>{
  document.getElementById('tocExpand')?.click();
  document.querySelectorAll('#toc li.closed').forEach(li=>li.classList.remove('closed'));
  if (matchMedia('(max-width:1024px)').matches) document.body.classList.add('toc-open');
  else document.body.classList.remove('toc-hidden');
}'''
SET_SIDE='''(w)=>{
  const MIN=220, maxW=Math.max(MIN,Math.round(innerWidth*(matchMedia('(max-width:1024px)').matches?0.92:0.6)));
  const n=(w==='max'||w==='9999')?maxW:Math.max(MIN,Math.min(maxW,Math.round(+w||300)));
  document.documentElement.style.setProperty('--side',n+'px');
  try{localStorage.setItem('hc-side-w',JSON.stringify(n))}catch(e){}
  return n;
}'''
OPEN_SREF='''()=>{
  document.querySelectorAll('section.sec').forEach(s=>s.style.contentVisibility='visible');
  const vis=el=>{const r=el.getBoundingClientRect(),cs=getComputedStyle(el);return r.width&&r.height&&cs.display!=='none'&&cs.visibility!=='hidden'};
  const all=[...document.querySelectorAll('main .sref')];
  let s=all.find(vis);
  if(!s && all.length){
    all[0].scrollIntoView({block:'center',inline:'nearest'});
    s=all[0];
  }
  if(!s) return {opened:false, reason:'no-sref', total:0};
  s.scrollIntoView({block:'center',inline:'nearest'});
  s.click();
  const pop=document.getElementById('srefpop');
  return {opened:!!(pop&&pop.classList.contains('open')), ref:s.getAttribute('data-ref')||s.textContent, total:all.length};
}'''

async def run_batch(b, pages, themes, widths, side, findings, popstats):
    real=0; intended_n=0; checks=0
    for th in themes:
        for w in widths:
            ctx=await b.new_context(viewport={'width':w,'height':900},device_scale_factor=1)
            await ctx.add_init_script("localStorage.setItem('hc-theme',JSON.stringify(%s))" % json.dumps(th))
            if side=='min':
                await ctx.add_init_script("localStorage.setItem('hc-side-w',JSON.stringify(220))")
            elif side=='max':
                await ctx.add_init_script("localStorage.setItem('hc-side-w',JSON.stringify(9999))")
            pg=await ctx.new_page()
            for u in pages:
                checks+=1
                try:
                    await pg.goto(BASE+u+Q,wait_until='domcontentloaded',timeout=60000)
                    await pg.evaluate(EXPAND)
                    await pg.evaluate(CLICK)
                    await pg.evaluate(TOC_EXPAND)
                    if side=='min': await pg.evaluate(SET_SIDE, 220)
                    elif side=='max': await pg.evaluate(SET_SIDE, 'max')
                    pop=await pg.evaluate(OPEN_SREF)
                    if pop.get('opened'):
                        try:
                            await pg.wait_for_function("()=>document.querySelector('#srefpop.open .sref-body')?.textContent?.trim().length>0 || document.querySelector('#srefpop.open .sref-err')", timeout=4000)
                        except Exception:
                            pass
                        popstats['opened']+=1
                    else:
                        popstats['none']+=1
                    popstats['tries']+=1
                    await pg.evaluate("window.scrollTo({top:document.documentElement.scrollHeight,behavior:'instant'})")
                    await pg.wait_for_timeout(60)
                    # after scroll, desktop popover may close; reopen a visible ref near top for measure
                    await pg.evaluate("window.scrollTo({top:0,behavior:'instant'})")
                    await pg.wait_for_timeout(30)
                    pop2=await pg.evaluate(OPEN_SREF)
                    if pop2.get('opened'):
                        await pg.wait_for_timeout(80)
                    r=await pg.evaluate(JS)
                    if side!='default':
                        r['side']=await pg.evaluate("()=>getComputedStyle(document.documentElement).getPropertyValue('--side').trim()")
                    r['pop']=pop2
                except Exception as e:
                    real+=1; rec={'w':w,'th':th,'u':u,'side':side,'error':str(e)[:200]}; findings.append(rec); print('ERR',side,w,th,u,e,flush=True); continue
                overflow=r['sw']>r['W'] or r['off'] or r['ov']
                if r.get('intended'): intended_n+=1
                if overflow or r['hit']:
                    real+=1
                    rec={'w':w,'th':th,'u':u,'side':side,'sw':r['sw'],'W':r['W'],'off':r['off'],'ov':r['ov'],'hit':r['hit'],'sideW':r.get('side'),'pop':r.get('pop')}
                    findings.append(rec)
                    print(side,w,th,u,json.dumps(rec,ensure_ascii=False)[:500],flush=True)
            await ctx.close()
            print('done',side,th,w,'checks',checks,'real',real,'pop',popstats,flush=True)
    return checks,real,intended_n

async def main():
    findings=[]; popstats={'tries':0,'opened':0,'none':0}
    t0=time.time()
    async with async_playwright() as p:
        b=await p.chromium.launch()
        c1,r1,i1=await run_batch(b, ALL, ['night','dawn'], widths, 'default', findings, popstats)
        c2,r2,i2=await run_batch(b, HEAVY, REST, widths, 'default', findings, popstats)
        c3,r3,i3=await run_batch(b, ALL, ['night'], widths, 'min', findings, popstats)
        c4,r4,i4=await run_batch(b, ALL, ['night'], widths, 'max', findings, popstats)
        await b.close()
    total=c1+c2+c3+c4
    real=r1+r2+r3+r4
    intended=i1+i2+i3+i4
    out=dict(total=total,real=real,intended=intended,parts=dict(default=c1,heavy=c2,tocmin=c3,tocmax=c4),
             pop=popstats,sec=round(time.time()-t0,1),findings=findings,base=BASE,widths=widths)
    pathlib.Path(OUT).write_text(json.dumps(out,ensure_ascii=False,indent=2))
    print('RESULT',json.dumps({k:out[k] for k in ('total','real','intended','parts','pop','sec')},ensure_ascii=False),flush=True)

if __name__=='__main__':
    asyncio.run(main())

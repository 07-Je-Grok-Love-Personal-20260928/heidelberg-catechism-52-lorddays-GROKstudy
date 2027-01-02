from common import *
def plain(s): return re.sub(r'<sup>.*?</sup>','',s).replace('<','\u003c') if False else re.sub('<[^>]+>','',re.sub(r'<sup>.*?</sup>','',s))
idx=[]
for ld in D['hc']:
    for q in ld['qas']:
        idx.append(dict(k='海德堡',t=f'{LDI[ld["n"]]} 主日{ld["n"]} · {q["q"]}',x=plain(' '.join(q['a'])),u=f'ld/{ld["n"]:02d}.html#q{qnum(q)}'))
    no=N[ld['n']]
    idx.append(dict(k='解读',t=f'{ld_label(ld["n"])}（本站解读）',x=' '.join([re.sub(r'[*=~_:!]{2}','',T[ld['n']][0]),no['k'],no['big'],no['cov'],no['why'],no['hard']]),u=f'ld/{ld["n"]:02d}.html'))
for a in D['bc']: idx.append(dict(k='比利时信条',t=a['title'],x=plain(' '.join(a['paras'])),u=f'texts/bc.html#bc{a["n"]}'))
for s in D['cd']:
    for a in s['arts']: idx.append(dict(k='多特信经',t=f'{s["title"]} · {a["title"]}',x=plain(' '.join(a['paras'])),u=f'texts/cd.html#cd{s["sec"]}-{a["n"]}'))
for c in D['creeds']: idx.append(dict(k='普世信经',t=c['title'],x=plain(' '.join(c['text'])),u=f'texts/creeds.html#{c["slug"]}'))
os.makedirs(SITE+'/assets/data',exist_ok=True)
json.dump(idx,open(SITE+'/assets/data/search.json','w'),ensure_ascii=False,separators=(',',':'))
srch=f'''<section class="card reveal">
<input id="q" class="tocsearch" style="font-size:17px;padding:12px 16px;margin-top:10px" placeholder="例如：安慰、称义、圣餐、拣选、阿们" autofocus>
<div class="btns" id="kinds" style="margin-top:10px"></div></section>
<section class="sec"><h2 id="search-how"><span class="ico">🧭</span>怎样检索</h2><h3 id="search-q"><span class="ico">⌨️</span>输入关键字，结果即时过滤</h3><h4 id="search-eg"><span class="ico">💡</span>例如：安慰、称义、圣餐、拣选、阿们</h4><h3 id="search-kind"><span class="ico">🗂️</span>按文献种类筛选</h3><p class="small muted">用上方按钮限定：海德堡、比利时信条、多特信经、普世信经或解读。</p></section>
<section class="sec"><h2 id="res"><span class="ico">📋</span>结果 <span id="cnt" class="small muted"></span></h2><div id="out" class="grid g2"></div></section>
<script>(function(){{let D=[],kind='全部';const q=document.getElementById('q'),out=document.getElementById('out'),cnt=document.getElementById('cnt'),kd=document.getElementById('kinds');
const esc=s=>s.replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]));
function hl(t,w){{if(!w)return esc(t);const i=t.indexOf(w);if(i<0)return esc(t.slice(0,120))+'…';const a=Math.max(0,i-50);return(a?'…':'')+esc(t.slice(a,i))+'<mark>'+esc(w)+'</mark>'+esc(t.slice(i+w.length,i+w.length+90))+'…'}}
function run(){{const w=q.value.trim();let r=D.filter(d=>(kind==='全部'||d.k===kind)&&(!w||d.t.includes(w)||d.x.includes(w)));cnt.textContent='共 '+r.length+' 条'+(r.length>80?'（显示前 80 条）':'');
out.innerHTML=r.slice(0,80).map(d=>'<a class="card lift" href="'+d.u+'"><span class="chip">'+d.k+'</span><h3 style="margin:8px 0 4px;font-size:17px">'+(w&&d.t.includes(w)?d.t.split(w).map(esc).join('<mark>'+esc(w)+'</mark>'):esc(d.t))+'</h3><p class="small muted" style="margin:0">'+hl(d.x,w)+'</p></a>').join('')}}
fetch('assets/data/search.json').then(r=>r.json()).then(j=>{{D=j;['全部','海德堡','比利时信条','多特信经','普世信经','解读'].forEach(k=>{{const b=document.createElement('button');b.className='btn'+(k==='全部'?' pri':'');b.textContent=k;b.onclick=()=>{{kind=k;[...kd.children].forEach(x=>x.classList.toggle('pri',x===b));run()}};kd.appendChild(b)}});
const u=new URLSearchParams(location.search).get('q');if(u)q.value=u;run()}});q.addEventListener('input',run)}})()</script>'''
page('search.html','全文搜索',srch,'海德堡要理问答、比利时信条、多特信经、普世信经全文搜索')
V1=[('GitHub Pages（旧仓库名，仓库更名后已失效）','https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-20261020-v1-GROKstudy/'),('Surge','https://heidelberg-catechism-52-lorddays-20261020-v1-grokstudy.surge.sh'),('Netlify','https://heidelberg-catechism-52-lorddays-20261020-v1-grokstudy.netlify.app')]
V2=[('GitHub Pages','https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-GROKstudy/'),('Surge','https://heidelberg-catechism-52-lorddays-20261020-v2-grokser.surge.sh'),('Netlify','https://heidelberg-catechism-52-lorddays-20261020-v2-grokser.netlify.app')]
v2changes=['📱 手机端圣约神学流程图改为竖排“盟约阶梯”，平板与桌面仍显示 Mermaid 流程图；其余流程图在手机上按原始比例横向滑动，文字清晰。',
'🪔 52 个主日全部新增“深化”板块：一个圣经画面、如何指向基督、一句祷告、两道小组/家庭讨论题（共 208 条新内容）。',
'🔎 新增全文搜索页：129 问、37 条比利时信条、多特信经全部条文、三大信经与 52 篇解读，可按类别筛选并高亮关键词。',
'🆕 新增版本徽章（顶栏）与本更新记录页。',
'⚡ 性能：脚本 defer；Mermaid 只在图表接近可视区时才加载；地图库 Leaflet 改为按需加载；手机端减少毛玻璃模糊层以提升滚动流畅度；长列表卡片使用 content-visibility；图片标注尺寸并懒加载。',
'🎨 主题在页面渲染前即应用（无闪烁）；表格首列不折行；打印样式优化。',
'🏷️ 仓库更名为 heidelberg-catechism-52-lorddays-GROKstudy（保留全部历史），GitHub Pages 地址随之更新；全站只用相对路径。',
'✅ 原文逐字校验仍为 0 处差异；375 / 768 / 1440 三种宽度的溢出检测重新跑过；截图全部重拍。']
V10=[('GitHub Pages','https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-GROKstudy/'),('Surge','https://heidelberg-catechism-52-lorddays-20261114-v10-grokstudy.surge.sh'),('Netlify','https://heidelberg-catechism-52-lorddays-20261114-v10-grokstudy.netlify.app')]
V11=[('GitHub Pages','https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-GROKstudy/'),('Surge','https://heidelberg-catechism-52-lorddays-20261114-v11-grokstudy.surge.sh'),('Netlify','https://heidelberg-catechism-52-lorddays-20261114-v11-grokstudy.netlify.app')]
V12=[('GitHub Pages','https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-GROKstudy/'),('Surge','https://heidelberg-catechism-52-lorddays-20261129-v12-grokstudy.surge.sh'),('Netlify','https://heidelberg-catechism-52-lorddays-20261129-v12-grokstudy.netlify.app')]
V12_1=[('GitHub Pages','https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-GROKstudy/'),('Surge','https://heidelberg-catechism-52-lorddays-20261129-v12-1-grokstudy.surge.sh'),('Netlify','https://heidelberg-catechism-52-lorddays-20261129-v12-1-grokstudy.netlify.app')]
V12_2=[('GitHub Pages','https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-GROKstudy/'),('Surge','https://heidelberg-catechism-52-lorddays-20261205-v12-2-grokstudy.surge.sh'),('Netlify','https://heidelberg-catechism-52-lorddays-20261205-v12-2-grokstudy.netlify.app')]
V12_3=[('GitHub Pages','https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-GROKstudy/'),('Surge','https://heidelberg-catechism-52-lorddays-20261205-v12-3-grokstudy.surge.sh'),('Netlify','https://heidelberg-catechism-52-lorddays-20261205-v12-3-grokstudy.netlify.app')]
V13=[('GitHub Pages','https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-GROKstudy/'),('Surge','https://heidelberg-catechism-52-lorddays-20261211-v13-grokstudy.surge.sh'),('Netlify','https://heidelberg-catechism-52-lorddays-20261211-v13-grokstudy.netlify.app')]
V14=[('GitHub Pages','https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-GROKstudy/'),('Surge','https://heidelberg-catechism-52-lorddays-20261226-v14-grokstudy.surge.sh'),('Netlify','https://heidelberg-catechism-52-lorddays-20261226-v14-grokstudy.netlify.app')]
v14changes=['🧭 导航与目录重构（学习参考站 whole-bible-study-continental-GROKstudy）：顶栏改为 6 组编号下拉菜单（① 要理问答 · ② 圣经专题 · ③ 历史地图 · ④ 信条原文 · ⑤ 速记工具 · ⑥ 资料），带 1.1–6.2 编号与副标题；侧栏本页目录新增「1级 / 2级 / 3级 / 全部」层级展开条与关闭按钮，并与分组编号全站导航卡片完全同步；保持可隐藏、可拖动调宽（220px–60vw / 手机 92vw）。','🏠 首页内容优先重构：标题精简为「海德堡要理问答」，首屏直接进入「唯一的安慰：全书精华 → 三重结构（罪·恩·谢）→ 52 主日一览 → 三大支柱 → 思维导图 → 四幕剧」；学习路径、十套配色、颜色与快捷键指南移至倒数第二节。','🧹 正文降噪与注释归底：清理全站标题与导语中的冗余括注（如「全站统一」「保存在本机」「可点击」「原文」等），移除速记中心页中图例卡片与侧栏底部小图例，将所有说明与地图底图版权统一收拢至每页最底部可折叠的「资料来源与说明」（含 10 个嵌入地图的专题页）。','🧩 新增 3 个欧陆改革宗专题页：🪨 十诫与律法（主日34–44，律法三重功用）、🙏 主祷文与祷告（主日45–52，感恩首要部分与六项祈求）、💧 圣礼：洗礼与圣餐（主日25–30，恩约记号印证与四派圣餐观对照），同步接入专题总览、各类图谱索引、导航、搜索与 sitemap（全站 98 页）。','⚡ 排版与顺滑度优化：移除闪卡项级 content-visibility（消除速记页滚动重排抖动），为卡片与表格增加 layout/style containment，优化卡片与表格留白；全站 10 套主题对比度 0 失败，和合本修订版 2010 经文弹窗全站审计通过。']
V9=[('GitHub Pages','https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-GROKstudy/'),('Surge','https://heidelberg-catechism-52-lorddays-20261024-v9-grokstudy.surge.sh'),('Netlify','https://heidelberg-catechism-52-lorddays-20261024-v9-grokstudy.netlify.app')]
V8=[('GitHub Pages（与 v10 同一地址，现显示最新版）','https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-GROKstudy/'),('Surge','https://heidelberg-catechism-52-lorddays-20261023-v8-grokstudy.surge.sh'),('Netlify','https://heidelberg-catechism-52-lorddays-20261023-v8-grokstudy.netlify.app')]
V7=[('GitHub Pages（与 v10 同一地址，现显示最新版）','https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-GROKstudy/'),('Surge','https://heidelberg-catechism-52-lorddays-20261023-v7-grokstudy.surge.sh'),('Netlify','https://heidelberg-catechism-52-lorddays-20261023-v7-grokstudy.netlify.app')]
V6=[('GitHub Pages（与 v10 同一地址，现显示最新版）','https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-GROKstudy/'),('Surge','https://heidelberg-catechism-52-lorddays-20261021-v6-grokstudy.surge.sh'),('Netlify','https://heidelberg-catechism-52-lorddays-20261021-v6-grokstudy.netlify.app')]
V5=[('GitHub Pages（与 v10 同一地址，现显示最新版）','https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-GROKstudy/'),('Surge','https://heidelberg-catechism-52-lorddays-20261021-v5-grokstudy.surge.sh'),('Netlify','https://heidelberg-catechism-52-lorddays-20261021-v5-grokstudy.netlify.app')]
V4=[('GitHub Pages（与 v10 同一地址，现显示最新版）','https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-GROKstudy/'),('Surge','https://heidelberg-catechism-52-lorddays-20261021-v4-grokser.surge.sh'),('Netlify','https://heidelberg-catechism-52-lorddays-20261021-v4-grokser.netlify.app')]
V3=[('GitHub Pages（与 v10 同一地址，现显示最新版）','https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-GROKstudy/'),('Surge','https://heidelberg-catechism-52-lorddays-20261020-v3-grokser.surge.sh'),('Netlify','https://heidelberg-catechism-52-lorddays-20261020-v3-grokser.netlify.app')]
V2=[('GitHub Pages（与 v10 同一地址，现显示最新版）','https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-GROKstudy/'),('Surge','https://heidelberg-catechism-52-lorddays-20261020-v2-grokser.surge.sh'),('Netlify','https://heidelberg-catechism-52-lorddays-20261020-v2-grokser.netlify.app')]
REL='https://github.com/07-Je-Grok-Love-Personal-20260928/heidelberg-catechism-52-lorddays-GROKstudy/releases/tag/'
v3changes=['⚡ 流畅度重构：毛玻璃 backdrop-filter 只保留在顶栏、悬浮按钮与提示条；卡片改为“伪玻璃”渐变；背景改为预模糊的径向渐变云层，只用 transform 漂移（不再对大面积元素做 filter:blur 动画）；各 section 使用 content-visibility:auto；目录高亮改用 IntersectionObserver，进度条使用 CSS scroll-timeline（不支持时用 rAF）；所有监听器 passive；支持 prefers-reduced-motion。',
'↔️ 左侧目录可拖动右边缘调整宽度（220px – min(640px, 70vw)），支持鼠标、触屏与键盘方向键，宽度保存在本机；双击把手恢复默认；长标题单行省略并带悬停提示。',
'📑 目录改为三级编号树：一级“一、二、三”，二级“1. 2.”，三级“1.1”；每级可折叠，提供“全部展开 / 全部折叠”，滚动时自动展开并高亮当前所在小节。',
'🖍️ 新增笔记标记系统：高亮、粗体金、蓝实线（定义）、橙波浪线（难点）、红虚线（对比/错误立场）、红字（警示）、经文标签；五类提示框：核心 · 难点 · 易错 · 金句 · 记忆钩。顶栏 🖍️ 或 M 键一键显示/隐藏。原文只包标签，文字一字不改（校验 0 差异）。',
'💎 每个主日新增“精华速览”：五问提要（论题 · 为什么 · 写了什么 · 怎么活 · 圣经与圣约）、逐字金句、易错提醒，以及“关联星图”（各问与关键词、比利时信条、多特信经、威斯敏斯特的连线动画）和 52 主日位置条。',
'📊 新增图表：首页 129 问三部分比例条、52 主日问答数柱状图（可点击）；对比页“覆盖度图”；原文中心卡片进度条；动画只用 transform / stroke-dashoffset。',
'🧭 结构收紧：顶栏导航精简为 8 项（修复约 1024px 宽度时最后一项被截断），新增“原文中心”汇总四部原文；52 主日总览按 17 个主题分组；主日页重排为 精华 → 原文 → 整体 → 局部 → 对照 → 应用（分页签）→ 记忆 → 延伸。',
'✅ 校验：原文逐字比对 0 差异（含金句）；375 / 768 / 1440 全部页面无横向溢出；Playwright 测试目录拖动与折叠；截图全部重拍（v3-*）。']
v4changes=['🏷️ 统一的“主日图标 + 标题”总表：52 个主日各有专属图标与具体标题（如“✝️ 主日1 · 唯一的安慰”“🪞 主日2 · 律法照出我的愁苦”），全站共用——原文阅读版目录、侧栏 52 主日速览、总览、主日页标题与翻页、速记卡片/口诀表/测验、搜索结果。',
'📑 原文目录重做：要理问答为 部（💜引言 / 💔第一部 / ✝️第二部 / 🌿第三部）→ 主题（🩸子神和我们的得赎、🕊️圣灵神和我们的成圣、⚖️称义、📖圣言与圣礼、💧洗礼、🍞圣餐、🪨十诫、🙏祷告）→ 主日（编号＝主日号）→ 问 的四级可折叠树，不再出现“1. 主日1”或重复的部名；比利时信条按 12 个主题分组，37 条用原文条目标题＋图标＋条号；多特信经四项各配图标，条目用原文标题，错谬反驳单独标注。',
'🧭 侧栏“52 个主日速览”改为按四部分组、带编号与图标，与页内目录同步；在主日页自动展开并高亮当前主日。',
'🖍️ 标记增加：全部 129 问都有原文关键短语标记（共 215 处，原文文字不变）；术语词表扩充，每段最多 4 处。',
'💎 每个主日新增“核心经文”（各问第一条经文出处，取自原文脚注）与“承上启下”链条（上一主日 → 本主日 → 下一主日）。',
'🎮 新互动：🧩 拖动排序挑战（按住拖动或 ↑↓，FLIP 动画）、✍️ 填空背诵（由标记短语自动生成并判分）、🎲 “这一问属于哪个主日？”归属挑战（得分与最佳连对）、可点击的关联星图（节点跳到对应问答 / 信条 / 搜索）、总览卡片悬停显示论题。',
'📊 新图表：各问经文出处数量条形图（可点击）、比利时信条 37 条 12 主题环形图（可点击扇区）、速记中心学习进度环与四部分进度条、首页数字滚动计数；动画以 transform / opacity 为主（进度环与星图连线是一次性的 stroke 描边动画）。',
'✅ 校验：原文逐字 0 差异；全部页面 375 / 768 / 1024 / 1440 无溢出；Playwright 目录 + 互动测试全部通过；v3 → v4 性能对比见 README。']
v5changes=['⏳ 历史时间线扩充到 36 个事件，分为五个时期（背景 / 普法尔茨 / 尼德兰 / 多特 / 传承），新增苏黎世辩论、重洗派、加尔文《教会法令》、特伦托会议、《苏黎世协议》、圣像破坏、八十年战争、《誓绝法案》、十二年停战、奥尔登巴内费尔特、威斯特伐利亚、1834 分离运动、北美改革宗教会等；每个事件尽量附上相关主日链接。',
'🎚️ 时间线概览条（36 个圆点依次弹出，点击跳到事件；大圆点＝与主日相关）＋“时期”筛选按钮，筛选会同步淡化地图上的地点。',
'🗺️ 地图升级：21 个地点（新增马尔堡、特伦托、安特卫普、伦敦），按时期着色，弹窗列出相关主日；21 张地点卡片可“在地图上查看”（飞到该地并打开弹窗）；4 条路线可开关（乌尔西努求学、要理问答北传、比利时信条之路、新增“圣餐之争”路线）。',
'🏞️ 区域文化：六个舞台卡片（选帝侯普法尔茨、瑞士城市共和国、萨克森、南尼德兰、荷兰共和国、流亡社区），每张列出政体 / 语言或宗教 / 经济 / 与信条的关系。',
'🔭 每个主日新增“从整体到局部：六级缩放”——圣经大戏（创造 / 堕落 / 救赎 / 完成 / 回应）→ 圣约阶段 → 教义主题 → 要理问答的部与主题 → 本主日 → 各问，逐级展开动画；以及“八个视角罗盘”（整本圣经、圣约、圣经画面、指向基督、历史背景、核心要点、难点、应用），点击翻开一句话并跳到详解。',
'🧩 圣经页新增“52 主日 × 圣经大戏”教义主题矩阵（13 个教义主题 × 5 幕，点击进入主日）；与主日页的缩放使用同一张映射表。',
'⚖️ 对比页新增：“三个处境 → 三份文件”问题—文件—回答流程（说明为什么是三份而不是一份）；可点击的三圆维恩图（独有重点 / 两两共同 / 共同核心）；“抗辩派五条 vs 多特 vs 海德堡 vs 比利时”对照表。',
'🎧 连续朗读播放器：主日页与原文阅读版一键“连续朗读”，底部播放条支持 上一段 / 播放暂停 / 下一段 / 语速 / 进度，当前朗读的问答高亮并自动滚动到视野内（使用浏览器自带语音，效果取决于系统中文语音）。',
'✅ 校验：原文逐字 0 差异；全部页面 375 / 768 / 1024 / 1440 无溢出；Playwright 测试（新增地图飞行、时期筛选、朗读播放器、缩放与罗盘测试）；v4 → v5 性能对比见 README。']
v13changes=[
'🧩 新增「专题」：总览页 topics.html 用视觉卡片网格进入 11 个专题页：地、家族、血脉、二分、女人后裔与蛇的后裔、40、王国、从亚当到基督、苦难与安慰、重要人物、各类图谱。',
'📖 每个专题按同一结构编排：故事线、时间线、背景；地理相关的专题嵌入示意图 + 实时交互地图（圣约之路、出埃及、亚伯拉罕之路、福音地理、保罗旅程、普法尔茨、两位作者）；图表包括家谱、两栏对照表、流程图、思维导图、计数图；另有记忆骨架、相关主日 / 问答链接。内容只谈本质，从圣经神学与圣约神学角度整理，持守欧陆改革宗立场。',
'⚖️ 「二分」按成对对照理解：行为之约与恩典之约、两个亚当、律法与福音、女人的后裔与蛇的后裔，四组两栏对照表。',
'🔗 经文出处可点击弹出和合本修订版；图表中的时间线、家谱、计数图改为 HTML，图中经文也可点击；思维导图 / 流程图内的经文在图下列出可点击的「图中经文」。',
'🧭 顶栏与侧栏导航、构建时三级目录、sitemap、Service Worker 预缓存、全文搜索索引、首页学习路径都加入专题。资料来源说明仍在每页最底部。',
]
v12_3changes=[
'🗺️ 把原来很长的地图总页拆成短的总览页和 7 个专题分页，每页大约 2–3 组「概念示意图 + 实时地图」：普法尔茨与海德堡、普世信经与大公会议、改教传播与两位作者、尼德兰 / 比利时信条与多特、译本之路与今日认信、圣约之路、福音地理与保罗旅程。总览页用视觉卡片网格进入各专题，本身不挂载实时地图。旧锚点 maps.html#m-creeds 等会自动跳到对应分页。导航、构建时三级目录、每页底部资料说明、sitemap、Service Worker 预缓存和交叉链接一并更新。',
'⚡ 实时地图改为：靠近视口约 300ms 且滚动空闲后再挂载（不再等滚动结束后 1–2 秒）。各专题页把第一组实时地图放在首屏附近，宽屏仍是示意图在左、实时图在右。',
'📊 手机流畅度（375×812、DPR 3，三次中位数，?nosw&cv0）：地图总览 59.8（v12.2 单页长地图为 56.2，目标 ≥57）；圣经地理总览 59.7；maps-creeds 59.5、maps-pfalz 59.2、maps-reformation 59.5、maps-netherland 59.3、maps-spread 59.3、geo-covenant 59.1、geo-gospel 59.5。首页 59.8、速记 59.6（与 v12.2 持平），本质核心 59.8（v12.2 为 58.8）。各专题三次中偶有一次低于 57（例如 pfalz 第三次 54.7），中位数均达标。',
'📚 资料来源说明仍全部放在每页最底部「资料来源与说明」（亦为目录最后一项）。原文逐字 2,712 块 + 53 条金句 0 差异；RCUV 浮层 2,290 个节次键，成功 2,288（未对应 2 处仍为林后13:14、路23:17 的版本分节差异）；十套主题 WCAG AA（FAILS 0）。布局矩阵（EXPAND + 点击 + 经文浮层，目录最小 / 最大宽度）：83 页 × 8 宽 × night+dawn（1,328）+ 18 个重页（含地图总览与全部专题）× 其余 8 套主题 × 8 宽（1,152）+ 目录最小 / 最大各 83 页 × 8 宽 × night（各 664），合计 3,808 次，0 溢出、0 非设计重叠（用时 819 秒；intended 浮动层 2,239 次；浮层成功打开 2,220 / 3,808）。Lighthouse 性能（本机 8780，1 次）：index 98、memory 97、essence 95（与 v12.2 持平）；地图总览 94（v12.2 单页为 81）、圣经地理总览 99；专题页因约 300ms 即挂载实时地图，分数为 maps-creeds 71、maps-pfalz 79、maps-reformation 86、maps-netherland 71、maps-spread 87、geo-covenant 46（LCP 偏长）、geo-gospel 74，未到 90。',
'🌐 发布到新的 v12.3 域名：Surge heidelberg-catechism-52-lorddays-20261205-v12-3-grokstudy.surge.sh；新建同名 Netlify 站点；GitHub Pages 更新为 v12.3。v12.2 / v12.1 / v12 / v11 / v10 的 Surge 与 Netlify 保留；既有 tag 不移动。',
]
v12_2changes=[
'🗺️ 地图页流畅度：实时地图进入视口附近才挂载（IntersectionObserver，约 80px 边距），同时在场的 WebGL 上下文最多 2 个；滚出视口即卸载并留下构建时 SVG 示意图；滚动一开始就暂停并卸掉所有实时地图的渲染循环。概念示意图离屏时换成等高占位，滚动结束后再挂回，动画只在可见时播放。',
'📊 手机流畅度（375×812、DPR 3，三次中位数，?nosw&cv0）：地图页由 v12.1 的 47.8 fps 升至 56.2 fps（三次 56.0 / 56.2 / 56.6）。目标是 ≥57，仍差 0.8；余下开销来自地图页本身很长（约 11 组图、约 40,000px、约 5,000 个 DOM 节点）。首页 59.8（与 v12.1 持平），速记 59.6（v12.1 为 59.3），本质核心 58.8（v12.1 为 59.8；三次中有一次 53.3，当时箱负载升高）。',
'📚 再次检查全部 76 页（含 essence.html 与新增地图节）：把仍留在正文里的出处说明移入底部「资料来源与说明」。页内专属说明 275 条，另加 76 条公共版权声明；中途残留 0 处。涉及圣经与圣约页的 ccifellowship / OPC 出处、对比页比利时信条第9条出处，以及多特信经「结论」未收录说明。',
'✨ 轻度增补：本质核心页增加「三问核验」记忆清单（主日1 / 第65问 / 第86问）；资料栏与版本徽标略作视觉整理。仍只谈欧陆改革宗本质，不改原文。',
'✅ 校验：原文逐字 2,712 块 + 53 条金句 0 差异；RCUV 浮层 2,289 个节次键，成功 2,287（未对应 2 处仍为林后13:14、路23:17 的版本分节差异）；十套主题 WCAG AA（FAILS 0）。布局矩阵（EXPAND + 点击 + 经文浮层，目录最小 / 最大宽度）：76 页 × 8 宽 × night+dawn（1,216）+ 11 个重页 × 其余 8 套主题 × 8 宽（704）+ 目录最小 / 最大各 76 页 × 8 宽 × night（各 608），合计 3,136 次，0 溢出、0 非设计重叠（用时 702 秒；intended 浮动层 1,778 次；浮层成功打开 2,211 / 3,136）。Lighthouse 性能（本机 8780，1 次，箱负载约 4）：index 98、memory 97、essence 95、maps 81；四处 CLS 均为 0。',
'🌐 发布到新的 v12.2 域名：Surge heidelberg-catechism-52-lorddays-20261205-v12-2-grokstudy.surge.sh；新建同名 Netlify 站点；GitHub Pages 更新为 v12.2。v12.1 / v12 / v11 / v10 的 Surge 与 Netlify 保留；既有 tag 不移动。',
]
v12_1changes=[
'🗺️ 新增 3 组「示意图 + 实时地图」：① 三大普世信经地理（耶路撒冷、尼西亚、君士坦丁堡、迦克墩、亚历山太、罗马；6 地、3 线、3 个文化区域）；② 比利时信条之路（蒙斯、图尔奈、瓦朗谢讷、安特卫普、布鲁塞尔、韦瑟尔、埃姆登、多德雷赫特；8 地、3 线、3 区）；③ 圣约之路（吾珥、哈兰、示剑、别是巴、西奈、锡安、巴比伦、伯利恒；8 地、4 线、3 区）。历史页新增 2 个文化区域：地中海普世教会、圣约地理。地图总数由 13 增至 16。',
'💎 新页 essence.html「本质核心」八个模块：一项认信、圣经大故事、圣约神学、救恩次序、律法三重功用、蒙恩管道、记忆骨架；含五幕讲解（类视频）、三项联合信条交叠示意图、救恩次序示意、3 张流程图。新经文出处自动接入和合本修订版浮层。首页学习路径增「本质」入口。',
'✨ 配色：夜色与黎明的天空渐变更鲜明，云层略提高透明度；滚动时关闭顶栏与浮层的 backdrop-filter，减轻合成负担。',
'📱 修正手机经文抽屉可能超出视口底部约 18–24px：改用 svh/dvh 限制高度，并用 visualViewport 计算底部内边距。',
'✅ 校验：原文逐字 2,712 块 + 53 条金句 0 差异；和合本引语 0 差异；十套主题 WCAG AA（FAILS 0）。布局矩阵与流畅度见发布后补记。',
]
v12changes=[
'📚 资料来源说明全部下移：逐页检查后，把凡属“出自网页 / 文档、逐字引自、本站学习笔记、图片致谢、地图数据来源、证道译本、威斯敏斯特英文出处”的说明，统一收进每页最底部、可折叠的「资料来源与说明」栏目（亦为该页目录最后一项）。75 个页面均已加上；共移入 271 条页内专属说明，并把原页脚长版权声明并入该栏。中途说明残留 0 处。',
'📖 全站经文出处可点：如（罗9:11）、9:11-13、多处并列、以及“诗23章”等，点击弹出毛玻璃浮层，显示「和合本修订版」（FHL version=rcuv，源站标注和合本2010）；再点同一出处、点空白、按 Esc 或点关闭即收起。桌面定位在视口内，手机为底部抽屉，键盘可操作，不撑开版面。经文按书卷懒加载。扫描到 2,285 个节次键，成功对应 2,283；未对应 2 处为版本分节差异：林后13:14（修订版并入13:13）、路23:17（修订版无此独立节）。正文里已有的和合本引文仍保持 ccifellowship / 和合本原文，不做替换。',
'✅ 校验：原文逐字 2,712 块 + 53 条金句 0 差异；和合本经文引语 138 处 0 差异；十套主题 WCAG AA（FAILS 0）。布局矩阵与流畅度见 README 发布后的补记。',
]
v11changes=[
'📑 真正的三级目录：构建期从每页 h2 / h3 / h4 生成 TOC（一级「一、二、三」，二级「1.」，三级「1.1」）。二级 / 三级可折叠，提供全部展开 / 全部折叠；滚动自动展开路径并高亮当前小节。每条条目都有独立标题与图标；长标题单行省略，悬停可见全文。',
'↔️ 展开后的目录可自由拖宽（桌面约 220px–60vw，手机抽屉上限 92vw），右侧可见 ⋮ 把手，支持指针与触屏；双击复位；宽度写入 localStorage；用 CSS 变量 --side + rAF 改宽，避免正文跟着抖。目录仍可隐藏。',
'🧱 全站标题树按 TOC 三级重排：主日页的要义 / 金句 / 易错 / 经文 / 圣约链 / 应用与记忆工具进入二级或三级；地图与历史的示意图、实时地图、站点表收在「示意图与实时地图」二级之下；信条条文、分卷范围、记忆骨架四块等补齐三级。构建期给同名小节加上父级简称，避免目录出现重复的「时间线」。',
'☁️ 背景云层漂移略加长并改用更平滑的缓动（约 60 秒 cubic-bezier），滚动时仍暂停。',
'🌐 发布到新的 v11 域名：Surge heidelberg-catechism-52-lorddays-20261114-v11-grokstudy.surge.sh；新建同名 Netlify 站点；GitHub Pages 更新为 v11。v10 / v10.1 的 Surge 与 Netlify 域名保留不动（tag v10 / v10.1 也不移动）。',
'✅ 校验：原文逐字 2,712 块 + 53 条金句 0 差异；和合本经文 138 处 0 差异；十套主题 WCAG AA（FAILS 0）；v8 / v9 Playwright 测试 0 失败。布局 QA（EXPAND + CLICK，目录全部展开）：全部 75 页 × 8 宽 × night+dawn（1,200）+ 10 个重页 × 其余 8 套主题 × 8 宽（640）+ 目录最小 220px 与最大 60vw/92vw（全部 75 页 × 8 宽 × night，各 600），合计 **3,040** 次，**0 溢出、0 非设计重叠**（导航簇、主题弹出层、底图选择器、手机目录抽屉等浮动层按设计记录，不计入失败）。对 index / memory / maps 做了与 v10.1 相同的 cpuf mobile（375×812 DPR3）三次中位数：index **59.8**（59.8 / 60.0 / 59.5），memory **59.8**（三次皆 59.8；v10.1 为 59.6），maps **58.3**（58.3 / 58.9 / 58.3；v10.1 为 57.3）。未重跑 perf6，其余页面仍以 v10.1 十二页对照表为准。',
]
v10_1changes=[
'🔧 v10.1 热修（仍发布到原 v10 三个域名，不移动 tag v10）：底图选择器弹出层改为右对齐并限制在视口宽度内，修复 360 / 375 / 414 下 maps、geo-bible、history 页面横向滚到约 416px；总览年代泳道图取消 520px 最小宽度，随栏宽缩放。v10 上线后的「选择器被地图卡片裁切」修复一并保留。',
'🏰 海德堡 1563 情景图标签拉开（短名、交错锚点、马厩区挪到河岸），避免互相重叠。',
'⚡ 速记闪卡的 3D 透视只在悬停或翻转时启用，滚动中未翻开的卡片保持平面，减轻 memory 页合成负担。',
'📖 背诵模式覆盖三项联合信条与三大信经（R 键 / 背诵按钮，点击揭示正文）；对比页「应用」增加「心（要理问答）· 骨（比利时信条）· 防（多特信经）」记忆钩。',
'🗺️ 五张新地图补充时间线故事节拍与文化说明（作者抵达、冬王流亡、海牙下午讲座、流亡即传播、圣约地标等），相关主日链接加厚。',
'📐 多设备布局：73 页 × 8 宽（360 / 375 / 414 / 768 / 1024 / 1280 / 1440 / 1920）× night+dawn，外加 10 个重页 × 其余 8 套主题 × 8 宽；展开控件并点击选择器 / 导航簇 / 主题按钮。共 1840 次。修复前 90 条真实问题全部是上述三页窄屏选择器溢出；修复后抽查 maps / geo-bible / history / memory / index 于 360–768 × night / dawn / sumi，0 溢出、0 非设计重叠。',
'⚡ 流畅度：共享机构负载较高（测量时约 13–21），未重跑易受抢占干扰的 perf6；改用 cpuf（主线程 tdur ×6 → 丢帧估算，不受其他进程抢占影响）对 12 个页面做 mobile（375×812 DPR3）三次取中位数。11 页 ≥ 58.3；memory 59.6（对照同法 v9 为 59.8；v9 的 perf6 曾为 57.5）。maps 中位数 57.3（三次 58.5 / 57.3 / 57.3；v9 同法 58.4），因新增五对示意图 + 实时地图略增负担。',
'✅ 校验：原文逐字 0 差异；和合本经文 0 差异；十套主题 WCAG AA；v8 / v9 Playwright 测试 0 失败。Lighthouse 见 README。',
]
v10changes=[
'🗺️ 底图源大幅扩充，并加上可见的「📚 底图」选择器：Esri 街道 / 地形 / 国家地理 / 自然地貌、CARTO Voyager / Positron / Dark Matter、OSM / OSM Humanitarian、OpenTopoMap、OpenFreeMap Liberty / Bright / Dark（矢量样式）、USGS 地形、GeoQ 智图、高德道路（无钥试探）。选择自动记住；「自动」按列表探测，8 秒无瓦片或连续失败即改用下一个，全部失败退回站内 Natural Earth。高德 / GeoQ 为中国可达源，采用 GCJ-02，与本站 WGS-84 地点有偏移，仅作底图；Stadia/Stamen 现需密钥，未接入。',
'🖼️ 新增五张地图，各配示意图或情景图 / 讲解图 + 实时地图：🏰 1563 海德堡城情景图（城堡、圣灵堂、大学、内卡河）；⚔️ 三十年战争与普法尔茨命运（1618–1648 四幕讲解）；🌐 要理问答译本之路；🕊️ 今日欧陆改革宗教会分布（示意）；✝️ 福音地理（伯利恒—加利利—耶路撒冷，对应主日 14–19）。',
'🖍️ 笔记标记 4.0：新增线框标记 [[…]] 与色条记忆块 ++…++；「🎯 复习」模式（Shift+M）淡化未标记文字，只留下记号。',
'✅ 校验：原文逐字 0 差异；和合本经文 0 差异；十套主题 WCAG AA；v8 / v9 Playwright 测试通过。',
]
v9changes=[
'☁️ 流畅度（重点）：逐帧剖析真实卡顿来源后对症处理——① 滚动期间放一层透明“滚动护罩”，静止的鼠标不再触发悬停样式与提示气泡的重算（替代 v8 对整个 main 切换 pointer-events 带来的整树样式重算）；② “滚动结束”改为 380 ms 真正静止后才算（scrollend 在滚轮两格之间也会触发），图表展开、路线描线等动画不会在手势中途启动；③ 滚动一开始就把正在播放的路线动画直接定格到终点；④ 空闲时按“离视口最近者优先”逐段预排版 content-visibility 区块（地图区块除外），快速滚动时不再临时排版整段；⑤ 背景云层漂移在滚动时暂停；⑥ 所有监听均为 passive，动画只用 transform / opacity。前后对比见 README 的 perf6 表。',
'🎨 新增五套主题（共十套）：🌸 樱花粉霞 · 🍋 柠檬薄荷 · 🔥 暮光琥珀（深色）· 🌠 极光青紫（深色）· 🖋️ 水墨朱砂。选择器改为色板预览（底色 / 卡片 / “Aa” 字色 / 两个强调色），一键切换并带淡入过渡（尊重“减少动态效果”），自动保存，首屏绘制前应用（无闪烁）；十套主题的正文、弱化文字、强调色与荧光底全部通过 WCAG AA（contrast.py 0 失败）；地图、图表、标记颜色随主题变化（深色主题自动换深色底图）。',
'🖍️ 笔记标记 3.0：荧光笔改为“马克笔”斜切笔触；重点粗体加柔和下辉光；定义 = 实线、难点 = 波浪线、对比 = 虚线、经文 = 双下划线，线粗与间距重新调校；新增“着重号”（字下圆点，用于要义里最该背的关键词：;;词;;）；提示框加渐变底色与图标圆章。M 键开关、三层图例照常。',
'✒️ 中文排版：标点挤压（text-spacing-trim）、中西文自动间距（text-autospace）、标题均衡换行、段落避免孤字（text-wrap: pretty）、严格断行；正文行高 1.9、问答答句行长限制约 42 字；h4 加菱形引导符，标题层级更分明。',
'📊 新图表：52 主日总览页新增“核心词分布”堆叠条形图（22 个教义词在三大部分中的出现次数，按原文统计）；每个主日新增“🔑 关键词 × 问答”矩阵（每个关键词在本主日各问答中出现几次，圆点大小 = 次数）。',
'✂️ 内容提炼：解说与要义重复的句子判定门槛从 0.62 降到 0.55，主日页更紧凑；原文一字未动。',
'🔬 v9 收尾剖析（逐帧 trace）：① 预排版改为“排版一次后交还 content-visibility:auto”——布局结果保留，离屏时仍跳过绘制与分层（此前一直保持可见，长页面的 Layerize 变为 3–4 倍，移动端地图集只有 53–54 fps）；预排版在空闲期限内成批完成。② 移动端（lite）标题下划线改为静态，不再用 transform 过渡（移动端地图集 Layerize 540 → 80 ms）。③ 修正背景云层“滚动时暂停”的选择器优先级（v8 起实际上从未暂停）。结果（6× CPU 降速，3 次测量取中位数）：24 个“页面 × 设备”组合中 23 个 ≥ 58 fps，移动端速记中心（memory）为 57.5；v8 同法测量 15 个低于 58，最低 42.9。',
 '✅ 校验：原文逐字 0 差异；和合本经文 0 差异；十套主题 × 375 / 768 / 1024 / 1440 四个宽度无横向溢出；v8 Playwright 测试与目录测试通过。']
v8changes=['🗺️ 地图重做：去掉不稳定的 Leaflet / OSM CDN，改用站内自托管 MapLibre GL 4.7.1（assets/vendor，BSD-3）＋站内 Natural Earth 底图（assets/geo/base.json，公有领域）。在线瓦片按 Esri 街道图 → CARTO Voyager → OpenStreetMap 顺序并行探测、自动择优、出错自动切换；全部不可达时用站内主题底图（离线可用）；地图引擎或 WebGL 不可用时显示同一幅静态示意图，不会出现空白框。另有卫星图（Esri）与“主题底图”按钮。',
'🎨 每个地图都是“概念示意图 + 实时交互地图”成对出现：示意图（构建时由 Natural Earth 投影生成的 SVG）带渐变陆海、河流、路线描边动画、沿路线移动的光点、编号脉冲标记、指北针、比例尺、密集地区的放大镜插图，标签自动避让；实时地图与之联动（点击地点 / 路线 / ▶ 播放 / 时期筛选两边同步）。',
'🏰 新增“历史地图集”（maps.html）：1563 年普法尔茨、宗教改革的传播、两位作者的人生路线、尼德兰难民之路、多特大会代表 5 个专题，每个都有核心一句、为什么重要、站点卡、地点表、相关主日、文化背景；另有多特代表条形图、改革路线泳道图、专题卡片。',
'📖 新增“圣经地理”（geo-bible.html）：亚伯拉罕之路、出埃及、保罗的旅程 3 张地图，各配经文（已与和合本逐字比对）与要理问答对应问答；地点为传统位置。',
'🏛️ 历史页地图换成同一套成对地图（21 个地点、4 条路线、海德堡周边放大插图），“在地图上查看”与时期筛选同时作用于两张图；13 个主日新增“历史 · 地理”卡片（缩略示意图＋一句关联＋跳到地图）。',
'🧭 右下角导航簇：后退 / 前进 / 主页 / 上一主日 / 下一主日 / 到顶 / 到底 / 快捷键；桌面端竖排展开并为正文让出右侧空间（不遮挡正文），≤1024px 收成一个 🧭 按钮，点开后执行任一操作自动收起；向下滚动时淡化。快捷键 [ ] 后退前进 · H 主页 · G / Shift+G 顶部底部 · , . 上一下一主日 · N 展开收起 · ? 快捷键说明 · Esc 关闭。',
'🖍️ 笔记标记 2.0：新增第 ④ 史地层——人物（紫色粗体）、地点（青色点线）、年代（琥珀色胶囊），历史内容中自动标记（每段最多 3 处）；新增“要点底纹”块；新增 🏛️ 历史、🗺️ 地理两种提示框。新“笔记标记系统”页（marks.html）：12 种标记 × 4 层的图例表、示范段落、8 种提示框、全站各类标记数量图、三遍阅读法；图例每一行可点击“聚焦”（只突出这一种，其余淡化，Esc 取消）；桌面端悬停任一标记显示其含义。',
'🌈 配色更活泼：五套主题都加入陆地 / 海洋 / 河流 / 标记新色变量；卡片顶部渐变色条、标题图标渐变底；地图颜色随主题切换。',
'⚡ 流畅度：实时地图只在进入视野时加载（同时最多 3 个，超出自动释放）；示意图动画只在可见时播放一次；地图引擎与底图按需加载并由 Service Worker 缓存；CLS 保持 0。v7 → v8 性能与 Lighthouse 对比见 README。',
'✅ 校验：原文逐字 0 差异；经文引语与和合本 0 处不符（新增地图集与圣经地理页的引语）；全部页面 × 375 / 768 / 1024 / 1440 × 5 套主题无溢出；Playwright 测试：在线地图、瓦片全部被屏蔽、引擎被屏蔽、无 WebGL 四种情况，以及导航簇（桌面 / 手机）全部通过。']
v7changes=['⚡ 架构级流畅度：原文阅读版拆成 5 卷（每卷约 700–1100 个元素，原单页 3,724 个），旧链接 #q60 / #ld23 自动跳到对应分卷；另保留“全一页”版供打印与 Ctrl+F。',
'⚡ 跨页 View Transitions（原生淡入淡出，顶栏与侧栏保持不动）＋ Speculation Rules 悬停 / 触摸预取与预渲染（不支持的浏览器用 fetch / link prefetch 兜底）。',
'⚡ Service Worker：核心页面预缓存，同源资源 stale-while-revalidate，CDN 缓存优先；二次访问与离线都能秒开（离线回退首页）；?nosw 可关闭。',
'⚡ 关键 CSS 内联到每页（省一次阻塞请求）；目录在构建时生成（不再在加载后插入 → 消除布局偏移）；非关键初始化放进 requestIdleCallback。',
'⚡ 滚动时主线程零工作：滚动监听只设标志；目录高亮只做差异更新并在 scrollend 后执行；数字动画等到滚动停止；整段滚动 DOM 写入 ≤ 20 次。',
'⚡ 背景“浮云”改为单一合成层（1 个元素、2 个径向渐变），滚动中与标签页隐藏时暂停。',
'⚡ 零 CLS：主日页“连续朗读 / 标记已学完”按钮改为静态占位，ld/01 的 CLS 由 0.053 → 0。',
'💎 内容深化：52 个主日都新增“❓ 本主日回答的问题”“💡 为什么重要”“🏃 本周操练”，以及三环“🧬 圣约链：旧约应许 → 在基督里成全 → 今天的教会与我”（附经文）；10 个较薄的主日（9、17、37、39、41、42、43、47、49、50）新增“🔬 深化”。',
'📖 经文核对：本站学习笔记中带出处的 119 处经文引语，逐条与和合本（信望爱 FHL 线上和合本）比对并修正措辞（如“甚么”、赛64:6、太5:22、结36:23、太26:39 的出处等）；学习笔记中引用的要理问答语句也逐字对照原文改正。',
'📊 新可视化：圣经页“圣约链统计”（52 条链引用最多的旧约 / 新约书卷条形图 + 旧约 / 新约比例条）；52 主日总览新增“52 个问题 · 圣约链一览”表；圣约链节点依次淡入（只用 opacity / transform）。',
'🎨 配色细化：五套主题各有焦点环、文字选中色与滚动条颜色；对比度检查扩展到焦点环（≥3:1）与新组件，0 项不达 WCAG AA。',
'🖍️ 标记三态：全部 / ⭐ 仅核心（只留荧光核心词与经文药丸）/ 关；M 键循环；状态在首屏绘制前应用（无闪烁）；主日页原文区新增可展开的本页标记图例，并显示每种标记在本页出现的次数（构建时统计）。',
'🐞 修复：手机上“承上启下 / 问题推进”卡片被拉高到 200px 的空白；构建脚本任何一步失败即停止。',
'✅ 校验：原文逐字 0 差异；4 个宽度无溢出；Playwright 测试；v6 → v7 性能与 Lighthouse 对比见 README。']
v6changes=['⚡ 流畅度重做（针对“页面有些卡顿”）：几乎移除全部 backdrop-filter（仅桌面低 DPR 的顶栏保留，手机 / 高 DPI / 低配设备自动关闭）；移除大阴影、filter 动画与 SVG 内部过渡；背景只剩 2 个可合成图层，滚动中与标签页隐藏时暂停；滚动时不再做淡入；content-visibility 仅用在章节级。',
'⚡ 资源与 DOM：CSS / JS 压缩；人物图改为 webp（192 / 640 两档 + width/height）；Mermaid 流程图构建时预渲染为静态 SVG（不再加载 Mermaid 库）；速记中心 129 张卡片与 52 题小测分页渲染（每页 12 张 / 8 题，可按部分筛选、洗牌、跳转），DOM 从 2566 降到约 950 个元素。',
'🎨 五套配色主题：🌌 深夜星空 · 🌅 晨曦米白 · 🌲 翡翠森林 · 🍇 葡萄紫金 · 🌊 海洋蓝。顶栏 🎨 选择器（首页图例也有色板），自动保存，首屏绘制前应用（无闪烁）；所有图表、地图标记、流程图与标记颜色随主题变化；五套主题正文对比度均达 WCAG AA（实测 13.6–15.9:1）。',
'✂️ 内容提炼：主日页去掉与其他卡片重复的“八个视角罗盘”和“五问提要”；要义清单只出现一次（移到精华区，附数据卡）；易错提示合并为一处；解说中与要义重复的句子自动剔除；重复的提示语缩短。首页 52 主日一览改为紧凑格，对比页合并重复的“文体 / 历史”两条。字数：52 个主日解说 110,782 → 74,688（−32.6%）；概览页 24,716 → 21,416（−13.4%）；原文不计入，且一字未动。',
'🖍️ 笔记标记升级：三层图例（① 核心层：荧光底 + 粗体；② 重点层：金 / 绿 / 红色粗体 = 重点 / 恩典应许 / 警示；③ 语义线：实线 = 定义、波浪线 = 难点、虚线 = 对比 / 错误立场，外加经文药丸）；新增绿色“恩典 · 应许 · 安慰”标记；提示框左侧加粗色条与色块标签；五套主题下颜色统一由变量控制；M 键开关照常。',
'📊 新可视化：52 主日 × 信条交叉引用热力图（52 主日总览）、五个时期甘特图（历史页）、主日数据卡（问答数 / 经文组 / 信条对照 / 关键词），首页主题色板。',
'✅ 校验：原文逐字 0 差异（2094 段 + 53 条金句）；4 个宽度无溢出；Playwright 测试；6× CPU 降速 + 手机仿真滚动帧率与 Lighthouse 的 v5 → v6 对比见 README。']
lnk=lambda L:''.join(f'<li>{esc(t)}：<a href="{u}" target="_blank" rel="noopener">{u}</a></li>' for t,u in L)
ch=''
V15_ITEMS=[
'📐 全站 100% 横向铺满：解除问答卡片、正文段落、简介等处的窄栏 max-width 限制，文字自然铺满整行后再换行，消除右侧留白。',
'🐛 模板代码泄漏清零与构建门禁：修复 52 主日页 w-zoom 模板表达式 与历史页 tl-gantt 模板表达式 共 53 处原始模板泄漏，并在 finalize.py 新增全站 HTML 泄漏扫描门禁。',
'▸ 折叠图标同行合并：全站所有 details/summary 折叠三角与标题合并至同一水平行。',
'📊 全部 Mermaid 流程图主题适配：彻底消除浅色/深色主题下的全黑节点框、不可见文字与实心黑箭头，全站 10 套主题清晰可读。',
'🧹 清理全站冗余大横幅：移除专题、原文中心、全文、主日、地图等页顶部重复臃肿的英雄横幅，打开即直达学习内容。',
'📚 来源说明全部沉底：移除正文中全部（ccifellowship.org 原文）等内联出处标签，统一收归页底可折叠「资料来源与说明」；信条原文仍保持 0 差异逐字校验。',
'📱 顶部导航与结构重构：手机版顶部导航完整可用；顶栏精简为 HB / 专题 / 背景 / 相信 / 记忆 / 资料，版本号移至页脚；HB 1.1（首页）为纯粹 52 主日与 129 问总览精华，1.2 为 52 主日综合分析。',
'🖍️ 标记体系全面升级：基于欧陆改革宗语义标注（核心/逻辑/结构/圣约/对照/回应），内置 10 套风格迥异的一键切换标记体系 + 纯净无标（共 11 项，M 键循环）。',
]
V16_ITEMS=[
'📖 100% 圣经经文弹出（含单章与多章引用）：全面支持单章（如创3、罗8、诗23）、多章（如创1-3、罗1–11、创15、17章）与节段引用；解决林后13:14与路23:17节号差异，全站99页经文解析率100%（0未解析）。',
'🔄 6 个可切换圣经来源 + 自动兜底：支持本地和合本修订版 2010（默认极速）、信望爱 FHL RCUV / 和合本、Bolls.life CUVS / 新译本 CNVS 及本地和合本离线备源，在线超时自动无缝回退，永不加载失败。',
'🎨 16 套精致 WCAG-AA 配色主题（默认晨曦米白浅色）：含 10 套浅色雅致（晨曦米白/羊皮纸/象牙宣纸/青岚雾白/樱雪粉雾/柑橘晨光/松烟青纸/天青瓷韵/海雾晴蓝/水墨朱砂）与 6 套深色护眼，每枚主题按钮以自身配色着色，全数通过 WCAG AA 校验（0失败）。',
'⚙️ 右上角单一设置入口：整合主题、12 套标记体系 × 12 套独立标记配色（144 种组合 + 纯净无标）、6 圣经源与 6 项阅读辅助（字号、行距、进度条、专注阅读、默认展开经文出处、一键恢复默认）。',
'🖍️ 标记与排版精进：全站标记启用 box-decoration-break:clone 消除多行折行截断；语义标注新增严格词边界守卫防止误标子串；右下角双圆点快捷导航优化为精致半透明若隐若现样式。',
]
V17_ITEMS=[
'🧹 全面清理界面冗余：移除阅读/全文页顶部的背诵/脚注/打印/朗读工具栏、全部问答与信条卡片中的朗读(🔊)与复制(📋)图标、全部 Q1–Q129 编号药丸，以及首页顶部筛选与搜索栏，打开即直达纯净正文。',
'📖 首页 129 问原地点击展开：52 主日总览中的全部 129 问改为原地可折叠展开手风琴，点击任一问题即在当前位置直接展开完整逐字答案、12×12 语义标记与可点击 RCUV 2010 经文出处，无需跳转；主日卡片右上保留「深度解析 →」入口。',
'📑 全站 99 页目录与标题序号校验：修复从亚当到基督专题页跳级序号（0.1）与首页标题 Q 编号残留，全站 99 页标题序号与左侧三级目录 100% 连续无错。',
]
V18_ITEMS = [
  '知识库 5 份思维导图原生重制：完整转化《海德堡要理问答》（52 主日 17 组 129 问）与《威斯敏斯德小要理问答》（31 组 107 问）思维导图为 16 主题自适应的原生交互动态 SVG 流程图与可展开思维导图树（零静态截图）。',
  '海德堡 52 主日动态思维导图融入「1.2 52 主日分析」（analysis.html），支持四部分筛选、SVG 节点点击联动展开、直达各主日精讲页，并在「各类图谱」与「速记中心」交叉索引。',
  '威斯敏斯德小要理问答（107 问）交互式思维导图与「海德堡（欧陆改革宗）× 威斯敏斯德（长老会改革宗）结构动态对照流程图」融入「信条对照」（compare.html），所有资料来源归位页底可折叠「资料来源与说明」。',
]
V19_ITEMS = [
  '海德堡（52 主日）与威斯敏斯德小要理问答（31 组 107 问）思维导图按原图版式深度重制：各整合为一个最终定版，忠实保留原图「主日｜主题｜要点｜概况」四栏与「彩底横幅＋问｜主题｜概况」三栏树状大括号排版、红绿主题要点配色与多色高亮荧光笔标注，适配全站 16 套明暗主题并保持手机端零页面溢出。',
  '调整「1.2 52 主日分析」（analysis.html）章节顺序：将说明性质的「学习路径与使用指南」移至倒数第二节（紧邻页底「资料来源与说明」之前），确保全部核心研习与思维导图内容优先呈现，全站 99 页目录序号零错漏。',
]
V20_ITEMS = [
  '思维导图交互控制条全面升级（海德堡 17 组 52 主日 & 威敏小问答 31 专题 107 问）：新增顶部三视图切换（📖 原版排版导图 · 🌳 横向全景导图 · 🔄 动态流程图）、单图步进器（◀ 上一图｜N/总数｜下一图 ▶）与 📌 单图聚焦模式、分部筛选与全量专题彩色快跳胶囊索引，同时完整保留全景横向思维导图与真 SVG 大括号排版。',
  '全站 99 页结构、一二三级目录与逻辑深度巡检修复：修复 marks.html 重复 ID（#lg），修正 compare.html / topic-forty.html / topic-seed.html 共 5 处错位主日锚点链接，统一优化全站锚点跳转顶栏避让（scroll-margin-top），实现 99 页 0 断链、0 重复 ID、0 目录序号错漏。',
]
V21_ITEMS = [
  '思维导图表格去冗余精修：海德堡 52 主日导图移除左侧重复「主日」列，精简为三栏（主题｜要点｜概况）并直达各主日原文；威斯敏斯德小要理问答 31 专题导图移除左侧重复「问」列，精简为两栏（主题｜概况），全部清除表头冗长括注与英文 Q/LD 缩写，释放横向空间给大括号逻辑树。',
  '全站 99 页二轮结构与标题细化巡检：精简 analysis.html 过长二级标题、统一 memory.html 中文问号表述，保持 99 页 0 重复 ID、0 断链、0 坏锚点、0 目录序号错漏与全端零横向溢出。',
]
V22_ITEMS = [
  '海德堡 52 主日及威斯敏斯德小要理问答 31 专题思维导图：删除每张卡片中重复的分部说明，每张卡片直接以与卡片圆角一致的绿色标题开始，原文或对照链接置于标题栏右侧，手机端亦可点击；保留原版排版、横向全景导图与动态流程图三种视图。',
  '全站 99 页细节与流畅度优化：统一思维导图边框与大括号线条，提高各主题笔记标记的对比度，深色主题保留不同标记配色；手机端思维导图完整显示全部内容，无需横向滑动。首页与大型导图记住已渲染尺寸，按需渲染屏幕外内容，减少模糊效果，滚动时暂停装饰动画。',
  '恢复并补全 README 中 v14–v22 的版本历史与各版本线上链接，保留所有旧版本站点与标签。',
]
ch+=sec('v22','🚀',f'v22 · {DATE}',f'<div class="card pan core reveal"><ul class="clean">{"".join(f"<li>{esc(x)}</li>" for x in V22_ITEMS)}</ul></div>')
ch+=sec('v21','📦','v21 · 2027-01-02',f'<div class="card pan core reveal"><ul class="clean">{"".join(f"<li>{esc(x)}</li>" for x in V21_ITEMS)}</ul></div>')
ch+=sec('v20','📦','v20 · 2027-01-02',f'<div class="card pan core reveal"><ul class="clean">{"".join(f"<li>{esc(x)}</li>" for x in V20_ITEMS)}</ul></div>')
ch+=sec('v19','📦','v19 · 2027-01-02',f'<div class="card pan core reveal"><ul class="clean">{"".join(f"<li>{esc(x)}</li>" for x in V19_ITEMS)}</ul></div>')
ch+=sec('v18','📦','v18 · 2027-01-02',f'<div class="card pan core reveal"><ul class="clean">{"".join(f"<li>{esc(x)}</li>" for x in V18_ITEMS)}</ul></div>')
ch+=sec('v17','📦','v17 · 2027-01-01',f'<div class="card pan core reveal"><ul class="clean">{"".join(f"<li>{esc(x)}</li>" for x in V17_ITEMS)}</ul></div>')
ch+=sec('v16','📦','v16 · 2027-01-01',f'<div class="card pan core reveal"><ul class="clean">{"".join(f"<li>{esc(x)}</li>" for x in V16_ITEMS)}</ul></div>')
ch+=sec('v15','📦','v15 · 2026-12-31',f'<div class="card pan core reveal"><ul class="clean">{"".join(f"<li>{esc(x)}</li>" for x in V15_ITEMS)}</ul></div>')
ch+=sec('v14','📦','v14 · 2026-12-26',f'<div class="card pan core reveal"><ul class="clean">{''.join(f"<li>{esc(x)}</li>" for x in v14changes)}</ul><h3>🌐 v14 部署（新域名；保留 v13 及全部旧版站点）</h3>{hh(3,"v14-go","🔗","GitHub Pages · Surge · Netlify")}<ul class="clean">{lnk(V14)}<li>Release：<a href="{REL}v14">{REL}v14</a></li></ul></div>')
ch+=sec('v13','📦','v13 · 2026-12-11',f'<div class="card pan core reveal"><ul class="clean">{''.join(f"<li>{esc(x)}</li>" for x in v13changes)}</ul><h3>🌐 v13 部署（新域名；保留 v12.3 / v12.2 / v12.1 / v12 站点）</h3>{hh(3,"v13-go","🔗","GitHub Pages · Surge · Netlify")}<ul class="clean">{lnk(V13)}<li>Release：<a href="{REL}v13">{REL}v13</a></li></ul></div>')
ch+=sec('v12.3','🚀',f'v12.3 · 2026-12-05',f'<div class="card pan core reveal"><ul class="clean">{''.join(f"<li>{esc(x)}</li>" for x in v12_3changes)}</ul><h3>🌐 v12.3 部署（新域名；保留 v12.2 / v12.1 / v12 / v11 / v10 站点）</h3>{hh(3,"v123-go","🔗","GitHub Pages · Surge · Netlify")}<ul class="clean">{lnk(V12_3)}<li>Release：<a href="{REL}v12.3">{REL}v12.3</a></li></ul></div>')
ch+=sec('v12.2','🚀',f'v12.2 · 2026-12-05',f'<div class="card pan core reveal"><ul class="clean">{''.join(f"<li>{esc(x)}</li>" for x in v12_2changes)}</ul><h3>🌐 v12.2 部署（新域名；保留 v12.1 / v12 / v11 / v10 站点）</h3>{hh(3,"v122-go","🔗","GitHub Pages · Surge · Netlify")}<ul class="clean">{lnk(V12_2)}<li>Release：<a href="{REL}v12.2">{REL}v12.2</a></li></ul></div>')
ch+=sec('v12.1','📦','v12.1 · 2026-11-29',f'<div class="card pan core reveal"><ul class="clean">{''.join(f"<li>{esc(x)}</li>" for x in v12_1changes)}</ul><h3>🌐 v12.1 部署（新域名；保留 v12 / v11 / v10 站点）</h3>{hh(3,"v121-go","🔗","GitHub Pages · Surge · Netlify")}<ul class="clean">{lnk(V12_1)}<li>Release：<a href="{REL}v12.1">{REL}v12.1</a></li></ul></div>')
ch+=sec('v12','📦','v12 · 2026-11-29',f'<div class="card pan core reveal"><ul class="clean">{''.join(f"<li>{esc(x)}</li>" for x in v12changes)}</ul><h3>🌐 v12 部署（新域名；保留 v11 / v10 站点）</h3>{hh(3,"v12-go","🔗","GitHub Pages · Surge · Netlify")}<ul class="clean">{lnk(V12)}<li>Release：<a href="{REL}v12">{REL}v12</a></li></ul></div>')
ch+=sec('v11','📦','v11 · 2026-11-14',f'<div class="card pan core reveal"><ul class="clean">{''.join(f"<li>{esc(x)}</li>" for x in v11changes)}</ul><h3>🌐 v11 部署（新域名；保留 v10 / v10.1 站点）</h3>{hh(3,"v11-go","🔗","GitHub Pages · Surge · Netlify")}<ul class="clean">{lnk(V11)}<li>Release：<a href="{REL}v11">{REL}v11</a></li></ul></div>')
ch+=sec('v10.1','📦','v10.1 · 2026-11-14',f'<div class="card pan core reveal"><ul class="clean">{''.join(f"<li>{esc(x)}</li>" for x in v10_1changes)}</ul><h3>🌐 v10.1 部署（沿用 v10 域名）</h3>{hh(3,"v101-go","🔗","GitHub Pages · Surge · Netlify")}<ul class="clean">{lnk(V10)}<li>Release：<a href="{REL}v10.1">{REL}v10.1</a></li></ul></div>')
ch+=sec('v10','📦','v10 · 2026-11-14',f'<div class="card pan why reveal"><ul class="clean">{''.join(f"<li>{esc(x)}</li>" for x in v10changes)}</ul><h3>🌐 v10 部署（保留；v10.1 覆盖同域名，tag v10 未移动）</h3><ul class="clean">{lnk(V10)}<li>Release：<a href="{REL}v10">{REL}v10</a></li></ul></div>')
ch+=sec('v9','📦','v9 · 2026-10-23',f'<div class="card pan core reveal"><ul class="clean">{"".join(f"<li>{esc(x)}</li>" for x in v9changes)}</ul><h3>🌐 v9 部署</h3><ul class="clean">{lnk(V9)}<li>Release：<a href="{REL}v9">{REL}v9</a></li></ul></div>')
ch+=sec('v8','📦','v8 · 2026-10-23',f'<div class="card pan why reveal"><ul class="clean">{"".join(f"<li>{esc(x)}</li>" for x in v8changes)}</ul><h3>🌐 v8 部署（保留）</h3><ul class="clean">{lnk(V8)}<li>Release：<a href="{REL}v8">{REL}v8</a></li></ul></div>')
ch+=sec('v7','📦','v7 · 2026-10-23',f'<div class="card pan why reveal"><ul class="clean">{"".join(f"<li>{esc(x)}</li>" for x in v7changes)}</ul><h3>🌐 v7 部署（保留）</h3><ul class="clean">{lnk(V7)}<li>Release：<a href="{REL}v7">{REL}v7</a></li></ul></div>')
ch+=sec('v6','📦','v6 · 2026-10-21',f'<div class="card pan why reveal"><ul class="clean">{"".join(f"<li>{esc(x)}</li>" for x in v6changes)}</ul><h3>🌐 v6 部署（保留）</h3><ul class="clean">{lnk(V6)}<li>Release：<a href="{REL}v6">{REL}v6</a></li></ul></div>')
ch+=sec('v5','📦','v5 · 2026-10-21',f'<div class="card pan why reveal"><ul class="clean">{"".join(f"<li>{esc(x)}</li>" for x in v5changes)}</ul><h3>🌐 v5 部署（保留）</h3><ul class="clean">{lnk(V5)}<li>Release：<a href="{REL}v5">{REL}v5</a></li></ul></div>')
ch+=sec('v4','📦','v4 · 2026-10-21',f'<div class="card pan why reveal"><ul class="clean">{"".join(f"<li>{esc(x)}</li>" for x in v4changes)}</ul><h3>🌐 v4 部署（保留）</h3><ul class="clean">{lnk(V4)}<li>Release：<a href="{REL}v4">{REL}v4</a></li></ul></div>')
ch+=sec('v3','📦','v3 · 2026-10-20',f'<div class="card pan why reveal"><ul class="clean">{"".join(f"<li>{esc(x)}</li>" for x in v3changes)}</ul><h3>🌐 v3 部署（保留）</h3><ul class="clean">{lnk(V3)}<li>Release：<a href="{REL}v3">{REL}v3</a></li></ul></div>')
ch+=sec('v2','📦','v2 · 2026-10-20',f'<div class="card pan why reveal"><ul class="clean">{"".join(f"<li>{esc(x)}</li>" for x in v2changes)}</ul><h3>🌐 v2 部署（保留）</h3><ul class="clean">{lnk(V2)}<li>Release：<a href="{REL}v2">{REL}v2</a></li></ul></div>')
ch+=sec('v1','📦','v1 · 2026-10-20',f'<div class="card pan why reveal"><ul class="clean"><li>首版：52 主日深度解析页、四部全文阅读/背诵版、圣经与圣约、历史地理（时间线、地图）、信条对比、速记中心、资料页。</li><li>全部原文由程序从 ccifellowship.org 抓取并逐字校验。</li></ul><h3>🌐 v1 部署（保留不动）</h3><ul class="clean">{lnk(V1)}<li>Release：<a href="{REL}v1">{REL}v1</a></li></ul></div>')
ch+=sec('repo','📂','源码',f'<div class="card reveal"><p><a href="https://github.com/07-Je-Grok-Love-Personal-20260928/{REPO}">github.com/07-Je-Grok-Love-Personal-20260928/{REPO}</a></p></div>')
page('changelog.html','更新记录',ch,'版本更新记录')
json.dump(dict(V14=V14,changes_v14=v14changes,V13=V13,changes_v13=v13changes,V12_3=V12_3,changes_v12_3=v12_3changes,V12_2=V12_2,changes_v12_2=v12_2changes,V12_1=V12_1,changes_v12_1=v12_1changes,V12=V12,changes_v12=v12changes,V11=V11,changes_v11=v11changes,V10=V10,changes_v10=v10changes,changes_v10_1=v10_1changes,V9=V9,changes_v9=v9changes,V8=V8,changes_v8=v8changes,V1=V1,V2=V2,V3=V3,V4=V4,V5=V5,V6=V6,V7=V7,changes_v7=v7changes,changes_v6=v6changes,changes=v2changes,changes_v3=v3changes,changes_v4=v4changes,changes_v5=v5changes),open(ROOT+'/build/versions.json','w'),ensure_ascii=False,indent=1)
print('v3 pages done', len(idx))

import json
from common import VERSION,DATE,REPO
V=json.load(open('versions.json'))
import os
J=lambda f:json.load(open(f)) if os.path.exists(f) else {}
a=J('perf6_v8_base.json');b=J('perf6_v9.json');CF=J('cpuf_v9.json');CF10=J('cpuf_v9v10.json');LH10=J('lh_v10.json');LH9=J('lh_v9.json')
PG=['index.html','ld/01.html','ld/34.html','texts/hc-2.html','history.html','memory.html','maps.html','geo-bible.html','marks.html','compare.html','bible.html','lorddays.html']
MAP=[(u,u,'') for u in PG]
rows=[]
pk=lambda r,k:round(1000*r[k]/max(r['scrolled'],1))
for prof in ['mobile','desktop2x']:
    for u6,u7,note in MAP:
        x,y=a.get(f'{prof}/{u6}'),b.get(f'{prof}/{u7}')
        if not x or not y: continue
        rows.append(f"| {prof} · {u7}{note} | {x['fps']} → **{y['fps']}**（{' / '.join(map(str,y.get('runs',[])))}） | {x['p95']} → **{y['p95']}** | {x['long50']} → {y['long50']} | {pk(x,'task_ms')} → **{pk(y,'task_ms')}** | {pk(x,'paint_ms')} → **{pk(y,'paint_ms')}** | {x['dom']} → {y['dom']} |")
crow=[]
for prof in ['mobile','desktop2x']:
    for u in PG:
        k=f'{prof}/{u}'
        if k in CF: x=CF[k]; crow.append(f"| {prof} · {u} | {x['v8']} → **{x['v9']}** | {x['v8cpu']} → **{x['v9cpu']}** | {x['v8long']} → {x['v9long']} |")
cpuft='| 设备 · 页面 | 估算 FPS（6×） | 主线程 CPU ms（×6） | 长任务 >50ms |\n|---|---|---|---|\n'+'\n'.join(crow)

crow10=[]
for prof in ['mobile','desktop2x']:
    for u in PG:
        k=f'{prof}/{u}'
        if k in CF10:
            x=CF10[k]
            r9=', '.join(map(str,x.get('v9_runs',[])))
            r10=', '.join(map(str,x.get('v10_runs',[])))
            crow10.append(f"| {prof} · {u} | {x.get('v9','—')} → **{x.get('v10','—')}**（{r10}） | {x.get('v9cpu','—')} → **{x.get('v10cpu','—')}** |")
cpuft10='| 设备 · 页面 | 估算 FPS（6×，中位数，括号内为三次） | 主线程 CPU ms（×6） |\n|---|---|---|\n'+'\n'.join(crow10)
def lh10t():
    out=[]
    pages=list(LH10.keys()) or PG
    for u in pages:
        y=LH10.get(u); x=LH9.get(u)
        if not y: continue
        if x:
            out.append(f"| {u} | {x['score']} → **{y['score']}** | {x['tbt']} → **{y['tbt']}** | {x['cls']} → **{y['cls']}** | {x['lcp']} → {y['lcp']} | {x['fcp']} → {y['fcp']} |")
        else:
            out.append(f"| {u} | **{y['score']}** | **{y['tbt']}** | **{y['cls']}** | {y['lcp']} | {y['fcp']} |")
    return '| 页面 | 分数 | TBT ms | CLS | LCP ms | FCP ms |\n|---|---|---|---|---|---|\n'+'\n'.join(out)
perf='| 设备 · 页面 | 滚动 FPS | p95 帧 ms | 长任务(>50ms) | 主线程任务 ms / 1000px | 绘制 ms / 1000px | DOM |\n|---|---|---|---|---|---|---|\n'+'\n'.join(rows)
def lht(f6,f7):
    A,B=J(f6),J(f7); out=[]
    for u6,u7,note in MAP:
        if u6 in A and u7 in B and u7!='maps.html':
            x,y=A[u6],B[u7]; out.append(f"| {u7}{note} | {x['score']} → **{y['score']}** | {x['tbt']} → **{y['tbt']}** | {x['cls']} → **{y['cls']}** | {x['lcp']} → {y['lcp']} | {x['fcp']} → {y['fcp']} |")
    return '| 页面 | 分数 | TBT ms | CLS | LCP ms | FCP ms |\n|---|---|---|---|---|---|\n'+'\n'.join(out)
def lh89():
    A,B=J('lh_v8.json'),J('lh_v9.json');out=[]
    for u in B:
        if u in A: x,y=A[u],B[u];out.append(f"| {u} | {x['score']} → **{y['score']}** | {x['tbt']} → **{y['tbt']}** | {x['cls']} → **{y['cls']}** | {x['lcp']} → {y['lcp']} | {x['fcp']} → {y['fcp']} |")
    return '| 页面 | 分数 | TBT ms | CLS | LCP ms | FCP ms |\n|---|---|---|---|---|---|\n'+'\n'.join(out)
def newp():
    B=J('lh_v8.json');return '| 页面 | 分数 | TBT ms | CLS | LCP ms | FCP ms |\n|---|---|---|---|---|---|\n'+'\n'.join(f"| {u} | {B[u]['score']} | {B[u]['tbt']} | {B[u]['cls']} | {B[u]['lcp']} | {B[u]['fcp']} |" for u in ['maps.html','geo-bible.html','marks.html'] if u in B)
W5,W6=J('wc_v6.json').get('summary',{}),J('wc_v7.json').get('summary',{})  # unchanged in v8 (word count is v6→v7)
wct='| 范围 | v6 | v7 | 变化 |\n|---|---|---|---|\n'+f"| 52 主日解说合计 | {W5['ld_total']:,} | {W6['ld_total']:,} | {100*(W6['ld_total']-W5['ld_total'])/W5['ld_total']:+.1f}% |\n| 平均每主日 | {W5['ld_avg']:,} | {W6['ld_avg']:,} | |\n"+''.join(f"| {k} | {W5['overview'][k]:,} | {W6['overview'][k]:,} | {100*(W6['overview'][k]-W5['overview'][k])/W5['overview'][k]:+.1f}% |\n" for k in W5['overview'])+f"| 概览页合计 | {W5['overview_total']:,} | {W6['overview_total']:,} | {100*(W6['overview_total']-W5['overview_total'])/W5['overview_total']:+.1f}% |"
toc=json.load(open('toc_test_result.json'))
tt='\n'.join(f"- {'✅' if r[1] else '❌'} {r[0]} {('（'+r[2]+'）') if r[2] and len(r[2])<60 else ''}" for r in toc)
V9T=open('v9_test_result.txt').read().strip() if os.path.exists('v9_test_result.txt') else ''
V8T=open('v8_test_result.txt').read().strip() if os.path.exists('v8_test_result.txt') else ''
REL='https://github.com/07-Je-Grok-Love-Personal-20260928/heidelberg-catechism-52-lorddays-GROKstudy/releases/tag/'
L=lambda key:'\n'.join(f'| {t} | {u} |' for t,u in V[key])
RECENT=[(22, '20270102', '移除思维导图卡片中重复的分部文字，统一圆角绿色标题栏并将跳转链接置于右侧；全站卡片、排版、标记与设置面板细节优化，减少滚动渲染开销。'),(21, '20270102', '海德堡导图精简为三栏（主题｜要点｜概况），威斯敏斯德小要理问答导图精简为两栏（主题｜概况）；全站标题与目录细化。'),(20, '20270102', '三视图控制条、单图聚焦、步进切换与专题快跳；修复全站重复 ID、错误链接与锚点。'),(19, '20270102', '还原原图树状表格版式与配色；「学习路径与使用指南」移至倒数第二节。'),(18, '20270102', '海德堡与威斯敏斯德小要理问答思维导图转化为原生交互动态图。'),(17, '20270102', '移除阅读工具栏与题号徽章；首页 129 问改为原地展开。'),(16, '20270101', 'RCUV 2010 经文弹窗、6 种圣经来源、16 套主题与统一设置面板。'),(15, '20261231', '全文宽排版、主题自适应图示、零模板泄露与移动端导航优化。')]
RECENT_REL=' · '.join(f'[v{i}]({REL}v{i})' for i in range(22,13,-1))
RECENT_MD="\n\n".join(
 f"<details><summary>v{i} · {d[:4]}-{d[4:6]}-{d[6:]}</summary>\n\n{t}\n\n[Release]({REL}v{i}) · [Surge](https://heidelberg-catechism-52-lorddays-{d}-v{i}-grokstudy.surge.sh/) · [Netlify](https://heidelberg-catechism-52-lorddays-{d}-v{i}-grokstudy.netlify.app/)\n\n</details>"
 for i,d,t in RECENT)
md=f'''# heidelberg-catechism-52-lorddays-20270102-v22-GROKstudy

> 《海德堡要理问答》52 主日全景深度解析：简体中文深度学习网站，共 129 问，持守欧陆改革宗立场（三项联合信条 + 三大普世信经）。

## 🌐 当前在线访问（{VERSION}）

| 平台 | 链接 |
|---|---|
| GitHub Pages | https://07-je-grok-love-personal-20260928.github.io/heidelberg-catechism-52-lorddays-GROKstudy/ |
| Surge | https://heidelberg-catechism-52-lorddays-20270102-v22-grokstudy.surge.sh |
| Netlify | https://heidelberg-catechism-52-lorddays-20270102-v22-grokstudy.netlify.app |

📦 源码仓库：https://github.com/07-Je-Grok-Love-Personal-20260928/{REPO}
🏷️ Release：{RECENT_REL} · [v13]({REL}v13) · [v12.3]({REL}v12.3) · [v12.2]({REL}v12.2) · [v12.1]({REL}v12.1) · [v12]({REL}v12) · [v11]({REL}v11) · [v10.1]({REL}v10.1) · [v10]({REL}v10) · [v9]({REL}v9) · [v8]({REL}v8) · [v7]({REL}v7) · [v6]({REL}v6) · [v5]({REL}v5) · [v4]({REL}v4) · [v3]({REL}v3) · [v2]({REL}v2) · [v1]({REL}v1)
📝 更新记录页：`changelog.html`（站内顶栏版本徽章）

## 🆕 更新说明（{VERSION} · {DATE}）

- 移除思维导图卡片中重复的分部文字，统一圆角绿色标题栏并将跳转链接置于右侧；全站卡片、排版、标记与设置面板细节优化，减少滚动渲染开销。
- 补全 README 版本历史；所有旧版本站点与标签继续保留。

## 旧版更新说明（v13）

''' + '\n'.join(f'- {x}' for x in V['changes_v13']) + f'''

## 🆕 更新说明（v12.3 · 2026-12-05）

''' + '\n'.join(f'- {x}' for x in V['changes_v12_3']) + f'''

## 🆕 更新说明（v12.2 · 2026-12-05）

''' + '\n'.join(f'- {x}' for x in V['changes_v12_2']) + f'''

## 🆕 更新说明（v12.1 · 2026-11-29）

''' + '\n'.join(f'- {x}' for x in V['changes_v12_1']) + f'''

## 🆕 更新说明（v12 · 2026-11-29）

''' + '\n'.join(f'- {x}' for x in V['changes_v12']) + f'''

## 🆕 更新说明（v11 · 2026-11-14）

''' + '\n'.join(f'- {x}' for x in V['changes_v11']) + f'''

## 🆕 更新说明（v10 · 2026-11-14）

''' + '\n'.join(f'- {x}' for x in V['changes_v10']) + f'''

## 🆕 更新说明（v10.1 · 2026-11-14）

''' + '\n'.join(f'- {x}' for x in V.get('changes_v10_1',[])) + f'''

<details><summary>v9 更新说明</summary>

''' + '\n'.join(f'- {x}' for x in V['changes_v9']) + f'''

</details>

<details><summary>v8 更新说明</summary>

''' + '\n'.join(f'- {x}' for x in V['changes_v8']) + f'''

</details>

### 🗺️ 地图来源与回退链（v8）

| 层 | 来源 | 何时使用 |
|---|---|---|
| ① 在线街道图 | Esri World_Street_Map → CARTO Voyager → OpenStreetMap | 并行探测（6 秒超时），用优先级最高的可达源；运行中 8 次瓦片错误且成功不足 2 次 → 自动换下一源；结果缓存在 sessionStorage |
| ② 站内主题底图 | `assets/geo/base.json`（Natural Earth 陆地 / 国界 / 河流 / 湖泊，约 250 KB） | 永远在最底层；所有在线源都不可达时单独使用（离线可用，颜色随主题） |
| ③ 静态示意图 | 构建时生成的 SVG（与左侧概念图同一幅） | 地图引擎加载失败或浏览器无 WebGL 时显示，并有状态提示 |
| 卫星图 | Esri World_Imagery | 点“🛰️ 卫星”按钮 |

地图引擎：MapLibre GL JS 4.7.1，自托管于 `site/assets/vendor/`（不依赖任何 CDN）。测试开关：`?maptest=nolib`（模拟引擎失败）、`?maptest=nogl`（模拟无 WebGL）、`?maptest=local`（只用站内底图）；控制台 `hcMaps.status()` 查看每张地图的状态。
注意：Esri / CARTO / OSM 在中国大陆的可达性无法保证；不可达时会自动显示站内底图，地图仍可拖动缩放，只是没有街道细节。区域范围为示意；圣经地点为传统位置。

<details><summary>v7 更新说明</summary>

''' + '\n'.join(f'- {x}' for x in V['changes_v7']) + f'''

</details>

### ⚡ 流畅度对比（v9 → v10.1，`cpuf` mobile 三次中位数）

测量方法：`build/cpuf.py` + `build/run_cpuf_pair.py`。Playwright 无头 Chromium，用主线程任务的 `tdur`（不含被其他进程抢走的时间）× 6 估算丢帧，因此在共享构建机高负载下仍可与 v9 对照。`mobile` = 375×812、DPR 3、触屏；加载 2.5 秒后，90 次滚轮（每次 160px，间隔 33ms）。v9 来自本机保留的 v9 快照（端口 8819），v10.1 来自当前 `site/`（端口 8780）。同一页面三次中位数；括号内为三次结果。

{cpuft10}

说明：测量时机器 load average 约 13–21，因此**未重跑易受 CPU 抢占干扰的 `perf6.py`**（v9 官方 perf6 表仍见下方）。12 个页面中 11 个中位数 ≥ 58.3 fps；**mobile · maps.html 中位数 57.3**（三次 58.5 / 57.3 / 57.3；同法 v9 为 58.4），因 v10 新增五对示意图 + 实时地图略增负担。mobile · memory.html 中位数 **59.6**（同法 v9 59.8；v9 的 perf6 曾为 57.5，闪卡改为仅在翻转 / 悬停时启用 3D 透视）。desktop2x 的 cpuf 与 perf6 中位数因负载未在本轮重测。

### ⚡ 流畅度对比（v8 → v9，历史）


测量方法：`build/perf6.py`，Playwright 无头 Chromium，CDP **6 倍 CPU 降速**；`mobile` = 375×812、DPR 3、触屏，`desktop2x` = 1440×900、DPR 2；加载 2.5 秒后，用 90 次滚轮（每次 160px，间隔 33ms）连续滚动，rAF 记录帧间隔。v8（`v8` 标签的 `site/`）与 v9 在同一台机器上测量（`perf6_v8_base.json` 单次；`perf6_v9.json` 为 3 次完整测量的中位数，括号内为三次结果）。“每 1000px”按滚动距离归一化。

{perf}

说明：两组数据都在机器较空闲时（load average 约 1.5–3.5，构建机与其他任务共享）依次测量，同一页面重复测量相差可达 ±2–3 fps。v9 的 24 个“页面 × 设备”组合中，23 个中位数 ≥ 58 fps；**mobile · memory.html 中位数 57.5（三次 59.4 / 57.5 / 56.6），未稳定达到 58 的目标**。v8 同法测量有 15 个低于 58，最低 42.9（desktop lorddays）。`build/cpuf.py` 另提供一个不受 CPU 抢占影响的估算，可在共享机器上复核。

### 🔦 Lighthouse（移动端预设，performance；v9 → v10.1）

本地（`build/lh.py`，默认 Lighthouse 移动端预设，当前 `site/` 于 http://127.0.0.1:8780/ ，每页 3 次取中位数；`lh_v10.json`，对照 `lh_v9.json`）。目标保持 CLS 0。

{lh10t()}

说明：8 个页面 **CLS 全部为 0**。ld/01、history、memory 分数与 v9 接近；index 分数 91（v9 为 99）主要因本轮 TBT 较高（328ms，共享机负载下波动）；maps 86（v9 为 92）与新增五对地图、LCP 变长相符。compare / bible / lorddays 为 v10 起补测，无 v9 对照。

### 🔦 Lighthouse（移动端预设，performance；v8 → v9，历史）


本地（`build/lh.py`，模拟 4× CPU + 慢速 4G，同一本地服务器，每页 3 次取中位数；`lh_v8.json` / `lh_v9.json`）。v9 修正了一处 CLS 回归（空闲预排版只处理视口以下的区块），8 个页面 CLS 全部为 0：

{lh89()}

### 📝 字数（v6 → v7，`build/wordcount.py`，只计解说文字：汉字 + 英文词；原文问答 / 信条 / 金句不计）

{wct}

### 🧪 v9 主题 / 标记 / 滚动测试（`build/v9_test.py`，Playwright）

{V9T}

### 🧪 v8 地图与导航测试（`build/v8_test.py`，Playwright）

{V8T}

### 🧪 互动与架构测试（`build/toc_test.py`，Playwright）

{tt}

## 🏗️ 架构（v7 起）

| 机制 | 实现 |
|---|---|
| 长页拆分 | `texts/hc-1…5.html`（主日 1–10 / 11–22 / 23–31 / 32–44 / 45–52），`texts/hc.html` 为目录页并把旧锚点 `#q60` `#ld23` 重定向到分卷；`texts/hc-all.html` 全一页 |
| 跨页过渡 | CSS `@view-transition{{navigation:auto}}`；顶栏 / 侧栏使用 `view-transition-name` 不参与淡入 |
| 预取 | `<script type="speculationrules">`：悬停 moderate 预取 + 按下 conservative 预渲染；不支持时 pointerover / touchstart 兜底 |
| 离线与秒开 | `site/sw.js`（构建哈希作为缓存名）：核心页预缓存 · 同源 stale-while-revalidate · CDN cache-first · 离线回退首页 · `?nosw` 关闭 |
| 首屏 | 每页内联压缩 CSS（约 44 KB）；目录构建时生成；主题 / 标记状态在首屏绘制前由 head 脚本应用 |
| 滚动（v9） | 滚轮 / 触摸 / scroll 被动监听只记时间；380 ms 真正静止才算“滚动结束”；滚动中透明护罩挡住悬停重算、暂停 SMIL 与背景漂移、路线动画直接定格；图表展开与描线一律等到静止后；空闲时逐段预排版 content-visibility 区块 |
| 初始化 | 标签、测验、卡片、播放器、键盘、SW 注册等放进 `requestIdleCallback` |

## 🖍️ 标记图例（v9：标记 3.0）

| 层级 | 样式 | 含义 | “仅核心”模式 |
|---|---|---|---|
| ① 核心层 | 荧光底 + 粗体 | 核心词句（答案主干，背诵首选） | 保留 |
| ② 重点层 | 金色粗体 | 重点概念 / 论题关键词 | 隐藏 |
| ② 重点层 | 绿色粗体 | 恩典 · 应许 · 安慰 | 隐藏 |
| ② 重点层 | 红色粗体 | 警示 · 审判 · 严重后果 | 隐藏 |
| ③ 语义线 | 蓝色实线 | 定义 / 术语 | 隐藏 |
| ③ 语义线 | 橙色波浪线 | 难点 | 隐藏 |
| ③ 语义线 | 红色虚线 | 对比 / 错误立场 | 隐藏 |
| ③ 块 | 要点底纹 | 一句话要点 | 隐藏 |
| ④ 史地层（v8） | 紫色粗体 | 人物 | 隐藏 |
| ④ 史地层（v8） | 青色点线 | 地点 | 隐藏 |
| ④ 史地层（v8） | 琥珀色胶囊 | 年代 | 隐藏 |
| ① 核心层（v9） | 着重号（字下圆点） | 要义里最该背的关键词 | 保留 |
| 附 | 经文药丸 | 圣经出处 | 保留 |
| 提示框 | 💎核心 · ⚠️难点 · 🚫易错 · ✨金句（逐字原文） · 🪝记忆钩 · 📖核心经文 · 🏛️历史 · 🗺️地理（v8） | 每个主日与总览页 | 保留 |

三态：🖍️ 全部 → ⭐ 仅核心 → 🧽 关（顶栏 🖍️ 或 M 键循环；图例中的分段按钮可直接选择；保存在 localStorage `hc-marks`）。v8：`marks.html` 是完整说明页；图例每一行可点击“聚焦”只突出这一种标记（Esc 取消）；桌面端悬停标记显示含义。主日页原文区的“本主日笔记标记”图例显示每种标记在本页出现的次数（构建时统计）。标记只包在样式层的 `<span>` 中，原文文字不改。

## 🎨 配色主题（v9：十套）

🌌 深夜星空 · 🌅 晨曦米白 · 🌲 翡翠森林 · 🍇 葡萄紫金 · 🌊 海洋蓝 · 🌸 樱花粉霞（v9）· 🍋 柠檬薄荷（v9）· 🔥 暮光琥珀（v9，深色）· 🌠 极光青紫（v9，深色）· 🖋️ 水墨朱砂（v9）—— 顶栏 🎨 打开色板预览，一键切换，自动保存（`hc-theme`），首屏绘制前应用（无闪烁）。`build/contrast.py` → `build/contrast_v9.json`（十套主题）：正文、弱化文字、强调色、标记色、色块标签全部 ≥ 4.5:1，焦点环 ≥ 3:1，**0 项不达 WCAG AA**。

## 📚 网站结构

| 页面 | 内容 |
|---|---|
| `index.html` | 首页：图例（三态标记）、全书精华、三部分比例图、52 主日问答数柱状图、圣经四幕剧、罪-恩-谢、思维导图、三大支柱、52 主日网格、学习路径 |
| `bible.html` | 圣经神学、52 主日 × 圣经大戏矩阵、圣约神学、八个视角、本质核心、🧬 圣约链统计（v7） |
| `history.html` | 三线故事线、五时期甘特图、36 事件时间线、概念示意图 + 实时地图（21 地点、4 条路线、放大插图）、人物、区域文化 |
| `maps.html`（v8） | 历史地图集：1563 普法尔茨 · 宗教改革的传播 · 两位作者 · 难民之路 · 多特代表，每个专题成对地图 + 站点 + 地点表 + 文化 + 相关主日 |
| `geo-bible.html`（v8） | 圣经地理：亚伯拉罕之路 · 出埃及 · 保罗的旅程 |
| `marks.html`（v8） | 笔记标记系统：图例与聚焦、示范、提示框、全站标记统计、三遍阅读法 |
| `lorddays.html` | 52 主日按 17 个主题分组、筛选、进度、交叉引用热力图、❓ 52 个问题 · 圣约链一览（v7）、结构与信条对照总表 |
| `ld/01.html … ld/52.html` | ❓ 本主日回答的问题 + 💎 核心 → 精华（💡 为什么重要 · 🏃 本周操练 · 要义 · 数据卡 · 金句 · 易错 · 星图 · 承上启下）→ 原文（🎧 连续朗读 · 标记图例）→ 整体（🧬 圣约链 · 🔭 六级缩放 · 四视角卡）→ 局部（背景 · 难点 · 🔬 深化）→ 交叉对照 → 应用 → 记忆 → 延伸 |
| `texts/index.html` | 原文中心 |
| `texts/hc.html` | 要理问答目录页（5 卷卡片 + 52 主日跳转格；旧锚点自动跳转） |
| `texts/hc-1.html … hc-5.html` · `texts/hc-all.html` | 要理问答分卷阅读 / 背诵版 · 全一页版（打印、Ctrl+F） |
| `texts/bc.html` `cd.html` `creeds.html` | 比利时信条 · 多特信经 · 三大信经 |
| `compare.html` | 三项联合信条对比、覆盖度、维恩图、抗辩派对照、教义矩阵、三大信经对比 |
| `memory.html` | 三层标记图例、数字骨架、52 口诀、129 卡片、52 测验、进度 |
| `search.html` · `sources.html` · `changelog.html` | 搜索 · 资料与校验方法 · 版本记录 |

快捷键：T 目录 · R 背诵模式 · M 标记三态 · ←/→ 或 , . 切换主日 · [ ] 后退前进 · H 主页 · G / Shift+G 顶部底部 · N 导航簇 · ? 快捷键说明。

## ✅ 原文来源与校验

- 全部信条与信经中文原文由程序抓取自 https://ccifellowship.org/books/book-of-praise （《中国改革宗敬拜手册》2015），未做任何文字改动。
- `build/verify_verbatim.py`：站内 2,712 个原文块逐字比对 **0 处差异**；53 条“金句”均为原文的逐字子串（0 处差异）。
- `build/check_cuv.py`（v7，v8 扩展到地图集与圣经地理）：学习笔记中带出处的经文引语 138 处，与信望爱 FHL 线上和合本（https://bible.fhl.net/ ，version=unv）逐条比对，**0 处不符**（修正 30 余处措辞 / 出处）。学习笔记中加引号的要理问答语句已与原文逐字对照。
- `build/layout_check.py`（v8）：全部 73 个页面（含 52 主日、5 个分卷与 v8 新增的 maps / geo-bible / marks）× 375 / 768 / 1024 / 1440 四种宽度 × 十套主题（v9），横向溢出与顶栏截断 **0 个问题**。
- `build/layout_v11.py`（v11）：在 v10.1 缩小矩阵之上加目录最小（220px）与最大（60vw / 手机 92vw）宽度，且每次先「全部展开」目录并 EXPAND + CLICK。75 页 × 8 宽 × night+dawn（1,200）+ 10 个重页 × 其余 8 套主题 × 8 宽（640）+ 75 页 × 8 宽 × night × {{min,max}}（1,200），合计 **3,040** 次，**0 溢出、0 非设计重叠**。截图：`shots/v11-toc-narrow.png`、`shots/v11-toc-wide.png`（maps.html，夜色主题，1440×900，三级全部展开）。
- `build/layout_v10.py`（v10.1）：允许的缩小矩阵——全部 73 页 × 8 宽（360 / 375 / 414 / 768 / 1024 / 1280 / 1440 / 1920）× night + dawn（1200 次），外加 10 个重页（maps、geo-bible、history、lorddays、memory、texts/hc-all、compare、texts/bc、texts/cd、index）× 其余 8 套主题 × 8 宽（640 次），合计 **1840** 次；每次展开控件并点击选择器 / 导航簇 / 主题按钮。修复前 90 条真实问题全部是 maps / geo-bible / history 在 360–414 下底图选择器把 `scrollWidth` 撑到 416–417px；右对齐并限制视口宽度后，抽查这三页 + memory + index 于 360 / 375 / 414 / 768 × night / dawn / sumi（EXPAND + CLICK）**0 溢出、0 非设计重叠**（`#navc`、`.lmspop` 等浮动层按设计单独记录，不计入失败）。
- ccifellowship.org 未收录多特信经的“结论”部分，本站也未收录。威斯敏斯特小要理问答英文引文取自 opc.org。原文版权归原出版委员会，本站仅作学习引用。解读为学习笔记，未经神学家审阅；图标、分组与“圣约链”均为学习标签。

## 🛠️ 构建与部署

```bash
bash build/build_all.sh                 # 生成 site/（最后一步 finalize.py：内联 CSS、生成 sw.js、标记计数）
python3 build/verify_verbatim.py        # 原文逐字校验
python3 build/check_cuv.py              # 经文引语 × 和合本
python3 build/contrast.py               # WCAG 对比度
python3 build/layout_check.py URL 375   # 布局检测（需本地服务器）
python3 build/toc_test.py               # Playwright 互动 / 架构测试
python3 build/perf6.py URL out.json     # 流畅度测量（6× CPU）
python3 build/lh.py URL out.json 3      # Lighthouse
git subtree push --prefix site origin gh-pages
python3 build/v8_test.py URL OUTDIR     # v8 地图回退 + 导航簇测试
python3 build/v9_test.py URL OUTDIR     # v9 主题 / 标记 / 滚动测试
python3 build/v10_test.py URL OUTDIR    # v10 底图选择器 / 新地图（若有）
python3 build/cpuf.py "URL_A|URL_B" desktop2x pages 1   # 不受抢占影响的帧率估算
surge site heidelberg-catechism-52-lorddays-20261211-v13-grokstudy.surge.sh
netlify deploy --prod --dir site --site {open('netlify_v13_id.txt').read().strip() if __import__('os').path.exists('netlify_v13_id.txt') else '<v13-site-id>'}
```

## 🗂️ 版本历史

{RECENT_MD}

### v14 · 2026-12-26 · [Release]({REL}v14)
导航与分组目录重构；首页内容优先；新增三个欧陆改革宗专题。

[Surge](https://heidelberg-catechism-52-lorddays-20261226-v14-grokstudy.surge.sh/) · [Netlify](https://heidelberg-catechism-52-lorddays-20261226-v14-grokstudy.netlify.app/)

### v13 · {DATE} · [Release]({REL}v13)
新增「专题」总览与 11 个专题页；新的 Surge / Netlify 域名；GitHub Pages 更新为 v13。v12.3 / v12.2 / v12.1 / v12 的 Surge 与 Netlify 保留；既有 tag 不移动。
| 平台 | 链接 |
|---|---|
{L('V14')}

### v12.3 · 2026-12-05 · [Release]({REL}v12.3)
新的 Surge / Netlify 域名；GitHub Pages 更新为 v12.3。v12.2 / v12.1 / v12 / v11 / v10 的 Surge 与 Netlify 保留；既有 tag 不移动。
| 平台 | 链接 |
|---|---|
{L('V12_3')}

### v12.2 · 2026-12-05 · [Release]({REL}v12.2)
新的 Surge / Netlify 域名；GitHub Pages 当时更新为 v12.2。v12.1 / v12 / v11 / v10 的 Surge 与 Netlify 保留；既有 tag 不移动。
| 平台 | 链接 |
|---|---|
{L('V12_2')}

### v12.1 · 2026-11-29 · [Release]({REL}v12.1)
新的 Surge / Netlify 域名；GitHub Pages 当时更新为 v12.1。v12 / v11 / v10 的 Surge 与 Netlify 保留；既有 tag 不移动。
| 平台 | 链接 |
|---|---|
{L('V12_1')}

### v12 · 2026-11-29 · [Release]({REL}v12)
新的 Surge / Netlify 域名；GitHub Pages 当时更新为 v12。v11 / v10 的 Surge 与 Netlify 保留；既有 tag 不移动。
| 平台 | 链接 |
|---|---|
{L('V12')}

### v11 · 2026-11-14 · [Release]({REL}v11)
新的 Surge / Netlify 域名；GitHub Pages 当时更新为 v11。v10 / v10.1 的 Surge 与 Netlify 保留；tag v10 / v10.1 未移动。
| 平台 | 链接 |
|---|---|
{L('V11')}

### v10.1 · 2026-11-14 · [Release]({REL}v10.1)
沿用 v10 三个域名（Surge / Netlify / GitHub Pages）；tag v10 未移动。
| 平台 | 链接 |
|---|---|
{L('V10')}

### v10 · 2026-11-14 · [Release]({REL}v10)
| 平台 | 链接 |
|---|---|
{L('V10')}

### v9 · 2026-10-24 · [Release]({REL}v9)
| 平台 | 链接 |
|---|---|
{L('V9')}

### v8 · 2026-10-23 · [Release]({REL}v8)
| 平台 | 链接 |
|---|---|
{L('V8')}

### v7 · 2026-10-23 · [Release]({REL}v7)
| 平台 | 链接 |
|---|---|
{L('V7')}

### v6 · 2026-10-21 · [Release]({REL}v6)
| 平台 | 链接 |
|---|---|
{L('V6')}

### v5 · 2026-10-21 · [Release]({REL}v5)
| 平台 | 链接 |
|---|---|
{L('V5')}

### v4 · 2026-10-21 · [Release]({REL}v4)
| 平台 | 链接 |
|---|---|
{L('V4')}

### v3 · 2026-10-20 · [Release]({REL}v3)
| 平台 | 链接 |
|---|---|
{L('V3')}

### v2 · 2026-10-20 · [Release]({REL}v2)
| 平台 | 链接 |
|---|---|
{L('V2')}

### v1 · 2026-10-20 · [Release]({REL}v1)
| 平台 | 链接 |
|---|---|
{L('V1')}
'''
open('../README.md','w').write(md); print('README ok')

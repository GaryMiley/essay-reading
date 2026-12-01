from pathlib import Path
import json,re,html,base64,hashlib,zipfile
import pypdfium2 as pdfium
from PIL import Image
from translations import T
ROOT=Path(__file__).parent
d=json.loads((ROOT/'source_map.json').read_text(encoding='utf-8'))
blocks=d['blocks']
assert set(T)=={b['id'] for b in blocks}, (set(T)-{b['id'] for b in blocks},{b['id'] for b in blocks}-set(T))
sections={
'meta':'论文信息','abstract':'摘要','intro':'I 引言','architecture':'II 架构','code':'III 具有损失容忍性的扭曲环面码存储','continuous':'IV 可反复执行的综合征提取','logical':'V 随码距增大的逻辑抑错','repetition':'VI 超过物理原子寿命的重复码存储','outlook':'VII 展望','authors':'作者与机构','suppmeta':'补充材料','reload':'SI 存储区再装载时序','gates':'SII 单量子比特门','geometry':'SIII 扭曲环面码','schedule':'SIII.A 交换式综合征提取时序','decoding':'SIV 损失感知解码','parameters':'SV 错误参数','simulation':'SVI 模拟','suppdata':'SVII 补充数据','references':'参考文献（原 PDF p.9–10）'}
placement={'F001':'S004','F002':'S017','F003':'S025','F004':'S031','F005':'S036','F006':'S045','F007':'S048','T001':'S061','F008':'S062','F009':'S065','F010':'S068','F011':'S069'}
original_fixes={
 'S058': [('2ttotal 3τ 2 decay','2t_total/(3τ_decay²)')],
 'F003': [('LER(c) = 1 2(1−(1−2ϵ cycle)c)','LER(c) = (1/2)[1−(1−2ε_cycle)^c]')],
}
for b in blocks:
 b['translation'],b['explanation']=T[b['id']]
 for a,z in original_fixes.get(b['id'],[]):
  assert a in b['original'],(b['id'],a)
  b['original']=b['original'].replace(a,z)
 # Restore spaces around math tokens that the PDF text layer omitted.
 for a,z in [('theX','the X'),('theZ','the Z'),('anX','an X'),('andX','and X'),('andZ','and Z'),('interleavesX','interleaves X'),('correctX','correct X'),('CZgates','CZ gates'),('CZgate','CZ gate'),('perCZ','per CZ'),('ourCZ','our CZ'),('aCZ','a CZ'),('distanced X/Z','distance d_X/Z'),('weightt X/Z','weight t_X/Z'),('weightd−1','weight d−1'),('havet X','have t_X'),('havet Z','have t_Z'),('Both codes havet Z','Both codes have t_Z')]:
  b['original']=b['original'].replace(a,z)
 b['source_anchor']=f"p.{','.join(map(str,b['pages']))} {b['id']}"
 if b['id'] in placement:
  b['placed_near']=placement[b['id']]
  b['caption_id']=f'C{len([x for x in blocks[:blocks.index(b)] if x.get("caption_id")])+1:03}'
  b['crop_confidence']='high; manually inspected full-page render; caption excluded'
d['captions']=[dict(id=b['caption_id'],object_id=b['id'],pages=b['pages'],original=b['original'],translation=b['translation']) for b in blocks if b.get('caption_id')]
d['metadata']['status']='complete; see translation_notes.md for source inconsistencies'
d['metadata']['coverage']=dict(body_blocks=69,figures=11,tables=1,references=62,metadata_blocks=3)
# High-resolution, tightly bounded crops, measured on the 827×1070 page render.
crops={'fig1':(2,(83,68,752,302)),'fig2':(4,(82,64,738,385)),'fig3':(6,(85,68,751,290)),'fig4':(7,(245,71,589,380)),'figS1':(12,(112,90,704,380)),'figS2':(13,(86,70,750,895)),'figS3':(14,(79,105,753,863)),'tableS1':(17,(69,110,796,386)),'figS4':(17,(80,396,751,580)),'figS5':(18,(85,70,751,730)),'figS6':(19,(84,70,750,231)),'figS7':(19,(201,481,633,805))}
pdf=pdfium.PdfDocument(ROOT/'original.pdf')
for name,(p,box) in crops.items():
 im=pdf[p-1].render(scale=2.7).to_pil()
 w,h=im.size
 im.crop(tuple(round(v*(w/827 if j%2==0 else h/1070)) for j,v in enumerate(box))).save(ROOT/f'assets/{name}.png')
 for b in blocks:
  if b.get('asset')==f'assets/{name}.png': b['crop_box_reference_pixels']=box; b['crop_reference_size']=[827,1070]
(ROOT/'source_map.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')

terms='''| English | 中文 | 注释 |
|---|---|---|
| syndrome extraction | 综合征提取 | 稳定子错误信息 |
| detector | 探测器 | 通常为跨轮综合征差分 |
| toric / twisted toric code | 环面码 / 扭曲环面码 | 周期几何与剪切边界 |
| erasure / leakage / loss | 擦除 / 泄漏 / 丢失 | 已知错误位置、离开计算子空间、原子缺失 |
| gauge qubit | 规范量子比特 | 子系统编码自由度 |
| mid-circuit measurement | 电路中途测量 | MCM |
| reload / replace | 再装载 / 替换补位 | 更新 SZ 库存 / 用库存补 MZ |
| MOT / LZ / SZ / MZ / RZ / IZ | 磁光阱 / 装载区 / 存储区 / 测量区 / 寄存区 / 相互作用区 | 物理功能分区 |
| detector error model | 探测器错误模型 | DEM |
| minimum-weight perfect matching | 最小权完美匹配 | MWPM |
| LER / error per cycle | 逻辑错误率 / 每轮错误率 | 累计指标 / 模型参数 |
| transversal gate | 横向门 | 各物理比特对应执行 |'''
intro='''# 基于环面码的量子纠错：全文中英对照与逐段解读

**Quantum error correction with the toric code** · Atom Computing and Collaborators · arXiv:2606.04079v1 · 2026 年 6 月

本版依据用户提供的 19 页 PDF，包含完整正文、作者机构、62 条参考文献及补充材料。英文和中文逐块对应；“解读”是独立注释，不属于作者原文。公式采用便于离线阅读的线性数学记法，精确排版可核对 [源 PDF](original.pdf)。

建议使用 [三栏阅读版](reader.html)，或另读 [深度解读与相关工作](analysis.md)。原文不一致之处和翻译范围见 [翻译说明](translation_notes.md)。

## 目录
'''
md=[intro]
for sec,label in sections.items(): md.append(f'- [{label}](#sec-{sec})')
md.append('- [深度解读与相关工作](#critical-notes)\n')
last=None
for b in blocks:
 if b['section']!=last:
  last=b['section'];md.append(f'\n<a id="sec-{last}"></a>\n\n## {sections[last]}\n')
 md.append(f'\n<a id="{b["id"]}"></a>\n')
 if b.get('caption_id'):md.append(f'<a id="{b["caption_id"]}"></a>\n')
 if b.get('title'):md.append(f'### {b["title"]}\n')
 md.append(f'**Source:** {b["source_anchor"]} · [PDF 第 {b["pages"][0]} 页](original.pdf#page={b["pages"][0]})\n')
 if b.get('asset'):
  near=next(x for x in blocks if x['id']==b['placed_near'])
  md.append(f'**Placed near:** p.{near["pages"][0]} [{near["id"]}](#{near["id"]})\n')
  md.append(f'![{b["title"]}]({b["asset"]})\n')
 md.append(f'**Original:** {b["original"]}\n')
 md.append(f'**中文:** {b["translation"]}\n')
 if b['type']!='reference':md.append(f'**解读（非原文）:** {b["explanation"]}\n')
 md.append('\n---\n')
md.append('\n## 术语表\n\n'+terms)
md.append('\n<a id="critical-notes"></a>\n\n## 阅读提示与相关工作\n\n下文是独立解读；所有观点与推论均不属于论文原文。\n\n')
analysis=(ROOT/'analysis.md').read_text(encoding='utf-8')
md.append(analysis)
(ROOT/'paper.md').write_text('\n'.join(md),encoding='utf-8')

def esc(s):return html.escape(s,quote=True)
def inline(s):
 s=esc(s)
 s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',lambda m:f'<a href="{m[2]}">{m[1]}</a>',s)
 s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
 s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s)
 return s
def simple_md(s):
 out=[];para=[];table=[]
 def flush():
  if para:out.append('<p>'+inline(' '.join(para))+'</p>');para.clear()
 def flush_table():
  if not table:return
  head=[x.strip() for x in table[0].strip('|').split('|')]
  rows=[x for x in table[1:] if not re.match(r'^\|[\s:|\-]+\|$',x)]
  out.append('<div class="table-scroll"><table><thead><tr>'+''.join('<th>'+inline(v)+'</th>' for v in head)+'</tr></thead><tbody>')
  for row in rows:out.append('<tr>'+''.join('<td>'+inline(v.strip())+'</td>' for v in row.strip('|').split('|'))+'</tr>')
  out.append('</tbody></table></div>');table.clear()
 for line in s.splitlines():
  if line.startswith('|'):flush();table.append(line);continue
  flush_table()
  if not line.strip():flush();continue
  m=re.match(r'^(#{1,6})\s+(.+)',line)
  if m:flush();n=min(len(m[1])+1,5);out.append(f'<h{n}>'+inline(m[2])+f'</h{n}>');continue
  if re.match(r'^\d+\. ',line):flush();out.append('<p class="numbered">'+inline(line)+'</p>');continue
  para.append(line)
 flush();flush_table();return '\n'.join(out)

css='''
:root{--ink:#193445;--muted:#60717b;--accent:#126d69;--line:#d5dedc;--paper:#fbfaf6;--note:#edf5ef}*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:75px}body{margin:0;background:var(--paper);color:var(--ink);font-family:"Microsoft YaHei","PingFang SC",system-ui,sans-serif;line-height:1.8}a{color:var(--accent);text-underline-offset:3px}header{padding:44px 5vw 30px;border-bottom:1px solid var(--line);background:#e9efe9}header .eyebrow{font:12px system-ui;letter-spacing:.18em;text-transform:uppercase;color:var(--accent)}h1{font-size:clamp(28px,3vw,46px);line-height:1.25;max-width:1000px;letter-spacing:-.025em;margin:14px 0}header p{max-width:1000px;margin:12px 0}.sub{font-size:17px;font-family:Georgia,serif;color:#48606b}.meta{font-size:13px;color:var(--muted)}.buttons{display:flex;gap:10px;flex-wrap:wrap;margin-top:24px}.buttons a{padding:7px 15px;border:1px solid #7c9991;border-radius:5px;text-decoration:none;font-size:14px;background:#f8faf5}.layout{display:grid;grid-template-columns:210px minmax(0,1fr);max-width:1900px;margin:auto}nav{position:sticky;top:0;height:100vh;overflow:auto;padding:25px 16px 30px 25px;border-right:1px solid var(--line);font-size:12px}nav strong{display:block;font-size:14px;margin-bottom:12px}nav a{display:block;text-decoration:none;line-height:1.5;padding:6px 0;color:#4b626a}nav a:hover{color:var(--accent);text-decoration:underline}main{min-width:0;padding:0 3vw 70px}.col-head{position:sticky;top:0;z-index:3;display:grid;grid-template-columns:1fr 1fr .8fr;background:#f0f2ec;border-bottom:2px solid #a5bbb2;padding:13px 0;font-size:12px;letter-spacing:.05em}.col-head span{padding:0 18px}.section-title{font-size:23px;border-bottom:1px solid var(--line);padding:25px 0 14px;margin:20px 0 0;scroll-margin-top:65px}.block{border-bottom:1px solid var(--line);padding:22px 0;scroll-margin-top:65px}.source{font-size:11px;color:var(--muted);margin-bottom:10px;display:flex;gap:14px;flex-wrap:wrap}.source a{text-decoration:none}.columns{display:grid;grid-template-columns:1fr 1fr .8fr;gap:0}.cell{padding:0 18px;min-width:0;overflow-wrap:anywhere;white-space:pre-line}.en{font-family:Georgia,"Times New Roman",serif;font-size:16px;line-height:1.85}.zh{font-size:15px;border-left:1px solid var(--line)}.note{background:var(--note);font-size:13px;padding:14px 18px;align-self:start;border-left:3px solid #8caf9a;border-radius:0 5px 5px 0}.note small{display:block;font-size:10px;color:#3d6b54;letter-spacing:.1em;margin-bottom:7px}.figure{padding:18px;background:white;border:1px solid var(--line);margin:8px 0 22px;text-align:center;border-radius:5px}.figure img{max-width:100%;height:auto;max-height:900px;object-fit:contain}.figure a{display:block}.figure .fig-label{text-align:left;font-size:12px;color:var(--muted);margin-top:8px}.block h3{font-size:18px;margin:8px 0 14px}.analysis{max-width:1200px;margin:30px auto 0;font-size:16px}.analysis h2{font-size:30px;line-height:1.4}.analysis h3{font-size:23px;margin-top:38px}.analysis h4{font-size:18px;margin-top:30px}.analysis p{max-width:1050px}.table-scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:13px;line-height:1.65;margin:16px 0 25px}th,td{padding:12px;border:1px solid var(--line);text-align:left;vertical-align:top}th{background:#e9efea}code{font-family:Consolas,monospace;background:#e9eee7;padding:2px 4px;overflow-wrap:anywhere}.references .en{font-size:13px}.references .zh{font-size:13px}.references .columns{grid-template-columns:1.4fr 1fr}.references .note{display:none}footer{padding:25px 5vw;background:#e9efe9;font-size:12px;color:var(--muted)}@media(max-width:1200px){.layout{grid-template-columns:165px 1fr}nav{padding-left:15px}.columns,.col-head{grid-template-columns:1fr 1fr}.note{grid-column:1/-1;margin:14px 18px 0}.col-head span:last-child{display:none}}@media(max-width:760px){.layout{display:block}nav{height:auto;position:relative;display:flex;gap:12px;overflow:auto;white-space:nowrap;border-bottom:1px solid var(--line);padding:10px 16px}nav strong{display:none}main{padding:0 16px 40px}.col-head{display:none}.columns,.references .columns{display:block}.cell{padding:12px 0}.zh{border-left:0;border-top:1px dashed var(--line)}.note{padding:14px;margin:6px 0}.en:before{content:'ENGLISH ORIGINAL';display:block;font:10px system-ui;color:var(--muted);letter-spacing:.1em}.zh:before{content:'中文翻译';display:block;font:10px system-ui;color:var(--muted)}header{padding:30px 20px}h1{font-size:29px}.section-title{font-size:21px}}@media print{nav,.col-head,.buttons{display:none}.layout{display:block}main{padding:0}header{padding:15px}.columns{grid-template-columns:1fr 1fr}.note{grid-column:1/-1;margin:10px 0}.block{break-inside:auto}.figure{break-inside:avoid}body{font-size:10pt}a{color:inherit}footer{background:white}}
'''
out=['<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>环面码量子纠错 · 中英对照精读</title><style>'+css+'</style><body>']
out.append('''<header><div class="eyebrow">Research companion · Full paper + supplement</div><h1>基于环面码的量子纠错</h1><div class="sub">Quantum error correction with the toric code</div><p>英文原文、中文翻译与逐段解读并排阅读。涵盖 19 页全文、补充材料、11 幅图与 1 张表，并比较 8 项核心相关工作。</p><p class="meta">Atom Computing and Collaborators · arXiv:2606.04079v1 · 2026-06 · 阅读版制作 2026-10-22</p><p class="meta">解读与推论单独标识。225 秒是重复码拟合寿命；90 轮是较小环面码的已测深度。详见文末分析。</p><div class="buttons"><a href="#sec-abstract">从摘要开始</a><a href="#critical-notes">深度解读与相关工作</a><a href="original.pdf">源 PDF</a><a href="paper.md">Markdown 全文</a><a href="translation_notes.md">翻译说明</a></div></header><div class="layout"><nav aria-label="章节目录"><strong>阅读目录</strong>''')
for s,label in sections.items():out.append(f'<a href="#sec-{s}">{esc(label)}</a>')
out.append('<a href="#critical-notes">深度解读 · 相关工作</a><a href="#terminology">术语表</a></nav><main><div class="col-head"><span>ENGLISH ORIGINAL</span><span>中文翻译</span><span>解读 · 非原文</span></div>')
last=None
for b in blocks:
 if b['section']!=last:
  if last is not None:out.append('</section>')
  last=b['section'];out.append(f'<section class="{last}" aria-labelledby="sec-{last}"><h2 class="section-title" id="sec-{last}">{esc(sections[last])}</h2>')
 out.append(f'<article class="block" id="{b["id"]}"><div class="source"><a href="#{b["id"]}">{esc(b["source_anchor"])}</a><a href="original.pdf#page={b["pages"][0]}">核对原 PDF ↗</a></div>')
 if b.get('title'):out.append('<h3>'+esc(b['title'])+'</h3>')
 if b.get('asset'):
  encoded=base64.b64encode((ROOT/b['asset']).read_bytes()).decode()
  uri='data:image/png;base64,'+encoded
  iw,ih=Image.open(ROOT/b['asset']).size
  out.append(f'<figure class="figure"><img src="{uri}" width="{iw}" height="{ih}" alt="{esc(b["title"])}"><figcaption class="fig-label">{esc(b["caption_id"])} · 源 PDF 第 {b["pages"][0]} 页 · <a href="#{b["placed_near"]}" style="display:inline">对应段落 {b["placed_near"]}</a></figcaption></figure>')
 out.append('<div class="columns"><div class="cell en" lang="en">'+esc(b['original'])+'</div><div class="cell zh" lang="zh-CN">'+esc(b['translation'])+'</div><aside class="cell note"><small>阅读解读 · 非原文</small>'+esc(b['explanation'])+'</aside></div></article>')
out.append('</section><section class="analysis" id="terminology"><h2>术语表</h2>'+simple_md(terms)+'</section><section class="analysis" id="critical-notes">'+simple_md(analysis)+'</section></main></div><footer>源文件为用户提供的 PDF。英文著录与图表保持来源可追溯；人工解读、模型推导与后续建议均单独标识。离线阅读版 · 无外部网络依赖。</footer></body></html>')
(ROOT/'reader.html').write_text('\n'.join(out),encoding='utf-8')
readme='''# 2606.04079v1 精读包

优先打开 reader.html：英文 / 中文 / 解读三栏，图表已内嵌，可离线阅读；窄屏改为上下排列。使用浏览器 Ctrl+F 搜索术语或 S 段落号。页内目录可定位各节，点击“核对原 PDF”查看源页。

- paper.md：全文中英对照，含完整补充材料、术语表与深度解读。
- analysis.md：独立的详细分析、关键结果表与相关工作比较。
- source_map.json：146 个原文/译文块及 12 个图表图注来源记录。
- translation_notes.md：翻译范围、公式排版与原文不一致说明。
- original.pdf：用户提供文件的同字节副本。
- assets/：原始页面渲染和从 PDF 裁剪的图表。

HTML 内图像为高分辨率裁剪，可浏览器缩放；精细矩阵请核对源 PDF。HTML 无需安装依赖。重新构建脚本保留在工作目录，不影响阅读。
'''
(ROOT/'README.md').write_text(readme,encoding='utf-8')
print('Built',len(blocks),'aligned blocks;',len(d['captions']),'captions; HTML',round((ROOT/'reader.html').stat().st_size/1e6,2),'MB; MD',round((ROOT/'paper.md').stat().st_size/1000),'KB')

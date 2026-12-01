import json,re,pathlib,html,fitz,importlib.util,base64
OUT=pathlib.Path(r'D:/论文阅读/2606.03922v1_双语精读')
raw=json.loads((OUT/'raw_blocks.json').read_text(encoding='utf-8'))
r=json.loads((OUT/'translated_blocks.json').read_text(encoding='utf-8'))
def clean(t):
 t=re.sub(r'([A-Za-z])-\n([a-z])',r'\1\2',t)
 return re.sub(r'\s+',' ',t).strip()
# Repair math reading order and markup without changing the source's prose.
fix={
'S017': [('T Rabi 2 =','T₂ᴿᵃᵇⁱ =')],
'S040': [('Mandel pa- rameter Q = σ2 N N −1','Mandel parameter Q = σN²/N̄ − 1')],
'C013': [('Ω′ = √ Ω2 + ∆2','Ω′ = √(Ω² + ∆²)')],
'C047': [('T = 2π/ √ Ω2 + ∆2','T = 2π/√(Ω² + ∆²)')],
'S045': [('k2 = 103','k2 = 10³')],
}
for b in r:
 for old,new in fix.get(b['id'],[]):
  assert old in b['original'],(b['id'],old)
  b['original']=b['original'].replace(old,new)
 b['reading_order']=len([x for x in r[:r.index(b)]])+1
 b['nearby_figure_references']=re.findall(r'Fig\.\s*(\d+)',b['original'])
 b['source_page_label']='–'.join(map(str,[min(b['pages']),max(b['pages'])])) if len(b['pages'])>1 else str(b['page'])
# Tight crop: all six figures, excluding captions and nearby text.
pdf=fitz.open(r'C:/Users/31329/Desktop/2606.03922v1.pdf')
figboxes={1:(2,(54,50,299,215)),2:(3,(54,50,562,325)),3:(4,(54,50,562,233)),4:(5,(54,50,299,382)),5:(7,(54,50,299,218)),6:(8,(314,50,566,333))}
for n,(pg,box) in figboxes.items():pdf[pg-1].get_pixmap(matrix=fitz.Matrix(2.4,2.4),clip=fitz.Rect(box)).save(OUT/'assets'/f'fig{n}.png')
# Reference list: retain all authors and journal details, translate every title.
titles='''基于可重构原子阵列的逻辑量子处理器
使用中性原子处理器进行容错量子计算
使用中性原子逻辑量子比特实现容错操作和材料科学研究
利用亚稳态¹⁷¹Yb原子逻辑量子比特中的擦除错误
在中性原子逻辑处理器上评测机器学习微分方程求解器
用于实现量子伊辛模型的可调二维单里德堡原子阵列
在51原子量子模拟器上探测多体动力学
独立控制的里德堡原子中的多体物理
256原子可编程量子模拟器中的物质量子相
使用数百个里德堡原子量子模拟二维反铁磁体
利用多体量子混沌制备随机态并进行基准测试
光钟中的多量子比特门与薛定谔猫态
通过原子移动编程局域旋转实现多系综计量
微观偶极阱中单原子的亚泊松装载
微观光学偶极阱中的碰撞阻塞
逐原子组装任意无缺陷二维原子阵列
逐原子组装无缺陷一维冷原子阵列
利用动态全息光镊原位合成单原子阵列
基于储库的单原子光镊阵列确定性装载
利用腔增强光晶格迭代组装¹⁷¹Yb原子阵列
光晶格中大规模原子阵列的连续运行
在中性原子量子计算机上重复复用辅助原子以实现逻辑计算
中性原子量子比特阵列中快速、连续、相干的原子替换
相干3000量子比特系统的连续运行
利用omg架构在中性原子阵列中执行线路中途操作
镱原子阵列的微秒级高存活率与原子数分辨检测
用于并行单原子接口的腔阵列显微镜
原子量子比特中的高保真门与线路中途擦除转换
高保真里德堡量子模拟器中的擦除转换
人工智能辅助的数千个无缺陷中性原子阵列并行组装
以最大并行度加速无缺陷原子阵列的组装
通过多光镊算法并行组装任意无缺陷原子阵列
10兆赫兹空间光调制器
用于以兆赫兹速率扫描任意二维光学势的器件
微观偶极阱中少量冷原子之间的光辅助碰撞
跨超精细光谱量化光镊中的光辅助碰撞
光镊俘获镧系原子中的光辅助碰撞
光学微阱中单原子的近确定性制备
快速制备均匀填充的中性原子阵列
灰黏团光镊装载：通过控制碰撞扩大原子阵列组装规模
光镊阵列中的镱核自旋量子比特
光镊阵列中2400个镱原子的高效率装载
三维光晶格中格点的单位占据
基于纳米光纤的冷中性原子光学俘获
利用纠缠原子系综创建单原子和单光子源
利用里德堡阻塞制备原子Fock态
原子系综量子比特的相干性与里德堡阻塞
从分子光谱到稠密里德堡气体中的密度频移
分子共振对里德堡阻塞的影响
介观原子系综中的偶极阻塞与量子信息处理
碱土里德堡原子的高保真纠缠与检测
利用碱土原子光镊阵列中的离子实跃迁控制里德堡激发
通过快速移除污染原子增强自电离辅助的里德堡缀饰
通过里德堡分子光谱揭示电子—镱相互作用
中性原子量子计算机上的高保真并行纠缠门
利用低秩Hessian优化实现高保真门
稠密气体中单个里德堡原子的超冷化学反应
里德堡原子与基态原子变态碰撞中的类扩散再分布
远失谐光晶格中的光电离
钠里德堡能级的微波电离
钠高激发态的场电离'''.splitlines()
reftext=clean(' '.join(raw[i]['text'] for i in [96,97,99,100,102,103]))
refs=re.findall(r'\[(\d+)\]\s*(.*?)(?=\s*\[\d+\]|$)',reftext)
assert len(refs)==len(titles)==61
for (num,en),title in zip(refs,titles):
 n=int(num); source_ix=[i for i in [96,97,99,100,102,103] if (f'[{n}]' in raw[i]['text'])]
 pg=raw[source_ix[0]]['page']
 r.append(dict(id=f'R{n:03}',page=pg,pages=[pg],source_page_label=str(pg),type='reference',original=f'[{n}] {en}',translation=f'[{n}] 题名译文：{title}。作者、刊物、卷页、年份与标识符按左侧原文保留。',reading_note='原稿标注“Manuscript in prep.”，本v1未提供可核查的发表信息。' if n==56 else '',section='参考文献 References（61条题名对照）' if n==1 else '',raw_block_indices=source_ix,confidence='high; bibliographic names retained',reading_order=len(r)+1,figure=None))
for b in r:
 if b['id']=='R020':b['pages']=[9,10];b['source_page_label']='9–10'
figrecords=[]
for n,(pg,box) in figboxes.items():
 caption=next(b for b in r if b.get('figure')==n)
 figrecords.append(dict(id=f'F{n:03}',type='figure',page=pg,bbox=list(box),asset=f'assets/fig{n}.png',caption_id=caption['id'],placed_near=next((b['id'] for b in r if b['type']=='body' and (f'Fig. {n}' in b['original'] or f'Fig. {n}(' in b['original'])),caption['id']),confidence='visually checked tight PDF crop'))
sm={'paper':{'title':raw[0]['text'].strip(),'source_file':'C:/Users/31329/Desktop/2606.03922v1.pdf','version':'arXiv:2606.03922v1','pages':11,'scope':'Full prose, captions and appendices; all 61 references retained, titles translated','retrieval_date':'2026-11-02'},'blocks':r,'figures':figrecords,'tables':[]}
(OUT/'source_map.json').write_text(json.dumps(sm,ensure_ascii=False,indent=2),encoding='utf-8')
notes='''# 翻译与提取说明

本稿以用户提供的11页PDF为翻译源，包含标题、作者信息、摘要、全部正文、致谢与利益披露、附录A–D、六幅原图及完整双语图注、61条参考文献。没有跳过方法附录。参考文献作者、刊物、卷页及标识符完整保留英文，逐条翻译题名；作者专名不另作音译。页眉页码、侧边arXiv水印不作为正文翻译。没有表格原件，解读中的对照表是阅读稿新增。

- 原文的分栏、分页续句已合并；同一PDF文字块包含多段时按语义拆分。source_map保留原始块索引与区域，跨页段落标明页码范围；同块拆出的段落可能共享区域。
- S为正文/元数据，C为图注，F为图片，R为参考文献。图注与图片靠近讨论处插入，因而图注的页码可能与相邻正文不同。
- PDF中的公式曾被拆为多个文字块。集体态、激发概率、有效相互作用A1、Mandel参数与失谐2π时长等已按PDF视觉和上下文恢复为线性数学记号，未把公式破碎残片当作独立段落。平均原子数以N̄表示，保留N作为单阱整数原子数；部分自动提取英文的上横线/上下标会被线性化。必要时可直接对照原PDF及所附原图。
- 原文在一处写394 nm，其余多写395 nm；Γ₄拟合值未写/2π；τ₂b^(N)被称为rate但以τ记号表示。这些疑点保留并加注，不擅自改成推测值。
- 图像从本地PDF裁切，排除周围正文与图注。图中字母、坐标、曲线和数值保留原版；中文解释与图注在图旁，未重绘或翻译图内每一个坐标标签。
- 书目中的变音符号可能保留PDF的组合编码形式，作者姓名以原PDF为准。断行连字符已尽量拼接，原始提取保存在source.txt与raw_blocks.json供追溯。
- 对照译文保留证据限定；“可能机制”“未来可达到”没有译成已证实结果。旁注与analysis.md均为本阅读稿补充，不是论文正文。括号误差按末位不确定度解释，未自行补充置信水平。
- 网络仅用于核实相关工作与正式发表信息，没有以在线正式版替换用户v1正文。已核查2026-10-28正式发表信息，但未逐段审计两版差异。相关论文比较基于可核实摘要/原始页面，不声称均已全文精读。

处理状态：全文对照已完成；无待译正文或缺失图。英文数学排版为可读的线性化版本，非TeX源码级复刻。共享本稿时请保留原论文作者、题名、版本及来源说明。
'''
(OUT/'translation_notes.md').write_text(notes,encoding='utf-8')
intro='''# 利用里德堡阻塞在光镊中快速制备单原子

**英文题名：** Fast single-atom preparation in optical tweezers via Rydberg blockade  
**来源：** 用户提供的2606.03922v1.pdf，11页；翻译基于v1，不混入正式版正文。  
**结构：** 英文原文 → 中文译文 → 阅读旁注；六张原图与双语图注随讨论插入。所有旁注与文后分析均为阅读稿补充。  
**配套文件：** [三栏阅读版](reader.html) · [独立详细解读](analysis.md) · [翻译说明](translation_notes.md) · [原文定位映射](source_map.json)

正式论文已于2026年10月28日发表于[PRX Quantum 7,043019](https://journals.aps.org/prxquantum/abstract/10.1103/8t3p-x6s7)。本稿仍逐段对应用户提供的v1。

## 章节与页码索引

'''
for b in r:
 if b['section']:intro+=f"- [{b['section']}](#{b['id']})（PDF p.{b['page']}）\n"
intro+='\n## 中英对照正文\n\n'
parts=[intro]
for b in r:
 if b['section']:parts.append(f"\n## {b['section']}\n")
 parts.append(f"\n<a id=\"{b['id']}\"></a>\n**Source:** PDF p.{b['source_page_label']} · {b['id']}\n")
 if b.get('figure'):
  f=next(x for x in figrecords if x['caption_id']==b['id'])
  parts.append(f"\n<a id=\"{f['id']}\"></a>\n### 图 {b['figure']} · {f['id']}\n\n**Placed near:** {f['placed_near']} · **Source:** PDF p.{f['page']} / {b['id']}\n\n![图 {b['figure']} 原图]({f['asset']})\n")
 parts.append(f"\n**Original:** {b['original']}\n\n**中文:** {b['translation']}\n")
 if b['reading_note']:parts.append(f"\n> **解释与解读（阅读稿补充）：** {b['reading_note']}\n")
terms='''
## 常用术语对照

| English | 中文与含义 |
|---|---|
| optical tweezer | 光镊，紧聚焦激光形成的局域俘获势 |
| filling fraction | 填充率，此处主要指P(1) |
| multi-atom probability | 多原子概率P(N>1)，不包括空阱 |
| light-assisted collisions (LAC) | 光辅助碰撞 |
| Rydberg blockade | 里德堡阻塞，强相互作用抑制同一阻塞区内多重激发 |
| collective Rabi oscillation | 集体拉比振荡，理想频率随√N增强 |
| autoionization | 自电离，本文利用离子实激发快速移除里德堡原子 |
| keep-one / remove-one | 保留一个 / 每次移除一个 |
| dephasing / decoherence | 退相位 / 退相干 |
| metastable state | 亚稳态，本文为³P₀ |
| two-body loss | 二体损失，本文用N→N−2通道描述 |
| sub-Poissonian | 亚泊松，原子数方差小于均值 |
| Rydberg spaghetti | 密集混合的里德堡双原子能级结构，保留术语以免误译 |
| quasi-deterministic | 准确定性或近确定性，并不表示100% |
'''
parts.append(terms)
analysis=(OUT/'analysis.md').read_text(encoding='utf-8-sig')
parts.append('\n---\n\n'+analysis)
(OUT/'paper.md').write_text('\n'.join(parts),encoding='utf-8')
# HTML is an offline three-column reading companion; figures embedded to make sharing easy.
try:
 import markdown
 md=lambda s:markdown.markdown(s,extensions=['tables','fenced_code'])
except ImportError:
 md=lambda s:'<pre>'+html.escape(s)+'</pre>'
esc=html.escape
nav=''.join(f'<a href="#{b["id"]}">{esc(b["section"])}</a>' for b in r if b['section'])
body=[]
for b in r:
 if b['section']:body.append(f'<h2>{esc(b["section"])}</h2>')
 if b.get('figure'):
  n=b['figure'];f=next(x for x in figrecords if x['caption_id']==b['id'])
  data=base64.b64encode((OUT/f['asset']).read_bytes()).decode()
  body.append(f'<figure id="{f["id"]}"><img src="data:image/png;base64,{data}" alt="原论文图{n}" loading="lazy"><figcaption>图{n} · PDF p.{f["page"]} · {b["id"]} · 原图保留英文标注，完整双语图注见下方</figcaption></figure>')
 note=b['reading_note'] or ('参考文献：作者及书目信息按原文保留；此处翻译题名。' if b['type']=='reference' else '对应原文的忠实翻译；综合分析见文后“详细解读”。')
 body.append(f'<article id="{b["id"]}"><div class="locator">PDF p.{b["source_page_label"]} · {b["id"]}</div><div class="triple"><div class="original"><span class="label">ENGLISH ORIGINAL</span><p>{esc(b["original"])}</p></div><div class="translation"><span class="label">中文翻译</span><p>{esc(b["translation"])}</p></div><aside><span class="label">解释与解读 · 阅读稿补充</span><p>{esc(note)}</p></aside></div></article>')
css='''*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:80px}body{margin:0;background:#f3f1ec;color:#252b33;font-family:"Segoe UI","Microsoft YaHei",sans-serif;line-height:1.85}header{background:#142a35;color:#fff;padding:48px 5vw 38px}header .eyebrow{letter-spacing:3px;color:#a9cec4;font-size:12px}h1{font-size:32px;line-height:1.4;margin:12px 0}header p{max-width:1100px;color:#d7e0e3}a{color:#177e82}header a{color:#afdcd1}.layout{display:grid;grid-template-columns:220px minmax(0,1fr);max-width:1840px;margin:auto}nav{position:sticky;top:0;align-self:start;height:100vh;overflow:auto;padding:24px 18px;font-size:13px;border-right:1px solid #d9d8d1}nav a{display:block;text-decoration:none;margin:0 0 13px;line-height:1.6}main{padding:26px 30px 90px;min-width:0}h2{font-size:22px;margin:40px 0 18px;padding-bottom:12px;border-bottom:2px solid #bfd2cd}h3{font-size:19px}.locator{font-size:12px;color:#6c7277;padding:8px 15px;border-bottom:1px solid #eee9df;font-variant-numeric:tabular-nums}article{background:#fff;border:1px solid #e3e1da;border-radius:7px;margin:15px 0;scroll-margin-top:20px;overflow:hidden}.triple{display:grid;grid-template-columns:1fr 1fr .78fr}.triple>div,.triple>aside{padding:17px 20px}.translation{border-left:1px solid #ebe8e0}aside{background:#eaf1ec;border-left:1px solid #d8e4dc;font-size:14px}.label{font-size:11px;letter-spacing:1px;color:#47706a;font-weight:700}.original p{font-family:Georgia,"Times New Roman",serif;font-size:16px;line-height:1.8;overflow-wrap:anywhere}.translation p{font-size:15px}p{margin:10px 0}figure{margin:24px 0;background:#fff;padding:20px;border:1px solid #e3e1da}figure img{display:block;width:auto;height:auto;max-width:100%;max-height:760px;margin:auto}figcaption{font-size:12px;color:#697274;text-align:center;margin-top:12px}.overview{background:#fff8e9;border-left:4px solid #bb8c3b;padding:18px 22px}table{border-collapse:collapse;width:100%;font-size:14px;background:white;margin:18px 0}td,th{border:1px solid #d7dedb;padding:12px;text-align:left;vertical-align:top}th{background:#dceae4}.essay{max-width:1120px;font-size:16px}.essay blockquote{border-left:3px solid #91b5a7;padding-left:18px;color:#63716b}.tools{margin-top:20px;display:flex;gap:12px;flex-wrap:wrap}.tools a{border:1px solid #627c82;border-radius:4px;padding:5px 12px;text-decoration:none;font-size:13px}pre{white-space:pre-wrap;word-wrap:break-word;font:inherit}@media(max-width:1100px){.layout{grid-template-columns:180px minmax(0,1fr)}main{padding:15px}.triple{grid-template-columns:1fr 1fr}.triple aside{grid-column:1/-1;border-left:0;border-top:1px solid #d8e4dc}}@media(max-width:760px){.layout{display:block}nav{position:relative;height:auto;max-height:210px;border-bottom:1px solid #ddd}.triple{display:block}.translation{border-left:0;border-top:1px solid #ebe8e0}header{padding:28px 20px}h1{font-size:25px}figure{padding:8px}}@media print{nav,.tools{display:none}.layout{display:block}header{color:#111;background:#fff;padding:10px}header p{color:#333}main{padding:0}article,figure{break-inside:avoid}.triple{grid-template-columns:1fr 1fr .8fr}aside{background:#f4f6f3}h2{break-after:avoid}}'''
page='<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>里德堡阻塞快速单原子制备 · 全文双语精读</title><style>'+css+'</style></head><body><header><div class="eyebrow">PAPER COMPANION · ¹⁷¹Yb · arXiv:2606.03922v1</div><h1>利用里德堡阻塞在光镊中快速制备单原子</h1><p>Fast single-atom preparation in optical tweezers via Rydberg blockade<br>英文原文 / 中文翻译 / 旁注解读 · 11页全文及附录 · 六幅原图 · 相关工作比较</p><div class="tools"><a href="#analysis">详细解读与相关工作 ↓</a><a href="paper.md">Markdown全文</a><a href="analysis.md">独立解读</a><a href="translation_notes.md">翻译与提取说明</a></div></header><div class="layout"><nav><strong>章节导航</strong><p>源文件：用户提供v1<br>检索日期：2026-11-02</p>'+nav+'<a href="#terms">常用术语</a><a href="#analysis">详细解读与相关工作</a></nav><main><div class="overview"><strong>阅读前先分清三个结果</strong><p>64.8 µs对应58.2%的单原子填充；74.8%的方案需额外约5 ms冷却与态制备；99%是低损失条件下的模拟预测。原文、翻译和阅读稿的解释分别排列。全部数字与段落对应用户v1。</p><p>正式论文于2026-10-28发表在<a href="https://journals.aps.org/prxquantum/abstract/10.1103/8t3p-x6s7">PRX Quantum 7,043019</a>；本稿不以正式版替换v1。页码按PDF计。</p></div>'+''.join(body)+'<section id="terms" class="essay">'+md(terms)+'</section><section id="analysis" class="essay">'+md(analysis)+'</section></main></div></body></html>'
(OUT/'reader.html').write_text(page,encoding='utf-8')
readme='''# 双语论文阅读包

优先打开 **reader.html**：宽屏并排显示英文、中文和解读；窄屏自动调整。六张原图已嵌入，HTML本身可离线阅读。

- paper.md：全文双语、图注、术语与文后详细解读。
- analysis.md：独立详细分析、机制推导、实验对比、局限与六篇相关工作。
- source_map.json：稳定段落ID、PDF页码及来源区域。
- translation_notes.md：翻译范围、数学记号恢复与原文疑点。
- assets/fig1.png—fig6.png：从用户PDF裁出的六幅原图。
- source.txt、raw_blocks.json：原始提取，供追溯。

翻译版本：arXiv:2606.03922v1。作者原文、中文翻译与阅读稿补充已分别标明。
'''
(OUT/'README.md').write_text(readme,encoding='utf-8')
print('Exported',len(r),'paired blocks,',len(figrecords),'figures')
print('markdown_available',importlib.util.find_spec('markdown') is not None)
print('playwright_available',importlib.util.find_spec('playwright') is not None)

from pathlib import Path
import json, re, html, shutil, hashlib
from difflib import SequenceMatcher
import fitz, bs4, markdown

ROOT=Path(__file__).resolve().parent
PDF=Path('C:/Users/31329/Desktop/2610.40329v1.pdf')
doc=fitz.open(PDF)
blocks=json.loads((ROOT/'html_blocks.json').read_text(encoding='utf-8'))
translations=json.loads((ROOT/'translations.json').read_text(encoding='utf-8'))
soup=bs4.BeautifulSoup((ROOT/'arxiv.html').read_text(encoding='utf-8'),'html.parser')
elements=[p for p in soup.select('p.ltx_p, figcaption, h1.ltx_title, h2.ltx_title, h3.ltx_title, h4.ltx_title') if not p.find_parent('figcaption') and not p.find_parent(class_='ltx_bibliography')]
assert len(elements)==len(blocks)==len(translations)

# Rectangles verified against the supplied PDF, in PDF points; captions remain separate.
crops={6:(2,(66,48,547,267),'fig1.png','F001'),14:(3,(325,49,548,382),'fig2.png','F002'),22:(4,(64,49,286,383),'fig3.png','F003'),27:(5,(65,49,544,268),'fig4.png','F004'),38:(6,(70,50,287,181),'fig5.png','F005'),69:(8,(54,114,300,210),'table1.png','T001')}
for i,(p,box,name,aid) in crops.items():
    doc[p-1].get_pixmap(matrix=fitz.Matrix(2.5,2.5),clip=fitz.Rect(box)).save(str(ROOT/'assets'/name))

# A paragraph can cross a page boundary. Ranges below follow the supplied PDF.
def pages(i):
    if i in crops:return [crops[i][0]]
    if i<=5:return [1]
    if i==7:return [1,2]
    if 8<=i<=10:return [2]
    if i==11:return [2,3]
    if 12<=i<=20:return [3]
    if i==21 or 23<=i<=30:return [4]
    if i==31:return [4,5]
    if 32<=i<=37 or i==39:return [5]
    if i==40:return [5,6]
    if 41<=i<=46:return [6]
    if i==47:return [6,7]
    if 48<=i<=62:return [7]
    if i==63:return [7,8]
    return [8]

def norm(t):return re.sub(r'[^a-z0-9]','',t.lower())
page_text=[norm(p.get_text()) for p in doc]
mapping=[]
count=0;cap=0
for i,b in enumerate(blocks):
    iscap=i in crops
    if iscap:cap+=1;bid=f'C{cap:03}'
    else:count+=1;bid=f'S{count:03}'
    ps=pages(i)
    b.update(block_id=bid,page_numbers=ps,reading_order=i,block_type='caption' if iscap else ('heading' if b['tag'].startswith('h') else 'paragraph'),translation=translations[str(i)][0],reading_note=translations[str(i)][1],confidence='high',nearby_visual_references=re.findall(r'(?:Fig(?:ure)?\.?|Table)\s*\d+',b['text']))
    # Preserve source element and PDF-page range for reliable follow-up.
    b['source_anchor']=elements[i].find_parent(id=True).get('id') if elements[i].find_parent(id=True) else None
    b['pdf_text_overlap']=round(SequenceMatcher(None,norm(b['text']),''.join(page_text[p-1] for p in ps),autojunk=False).find_longest_match().size/max(1,len(norm(b['text']))),3)
    mapping.append(b.copy())

table='''| Error source / 误差来源 | Current / 当前 | RSC | RSC + 3× intensity + cavity filtering / 综合改进 |
|---|---:|---:|---:|
| Doppler shifts / 多普勒频移 | 12.6 | 2.26 | 0.76 |
| Finite interaction / 有限相互作用 | 2.3 | 0.10 | 0.16 |
| Rydberg decay / 里德伯衰变 | 2.7 | 2.68 | 1.59 |
| Laser frequency noise / 激光频率噪声 | 1.9 | 1.96 | 0.45 |
| Laser intensity noise / 激光强度噪声 | 0.1 | 0.10 | 0.10 |
| Total / 总计 | 19.6 | 7.10 | 3.06 |'''

terms='''| English | 中文 | 本文含义 |
|---|---|---|
| optical tweezer | 光镊 | 强聚焦光形成的单原子阱 |
| Rydberg state | 里德伯态 | 高主量子数的原子激发态 |
| blackbody radiation (BBR) | 黑体辐射 | 环境热辐射，能诱导邻近里德伯态跃迁 |
| contaminant state | 污染态 | 非目标里德伯态，可能带来时空关联误差 |
| clock state | 钟态 | 此处为铯基态两个 mF=0 超精细态 |
| Rabi frequency | 拉比频率 | 本文 Ω 常为角频率，Ω/2π 才以 Hz 表示 |
| raw fidelity | 未经后选择的保真度 | 与丢弃原子损失事件后得到的条件保真度区分 |
| average Clifford fidelity | 平均 Clifford 门保真度 | RB 对编译后 Clifford 操作的估计 |
| echo randomized benchmarking | 回波随机基准测试 | 本文 CZ 主要测量协议 |
| symmetric stabilizer benchmarking | 对称稳定子基准测试 | 减小单量子位误差影响的检验方法 |
| Raman sideband cooling (RSC) | 拉曼边带冷却 | 逐步降低振动量子数 |
| finite interaction | 有限相互作用 | 阻塞强度有限及多能级、运动相关误差 |
| light shift / ac Stark shift | 光移／交流 Stark 位移 | 光场导致能级偏移 |
| shelving | 布居暂存 | 将已准备的布居转入不受下一脉冲作用的能级 |
| virtual Z rotation | 虚拟 Z 旋转 | 通过更新后续脉冲相位实现 |
| time-optimal gate | 时间最优门 | 沿用给定模型与控制约束下的协议称呼 |'''

meta='''# 低温原子阵列中的高保真通用量子门

**High-Fidelity Universal Quantum Gates in a Cryogenic Atom Array**

Junlan Jin, Donghyuk Seo, Yue Shi, Yukai Lu, Jeff D. Thompson, Waseem S. Bakr；Princeton University（普林斯顿大学物理系／电气与计算机工程系）。Junlan Jin 与 Donghyuk Seo 同等贡献；通信作者 Waseem S. Bakr（wbakr@princeton.edu）。

来源：用户提供的 `2610.40329v1.pdf`，10 页，arXiv v1；提交日期 2026-10-29，PDF 首页署日期 2026-10-30。制作与相关工作核验日期：2026-11-02。

阅读方式：每段保留英文、中文和单独标注的解读；页码均为 PDF 页码。公式以可读符号或原始 LaTeX 保留，HTML 的英文栏保留 MathML。正文、全部附录、5 幅图与表 I、致谢和利益冲突均已覆盖。参考文献保留完整原始书目信息，避免翻译姓名、卷页与期刊缩写造成检索歧义。本文未设置独立 Data/Code Availability 段落。

[原文入口](https://arxiv.org/abs/2610.40329v1) · [详细分析与相关工作](analysis.md) · [三栏阅读版](reader.html) · [翻译与核验说明](translation_notes.md)

'''
md=[meta,'## 章节索引\n']
nav=[]
for b in blocks:
    if b['block_type']=='heading':
        md.append(f'- [{b["translation"]}](#{b["block_id"]})\n')
        nav.append(f'<a href="#{b["block_id"]}">{html.escape(b["translation"])}</a>')
md.append('\n## 全文中英对照\n')
rows=[]
# Figures moved to the first substantive descriptive discussion rather than float order.
insert_after={11:6,16:14,26:22,33:27,40:38,65:69}
order=[]
for i in range(len(blocks)):
    if i in crops:continue
    order.append(i)
    if i in insert_after:order.append(insert_after[i])

def orig_html(el):
    el=bs4.BeautifulSoup(str(el),'html.parser')
    for a in el.find_all('a'):
        if a.get('href','').startswith('#bib'):a['href']='#references'
        elif a.get('href','').startswith('#'):a['href']='https://arxiv.org/html/2610.40329v1'+a['href']
    for tag in el.find_all(True):
        if tag.name not in ['math','mi','mn','mo','mrow','msub','msup','msubsup','mfrac','mtext','semantics','annotation','mstyle','mspace','msqrt','mover','munder']:
            tag.attrs={k:v for k,v in tag.attrs.items() if k in ['href','title']}
    return str(el)

for i in order:
    b=blocks[i];bid=b['block_id'];loc='p.'+'–'.join(map(str,b['page_numbers']))
    zh,note=translations[str(i)]
    md.append(f'\n<a id="{bid}"></a>\n\n**Source:** {loc} {bid}\n\n')
    if b['block_type']=='heading':
        md.append(f'## {zh}\n\n**Original:** {b["text"]}\n\n**中文:** {zh}\n\n')
        rows.append(f'<h2 id="{bid}">{html.escape(zh)} <small>{loc} · {bid}</small></h2>')
        continue
    visual=''
    if i in crops:
        p,box,name,aid=crops[i]
        placement=next(k for k,v in insert_after.items() if v==i)
        mapping.append(dict(block_id=aid,block_type='table' if aid.startswith('T') else 'figure',page_numbers=[p],asset='assets/'+name,crop_box_pdf_points=box,caption_id=bid,placed_after=blocks[placement]['block_id'],confidence='high'))
        md.append(f'<a id="{aid}"></a>\n\n**Placed near:** {blocks[placement]["block_id"]}；**Source:** {loc} {bid}\n\n![{aid}](assets/{name})\n\n')
        visual=f'<figure id="{aid}"><img src="assets/{name}" alt="{aid}"><figcaption>{aid} · {loc} · 配合 {blocks[placement]["block_id"]} 阅读</figcaption></figure>'
        if i==69:
            md.append(table+'\n\n')
            visual+=markdown.markdown(table,extensions=['tables'])
    md.append(f'**Original:** {b["text"]}\n\n**中文:** {zh}\n\n**解读（非原文）：** {note}\n\n')
    rows.append(f'<section id="{bid}" class="block"><div class="anchor">{loc} · {bid} <a href="source.pdf#page={b["page_numbers"][0]}">查看 PDF</a></div>{visual}<div class="columns"><div class="en"><label>ENGLISH · 原文</label>{orig_html(elements[i])}</div><div class="zh"><label>中文 · 翻译</label><p>{html.escape(zh)}</p></div><aside><label>READING NOTE · 解读</label><p>{html.escape(note)}</p></aside></div></section>')

refs=[]
for i,li in enumerate(soup.select('.ltx_bibitem'),1):
    tx=li.get_text(' ',strip=True)
    tx=re.sub(r'^\[\s*\d+\s*\]\s*','',tx)
    refs.append(f'{i}. {tx}')
assert len(refs)==70,len(refs)
refmd='\n'.join(refs)
md+=['\n## 术语表\n',terms,'\n## 阅读提示与深入分析\n', (ROOT/'analysis.md').read_text(encoding='utf-8'),'\n<a id="references"></a>\n\n## 原文参考文献（70 条）\n\n',refmd]
(ROOT/'paper.md').write_text('\n'.join(md),encoding='utf-8')
(ROOT/'source_map.json').write_text(json.dumps({'source_pdf':str(PDF),'source_sha256':hashlib.sha256(PDF.read_bytes()).hexdigest(),'version':'v1','page_count':10,'authoring_date':'2026-11-02','blocks':mapping,'bibliography':refs},ensure_ascii=False,indent=2),encoding='utf-8')
analysis_html=markdown.markdown((ROOT/'analysis.md').read_text(encoding='utf-8'),extensions=['tables','fenced_code'])
css='''*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:90px}body{margin:0;color:#26302e;background:#f5f4ee;font-family:"Segoe UI","Microsoft YaHei",sans-serif;line-height:1.85}header{padding:55px 5vw 32px;background:#e5ece7;border-bottom:1px solid #c5d1c9}header h1{max-width:1100px;font-size:35px;line-height:1.4;margin:10px 0}header p{max-width:1050px}small,.anchor{color:#69766e;font-size:12px}a{color:#24664e}nav{position:sticky;top:0;z-index:2;background:#fffdf8ed;backdrop-filter:blur(10px);padding:10px 4vw;border-bottom:1px solid #ddd;display:flex;gap:18px;align-items:center;flex-wrap:wrap}nav a{font-size:13px}main{max-width:1800px;margin:auto;padding:25px 4vw 70px}.toc{columns:3;padding:25px;background:#fffdf8}.toc a{display:block;font-size:14px;padding:3px}h2{font-size:25px;margin:50px 0 20px}h2 small{display:block}.block{background:#fffdf8;margin:18px 0;border:1px solid #dedfd4;border-radius:8px;overflow:hidden}.anchor{padding:8px 20px;border-bottom:1px solid #ecece5}.anchor a{float:right}.columns{display:grid;grid-template-columns:1fr 1fr .76fr}.columns>div,.columns>aside{padding:22px 25px;min-width:0;overflow-wrap:anywhere}.zh{border-left:1px solid #e4e5dc}.en{font-family:Georgia,"Times New Roman",serif;font-size:16px}.en p,.zh p,aside p{margin:9px 0}.columns label{display:block;color:#6b7970;font:11px "Segoe UI",sans-serif;letter-spacing:1.5px;margin-bottom:14px}aside{background:#edf2eb;border-left:3px solid #a4b6a0;font-size:15px}.zh{font-size:16px}figure{margin:20px auto;max-width:1100px;padding:0 20px;text-align:center}figure img{max-width:100%;max-height:800px;height:auto}figcaption{font-size:12px;color:#6b7970}math{font-size:1em}table{border-collapse:collapse;width:100%;font-size:14px;background:#fff}th,td{border:1px solid #d9dfd6;padding:10px 13px;text-align:left}th{background:#e5ece7}.analysis{max-width:1150px;margin:50px auto}.analysis h1{font-size:30px}.analysis h2{font-size:24px}.analysis p{margin:18px 0}.refs{font-size:13px;overflow-wrap:anywhere}button{border:1px solid #afc1b2;background:#e5ece7;color:#214d38;padding:7px 13px;border-radius:5px;cursor:pointer}.metrics{display:flex;gap:25px;flex-wrap:wrap;margin-top:22px}.metrics div{padding:10px 20px;background:#ffffff88;border-radius:7px}.metrics strong{display:block;font-size:26px}.metrics span{font-size:13px}.notes-off aside{display:none}.notes-off .columns{grid-template-columns:1fr 1fr}@media(max-width:1000px){.columns{grid-template-columns:1fr 1fr}.columns aside{grid-column:1/-1}.toc{columns:2}}@media(max-width:620px){.columns,.notes-off .columns{display:block}.toc{columns:1}header h1{font-size:27px}main{padding:15px}.columns>div,.columns>aside{padding:18px}.zh{border-left:0;border-top:1px solid #ddd}}@media print{nav{display:none}body{background:white}main{padding:0}.columns{grid-template-columns:1fr 1fr}.columns aside{grid-column:1/-1}.block{break-inside:auto}header{padding:20px}a{color:inherit}h2{break-after:avoid}}'''
ht=f'''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>低温原子阵列中的高保真通用量子门｜中英精读</title><style>{css}</style><header><div>QUANTUM PAPER READER · arXiv:2610.40329v1 · 2026-11-02</div><h1>低温原子阵列中的<br>高保真通用量子门</h1><p>High-Fidelity Universal Quantum Gates in a Cryogenic Atom Array</p><p>Junlan Jin · Donghyuk Seo · Yue Shi · Yukai Lu · Jeff D. Thompson · Waseem S. Bakr<br>Princeton University · PDF 10 页 · 正文及全部附录 · 5 图 1 表 · 70 条原始参考文献</p><p>左栏英文，中央中文，右栏为单独标注的阅读解读。解读及末尾分析属于本阅读版作者的解释；数字、模型假设与实验结果请结合原文核对。</p><div class="metrics"><div><strong>99.970(2)%</strong><span>实测 · 单量子位平均 Clifford</span></div><div><strong>99.76(8)%</strong><span>实测 · raw CZ</span></div><div><strong>99.97%</strong><span>模型预测 · 综合改进后 CZ</span></div></div></header><nav><a href="#contents">目录</a><a href="#analysis">详细分析／相关工作</a><a href="#terms">术语</a><a href="#references">参考文献</a><a href="source.pdf">原始 PDF</a><button onclick="document.body.classList.toggle('notes-off')">显示／隐藏解读</button><button onclick="window.print()">打印／另存 PDF</button></nav><main><div id="contents" class="toc">{''.join(nav)}</div>{''.join(rows)}<section id="terms" class="analysis"><h2>术语表</h2>{markdown.markdown(terms,extensions=['tables'])}</section><article id="analysis" class="analysis">{analysis_html}</article><section id="references" class="refs"><h2>原文参考文献</h2><p>完整保留书目资料；未对每条文献逐一作独立事实核验。相关工作表中的 9 项已核验原始入口。</p>{markdown.markdown(refmd)}</section></main></html>'''
(ROOT/'reader.html').write_text(ht,encoding='utf-8')
shutil.copy2(PDF,ROOT/'source.pdf')
print(json.dumps({'blocks':len(blocks),'bilingual_pairs':len(order),'figures':5,'tables':1,'references':len(refs),'source_map_entries':len(mapping),'output':str(ROOT)},ensure_ascii=False))

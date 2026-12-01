from pathlib import Path
import json,re,runpy,hashlib,shutil
import pdfplumber,pypdfium2 as pdfium
from PIL import Image,ImageOps,ImageDraw
R=Path(__file__).resolve().parent.parent
blocks=runpy.run_path(str(R/'work/content.py'))['blocks']
figures=runpy.run_path(str(R/'work/figures.py'))['figures']
figures[-1]['bbox']=[88,60,260,188]
titles=runpy.run_path(str(R/'work/reference_titles.py'))['titles']
blocks[15]['explanation']='对正交的795/475 nm两束光，波矢模合成约为1.54×10⁷ m⁻¹，与正文近似一致。使用原文约50 mm/s估算σν≈120 kHz。强驱动降低相对失谐影响，并不代表热运动消失。'
pdf=pdfium.PdfDocument(str(R/'original.pdf'))
for f in figures:
    im=pdf[f['page']-1].render(scale=3).to_pil()
    box=tuple(round(v*3) for v in f['bbox'])
    im.crop(box).save(R/f['asset'])

def clean(t):
    t=re.sub(r'([A-Za-z])\-\n([a-z])',r'\1\2',t)
    t=t.replace('(cid:105)','⟩').replace('(cid:104)','⟨').replace('(cid:48)',"′").replace('(cid:63)','⋆').replace('(cid:39)','≃')
    return re.sub(r'\s+',' ',t).strip()

with pdfplumber.open(R/'original.pdf') as p:
    chunks=[]
    # Read both columns in source order; bibliography starts beneath appendix.
    for page,x0,x1,y0 in [(7,50,303,535),(7,313,566,535),(8,50,303,50),(8,313,566,50),(9,50,303,50),(9,313,566,50)]:
        text=p.pages[page-1].crop((x0,y0,x1,760)).extract_text(x_tolerance=1)
        chunks.append((page,text))
refs=[]
current=None
for page,text in chunks:
    for line in text.splitlines():
        m=re.match(r'^\[(\d+)\]\s*(.*)',line)
        if m:
            if current: refs.append(current)
            current={'id':f'R{int(m[1]):03}','number':int(m[1]),'pages':[page],'type':'reference','raw':m[2]}
        elif current:
            current['raw']+='\n'+line
            if page not in current['pages']:current['pages'].append(page)
if current:refs.append(current)
assert [x['number'] for x in refs]==list(range(1,58)),[x['number'] for x in refs]
for ref in refs:
    ref['original']=clean(ref.pop('raw'))
    ref['original']=ref['original'].replace('Highfidelity','High-fidelity').replace('highfidelity','high-fidelity')
    if ref['number']==41:
        ref['original']='A laser beam resonant on the $|F=2\\rangle\\to|F\u2032=3\\rangle$ cycling transition at 780 nm is shone during 4 µs (in the presence of a repumper beam). Atoms in any hyperfine and Zeeman levels of $5S_{1/2}$ are ejected with a probability better than 99.5%, while atoms in $|r\\rangle$ are not affected. A similar technique was used for the detection of Rydberg states on a dark background in [22].'
    if ref['number']==50:
        ref['original']='The fluctuating phase $\\varphi(t)$ of the blue laser is taken equal to $2\\varphi_{950}(t)$ as its frequency components are within the bandwidth of the cavity used for frequency doubling.'
    ref['translation']=titles[ref['number']-1]
    ref['section']='原参考文献 References'
    ref['page']='–'.join(map(str,ref['pages']))
    ref['explanation']='书目信息按用户提供的v1保留；中文给出题名或技术注释翻译，作者姓名、刊名、卷页以英文条目为准。'

source_hash=hashlib.sha256((R/'original.pdf').read_bytes()).hexdigest()
metadata={'title':'Analysis of imperfections in the coherent optical excitation of single atoms to Rydberg states','title_zh':'单原子相干光激发至里德伯态过程中的非理想因素分析','authors':'Sylvain de Léséleuc, Daniel Barredo, Vincent Lienhard, Antoine Browaeys, Thierry Lahaye','affiliation':'Laboratoire Charles Fabry, Institut d’Optique Graduate School, CNRS, Université Paris-Saclay, 91127 Palaiseau Cedex, France','affiliation_zh':'法国巴黎-萨克雷大学、法国国家科学研究中心、光学研究所研究生院，Charles Fabry实验室，91127 Palaiseau Cedex，法国','arxiv':'1802.10424v1','version_date':'2018-02-28','journal':'Physical Review A 97, 053803 (2018)','doi':'10.1103/PhysRevA.97.053803','source_pdf':'original.pdf','source_sha256':source_hash,'page_count':9,'prepared_date':'2026-10-26','status':'complete','body_block_count':len(blocks),'figure_count':9,'reference_count':57}
ordered=[]
for b in blocks:
    b['reading_order']=len(ordered)+1
    b['nearby_figures']=[f['id'] for f in figures if f['placed_after']==b['id']]
    b['confidence']='high; selectable text, equations and symbols manually checked against PDF'
    ordered.append(b)
    for f in figures:
        if f['placed_after']==b['id']:
            ordered.append(dict(id=f['id'],type='figure',page=f['page'],bbox=f['bbox'],asset=f['asset'],reading_order=len(ordered)+1,placed_after=b['id'],confidence='high; tight manual crop'))
            ordered.append(dict(id=f['caption_id'],type='caption',page=f['page'],original=f['original'],translation=f['translation'],explanation=f['explanation'],figure=f['id'],reading_order=len(ordered)+1))
for ref in refs:
    ref['reading_order']=len(ordered)+1
    ordered.append(ref)
(R/'source_map.json').write_text(json.dumps(dict(metadata=metadata,blocks=ordered),ensure_ascii=False,indent=2),encoding='utf-8')

terminology='''| English / Symbol | 中文 | 本文含义 |
|---|---|---|
| Rydberg state | 里德伯态 | 高主量子数电子激发态 |
| Rabi oscillation / Ω | 拉比振荡 / 有效拉比角频率 | g与r之间的受驱布居振荡；Ω/(2π)以Hz表示 |
| Ωr, Ωb | 红光、蓝光单光子拉比角频率 | 不同于有效双光子Ω |
| Δ, δ | 单光子失谐、双光子失谐 | 与中间态失谐和最终两光子共振条件分别相关 |
| SPAM | 态制备和测量误差 | State preparation and measurement |
| η / ε / ε′ | 制备失败 / 假阳性 / 假阴性 | 见式(1–2)，阳性指判为里德伯态 |
| damping / dephasing | 衰减 / 退相位 | 前者描述振荡幅度下降，后者描述相位关系丢失 |
| dark state g′ | 暗态 / 不参与激发的基态集合 | 四能级模型中非目标基态泄漏汇；勿与STIRAP相干暗态混同 |
| intermediate-state scattering | 中间态散射 | 经短寿命p态自发辐射 |
| ponderomotive force | 有质动力 | 光场对近自由电子的平均作用力 |
| anti-trapping | 反俘获 | 光镊排斥里德伯原子，加快其离开 |
| recapture / trecap | 重新俘获 / 有效再俘获时间 | trecap是precap曲线面积 |
| quantum defect / n⋆ | 量子亏损 / 有效主量子数 | n⋆=n−δ₀ |
| OBE / Lindblad | 光学布洛赫方程 / Lindblad主方程 | 密度矩阵的相干和耗散演化 |
| PDH / ULE | PDH稳频 / 超低膨胀腔 | 激光锁定技术与参考腔材料 |
| power spectral density | 功率谱密度 | 描述噪声随傅里叶频率的分布 |
| STIRAP | 受激拉曼绝热通道 | 沿相干暗态转移布居的替代方案 |
| Rydberg dressing | 里德伯缀饰 | 非共振混入小部分里德伯态的方案 |
'''
(R/'work/terminology.md').write_text(terminology,encoding='utf-8')
md=[f'# {metadata["title_zh"]}\n\n{metadata["title"]}\n',f'**Authors:** {metadata["authors"]}\n\n**作者：** 同上，姓名保留原文。\n\n**Affiliation:** {metadata["affiliation"]}\n\n**单位：** {metadata["affiliation_zh"]}\n',f'**版本：** 用户提供的 arXiv:{metadata["arxiv"]}，2018-02-28，9页，9图。正式发表信息：{metadata["journal"]}。[arXiv](https://arxiv.org/abs/1802.10424v1) · [DOI](https://doi.org/{metadata["doi"]})。\n\n**阅读方式：** 本文件逐段对照；[三栏阅读版](reader.html)把英文、中文和解读并列。[深度分析与相关工作](analysis.md)包含补充推导、证据评价和9篇扩展阅读。页码指原PDF，S为正文段落、F为图、C为图注、R为原参考文献；解释均为阅读者补充，未混入原文。\n']
md+=['## 页面与章节索引\n\n| 原PDF页 | 内容 | 起始段落 |\n|---|---|---|\n| 1 | 摘要、引言、实验序列开头 | [S001](#S001) |\n| 2 | 双光子方案、SPAM | [S007](#S007) |\n| 3 | 探测标定、多普勒效应 | [S013](#S013) |\n| 4 | 中间态散射、相位噪声 | [S018](#S018) |\n| 5 | 相位噪声、排除其他误差 | [S024](#S024) |\n| 6 | 综合模型、改进、致谢、附录起始 | [S029](#S029) |\n| 7 | 附录A、参考[1–10] | [S034](#S034) |\n| 8 | 参考[10–49] | [R010](#R010) |\n| 9 | 参考[50–57] | [R050](#R050) |\n']
section=None
for b in blocks:
    if section!=b['section']:
        section=b['section'];md.append('## '+section+'\n')
    md.append(f'<a id="{b["id"]}"></a>\n\n**Source:** p.{b["page"]} {b["id"]}\n\n**Original:** {b["original"]}\n\n**中文:** {b["translation"]}\n\n**解读（补充）:** {b["explanation"]}\n')
    for f in figures:
        if f['placed_after']==b['id']:
            md.append(f'<a id="{f["id"]}"></a>\n\n### {f["title"]}\n\n**Placed near:** p.{b["page"]} {b["id"]}\n\n**Source:** p.{f["page"]} {f["id"]} / {f["caption_id"]}\n\n![{f["title"]}]({f["asset"]})\n\n<a id="{f["caption_id"]}"></a>\n\n**Original caption:** {f["original"]}\n\n**中文图注:** {f["translation"]}\n\n**Reading note:** {f["explanation"]}\n')
md.append('## 原参考文献 References\n\n完整保留57条原文条目，中文对应题名或技术注释。私人交流、博士论文和筹备中工作保持原有类型，不补造标题或DOI。此处不是把所有57篇都宣称为已独立全文核验；经联网查证的精选延伸工作另见analysis.md。\n')
for b in refs:
    md.append(f'<a id="{b["id"]}"></a>\n\n**Source:** p.{b["page"]} {b["id"]}\n\n**Original:** [{b["number"]}] {b["original"]}\n\n**中文:** [{b["number"]}] {b["translation"]}\n')
md+=['## 术语表\n\n'+terminology,'## 阅读提示\n\n优先对照图2理解耦合与泄漏，再看图3区分测量压缩与动力学衰减，随后通过图6、7理解两项主动干预检验，最后用图8理解受约束最优点。详细推导、模型限制、原稿符号问题以及9篇相关文献，见[深度分析](analysis.md)。\n']
(R/'paper.md').write_text('\n'.join(md),encoding='utf-8')
(R/'work/reader_data.json').write_text(json.dumps(dict(metadata=metadata,blocks=blocks,figures=figures,references=refs,analysis=(R/'analysis.md').read_text(encoding='utf-8'),terminology=terminology),ensure_ascii=False),encoding='utf-8')

notes='''# 翻译与校核说明

## 完整性

已覆盖原PDF全部9页：37个正文/公式/致谢/附录块、9张图、9份完整双语图注、全部57条参考文献（题名或技术注释中文对照）。没有以摘要替代全文；正文无待翻译段落，无OCR待定段落。原稿没有表格，也没有独立的数据/代码可用性或利益冲突章节，因此未补造。

长段落跨页或跨栏时合并，段落ID与源页保留；例如S006跨p.1–2，S013跨p.2–3，S033跨p.6–7。为阅读连贯，S003合并了同一论证链在p.1左右栏的两部分。其余保持原文段落顺序。PDF行末断词、连字和抽取损坏的数学符号按视觉原稿恢复；正文公式用LaTeX转写。姓名和书目信息的变音符号可能因原始PDF字体编码而有轻微差异，应以original.pdf为准。

## 明确区分的文本层

- Original与Original caption：用户提供的论文原文，修复排版断行与数学编码。
- 中文与中文图注：忠实译文，保留数值、引文、条件与语气；首次术语给出对应中文。
- 解读/Reading note与analysis.md：阅读者的推导、解释与批判性评价，不属于作者原文。
- 原参考文献保留作者/期刊/卷页，中文对译题名；技术注释[41]、[50]翻译正文。[35]私人交流、[46][48][49]无题名博士论文、[55]筹备中状态均保留。

## 原稿的不一致与可疑点

1. p.7的α表达式按所列ν数值给出负值，却印为约+0.17；正文和译文保留，旁注说明正强度约定应如何处理。这是本次阅读核查推断，不称为作者正式勘误。
2. p.4的6P₁/₂与p.6的6P₃/₂标记不同，未静默合并。
3. 式(4–5)省略频率到能量的ℏ因子；Fig.8图注的Δ=740 MHz与正文角频率记法不一致。复现时以Δ/(2π)=740 MHz统一。
4. 摘要的n³指寿命；探测假阴性在适用近似下按n⁻³变化。未把二者混写。
5. 图4横轴使用n⋆，正文常用n简写；保留并提示区别。

## 图与阅读排版

9张原图以3倍PDF像素密度裁剪，仅保留图形及其坐标轴、图例和子图标记，不把相邻正文或图注混入。图注在文本中独立双语显示。图按首次实质讨论附近放置，附有原PDF页码与段落定位。原图未重绘，曲线数值没有重新拟合。

## 相关工作与范围

analysis.md列出9篇经原始论文页面/官方元数据核实的前驱、同期和后续工作；包含2025正式发表信息，检索日期2026-10-26。它是主题精选，不是系统综述，也不保证覆盖该日最新进展。外部工作的概述保持摘要/元数据和已核读内容的深度，不宣称完成了所有外部论文全文精读。原始57条引文保留v1状态，不用后来发表信息覆盖历史版本。

## 离线阅读

reader.html使用本地KaTeX排版和本地字体；所有正文、分析和原图均随文件夹提供。它无需在线接口或API。保留整个文件夹或使用ZIP解压后打开；不要单独移动HTML导致assets/vendor相对链接断开。paper.md中的LaTeX是否排版取决于Markdown阅读器，HTML版则已预渲染公式。
'''
(R/'translation_notes.md').write_text(notes,encoding='utf-8')
readme='''# 1802.10424v1 精读文件

优先打开 **reader.html**：英文原文 / 中文翻译 / 解释解读三栏，并附完整分析、术语表和参考文献。

- paper.md：逐段中英文全文，原图与图注就近排列。
- analysis.md：公式推导、逐项证据评价、实验局限、9篇相关工作及阅读顺序。
- source_map.json：S正文/C图注/F图/R原参考文献定位，含源PDF SHA-256。
- translation_notes.md：完整性、译法、原稿不一致和离线说明。
- original.pdf：用户提供的v1原稿副本，未更改。
- assets：原稿9张图的清晰裁剪。
- vendor：离线公式排版库及字体。
- work：文本抽取、编辑源数据、生成与验证脚本。

本文为2018年单原子里德伯相干激发误差分析。分析层已与原文和译文明示区分。2026-10-26整理。
'''
(R/'README.md').write_text(readme,encoding='utf-8')
print(json.dumps(dict(body=len(blocks),figures=len(figures),refs=len(refs),source_map_blocks=len(ordered),paper_chars=len('\n'.join(md))),ensure_ascii=False))

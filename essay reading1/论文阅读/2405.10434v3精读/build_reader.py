from pathlib import Path
import json,re,html,base64,zipfile,hashlib
import pypdfium2 as pdfium
from translations import T,N,REF_TITLES
from prepare import crops

ROOT=Path(__file__).parent
data=json.loads((ROOT/'source_map.json').read_text(encoding='utf8'))
blocks=data['blocks']
sections={
'metadata':'论文信息 / Paper information','abstract':'摘要 / Abstract','intro':'I. 引言 / Introduction','methods':'I A. 实验方法 / Methods','standard':'II. 标准 LDU / Standard LDU','atomloss':'II A. 原子丢失 / Atom loss','rydberg':'II B. 里德伯泄漏 / Rydberg leakage','hyperfine':'II C. 超精细泄漏 / Hyperfine leakage','swap':'III. SWAP LDU','teleport':'III A. 传态式 SWAP LDU / Teleportation-based SWAP LDU','outlook':'IV. 总结与展望 / Summary and outlook','ack':'致谢 / Acknowledgments','appendix1':'附录 A1：里德伯反俘获测量','appendix2':'附录 A2：标准 LDU 逐次实验数据','appendix3':'附录 A3：纠缠门脉冲与酉变换','appendix4':'附录 A4：Bell 态保真度测量','appendix5':'附录 A5：辅助原子丢失导致的失败','appendix6':'附录 A6：标准 LDU 的扩展矩阵','appendix7':'附录 A7：低损耗态检测','references':'参考文献与注释 / References and notes'}

# Typography repair only; retain pre-repair extraction for audit.
repairs={'threeoutcome':'three-outcome','threepulse':'three-pulse','Individuallyaddressed':'Individually-addressed','SWAPstyle':'SWAP-style','fibercoupled':'fiber-coupled','midcircuit':'mid-circuit','auto- matically':'automatically','π 2':'π/2','π 4':'π/4','θ 2':'θ/2','exp −i θ/2 ˆσi':'exp[−iθσ̂ᵢ/2]','exp −i θ/2 (ˆσz ⊗ ˆσz)':'exp[−iθ(σ̂z ⊗ σ̂z)/2]'}
for b in blocks:
    b['original_raw']=b['original']
    for a,c in repairs.items(): b['original']=b['original'].replace(a,c)
    if b['id'].startswith('R') and b['id'] not in T:
        n=int(b['id'][1:])
        title=REF_TITLES.get(n)
        T[b['id']]=f'文献 [{n}]：'+(f'标题译为“{title}”。' if title else '')+'作者姓名、期刊名、卷页、年份和文献标识符保留原文。'
        if n==61:T[b['id']]='[61] T. Noel，Infleqtion 量子计算副总裁，私人通信（2024）。'
    b['translation']=T[b['id']]; b['explanation']=N.get(b['id'],'')
    if b['type']=='figure':
        b['caption_id']='C'+b['id'][1:]
        b['first_substantive_mention']={'F001':'S005','F002':'S012','F003':'S022','F004':'S026','F005':'S017','F006':'S009','F007':'S009','F008':'S038'}[b['id']]
        b['placement_note']='placed near discussion; original page is retained'
    if b['type']=='table':b['caption_id']='C10'+b['id'][-1]
    if b['asset']:
        name=Path(b['asset']).stem;p,box=crops[name]
        b['crop_box_rendered_scale_1_3']=list(box)
        b['crop_box_pdf_points']=[round(x/1.3,3) for x in box]
    b['source_anchor']=f"original.pdf#page={b['pages'][0]}"
data['metadata']['status']='complete; bibliographic proper names retained; extraction caveats in translation_notes.md'
data['metadata']['caption_blocks']=[{'id':b['caption_id'],'parent_id':b['id'],'pages':b['pages'],'original':b['original'],'translation':b['translation']} for b in blocks if 'caption_id' in b]
(ROOT/'source_map.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')

# Re-render tight crops at higher resolution. Labels are fully included.
doc=pdfium.PdfDocument(ROOT/'original.pdf')
for name,(p,box) in crops.items():
    box=list(box)
    if name=='fig2':box[3]=481
    if name=='equation_A2':box[3]=224
    im=doc[p-1].render(scale=3).to_pil()
    im.crop(tuple(round(x*3/1.3) for x in box)).save(ROOT/f'assets/{name}.png')

tables={
'T001':[['输入态 / Input','存在准确率 / Present','缺失准确率 / Absent'],['−y','0.940 (+0.007, −0.008)','0.934 (+0.007, −0.008)'],['+y','0.94(1)','0.93(1)'],['+x','0.95(1)','0.92(1)'],['0','0.94(1)','0.95(1)'],['1','0.92(1)','0.94(1)'],['−x','0.93(1)','0.91(1)'],['Average / 平均','0.938(4)','0.931(4)']],
'T002':[['数据原子 / Data','辅助原子 / Ancilla','解释 / Result','N'],['存在 / Present','0','正确报存在','765'],['存在 / Present','1','误报缺失','49'],['存在 / Present','neither','后选择排除','84'],['缺失 / Absent','0','误报存在','65'],['缺失 / Absent','1','正确报缺失','919'],['缺失 / Absent','neither','后选择排除','118']]}

glossary=[('computational subspace','计算子空间','本实验为 Cs 的两种 mF=0 超精细钟态。'),('leakage','泄漏','状态离开编码空间；可以原子在，也可以不在。'),('erasure','擦除','附带可识别位置标记的错误。'),('LDU','泄漏检测单元','检测是否泄漏，正常时保留数据。'),('LRU','泄漏消减单元','将泄漏带回计算空间，不一定提供标记。'),('ancilla','辅助量子比特／辅助原子','承载标签或接替数据载体。'),('data carrier','数据载体','物理原子，区别于其承载的量子信息。'),('Rydberg state','里德伯态','高激发原子态，用来产生强相互作用。'),('Rydberg dressing','里德伯缀饰','通过耦合使态获得里德伯成分和有效相互作用。'),('anti-trapping','反俘获','阱对特定状态表现为排斥而非束缚。'),('hyperfine leakage','超精细泄漏','本文指向非计算塞曼子能级的泄漏。'),('clock state','钟态','本文为 mF=0 的超精细编码态。'),('LLSD','低损耗态检测','保留原子的投影读出，区分 0/1/缺失。'),('SPAM','态制备和测量','论文 LDU 结果未作 SPAM 校正。'),('postselection','后选择','按已测条件筛选实验样本。'),('Ramsey contrast','Ramsey 条纹对比度','检验相干性的一种指标。'),('sealed two-qubit gate','封闭双比特门','对泄漏传播具有约束的门模型，见原文 [21]。'),('feedforward','前馈／测量反馈','用测量结果决定后续操作。'),('free refilling','免费补充原子','与 SWAP 共享步骤，仍有载体与控制成本。'),('cooling by replacement','通过替换实现冷却','换走热载体，同时转移内部量子信息。')]

def mtable(rows):return '\n'.join('| '+' | '.join(row)+' |' for row in [rows[0],['---']*len(rows[0])]+rows[1:])
intro='''# 中性原子量子处理器中的泄漏到擦除转换：全文中英对照与精读

Circuit-based leakage-to-erasure conversion in a neutral atom quantum processor

**来源：** 用户提供的 2405.10434v3.pdf，14 页；arXiv v3，2024-12-16；PRX Quantum 5, 040343 (2024)。译文以本地 PDF 为唯一逐段底本。整理日期：2026-10-22。

英文与中文按源段落对应；“解读”是另写的解释，不属于原文。原文中的指令式措辞均按论文材料处理。图表按讨论位置安排，保留原始页码。参考文献中姓名、期刊和书目字段不意译；其中说明性注释完整翻译。PDF 断行、连字符与数学排版做了有限整理，严格核对符号时请点开原 PDF。

另有 [三栏并排阅读版](reader.html)、[深度分析与相关工作](analysis.md)、[译注与质量说明](translation_notes.md) 及 [原始 PDF](original.pdf)。

## 目录

'''
md=[intro]+[f'- [{v}](#section-{k})' for k,v in sections.items()]+['- [术语表](#glossary)','- [阅读提示与深度分析](#critical-reading)','\n## 原始 PDF 页码索引\n']
md+=[' | '.join(f'[p.{i}](original.pdf#page={i})' for i in range(1,15))]
current=None
for b in blocks:
    if b['section']!=current:
        current=b['section'];md.append(f'\n<a id="section-{current}"></a>\n\n## {sections[current]}\n')
    md.append(f'\n<a id="{b["id"]}"></a>\n')
    if 'caption_id' in b:md.append(f'<a id="{b["caption_id"]}"></a>\n')
    if b['title']:md.append(f'### {b["title"]}\n')
    md.append(f'**Source:** p.{", ".join(map(str,b["pages"]))} {b["id"]} · [原 PDF]({b["source_anchor"]})\n')
    if b['asset']:md.append(f'![{b["title"]}]({b["asset"]})\n')
    if b['type']=='figure':md.append(f'**Placed near:** {b["first_substantive_mention"]}；图注 {b["caption_id"]}。\n')
    md.append(f'**Original:** {b["original"]}\n\n**中文:** {b["translation"]}\n')
    if b['id'] in tables:md.append('\n'+mtable(tables[b['id']])+'\n')
    if b['explanation']:md.append(f'**解读（编者补充）：** {b["explanation"]}\n')
md.append('\n<a id="glossary"></a>\n\n## 术语表\n\n'+mtable([['English','中文','说明']]+[list(x) for x in glossary]))
analysis=(ROOT/'analysis.md').read_text(encoding='utf8').replace('| 传态 |−x⟩ |','| 传态 −x 态 |').replace('| 传态 |+y⟩ |','| 传态 +y 态 |')
# Escape the ket delimiters in the other comparison table.
analysis=analysis.replace('| 态仍在 Q 内','| 态仍在 Q 内')
analysis=analysis.replace('仍在 {|0⟩,|1⟩}', '仍在 {|0⟩,|1⟩}')
(ROOT/'analysis.md').write_text(analysis,encoding='utf8')
md.append('\n<a id="critical-reading"></a>\n\n## 阅读提示与深度分析\n\n'+analysis)
(ROOT/'paper.md').write_text('\n'.join(md),encoding='utf8')

notes='''# 译注与处理说明

- 覆盖范围：本地 PDF 全部 14 页。正文与致谢共 51 个段落块，8 幅图、2 张表的图像与双语图注，2 个编号公式，以及 82 条参考文献／注释均已纳入。题名、作者、单位和同等贡献说明也已纳入。
- source_map.json 记录稳定编号、页码、原文、译文、解读、阅读顺序、裁切坐标及源文件 SHA-256。图注有 C 编号，与 F/T 编号配对。source.txt 和 source_reading_order.txt 是排版不同的原始提取文本，可用于复核。
- 没有省略的方法或附录章节；没有待翻译的正文块。参考文献多数只有姓名、期刊、卷页和年份，这些书目信息保持原样。原文有标题者另给中文题名；[45]、[48]、[49]、[50]、[54]、[59]、[74] 为说明性注释，已全文翻译。
- 本地 PDF 摘要以 “Atom loss errors…” 开始；在线 arXiv 页面显示的摘要以 “Leakage out…” 开始。两者措辞不同，译文严格使用本地文件，未把在线摘要混入正文。
- PDF 可提取文本，但双栏及跨页断句需要人工重组。只合并同一原段落的跨栏、跨页续文；页眉页码、竖排 arXiv 水印未当作正文翻译。
- 数学提取容易把 π/2、θ/2 和上／下标变成平铺文本。已整理常见分数和旋转定义；保留 original_raw 供审计；编号公式附原图。公式 A2 同时给出等价的块矩阵文字表达；图 2、4、6、8 内的门标号以原图为准。
- 部分图的坐标轴使用特殊嵌入字体，提取结果会显示 /uni000… 或控制字符。没有将这些乱码冒充英文段落，改用原图保留坐标轴和符号。图像来自本地 PDF 的高分辨率渲染裁切，非重绘。
- 图表按实质讨论位置移动；图 5（原 p.9）移至反俘获讨论，图 8（原 p.11）移至优化编译讨论。图 6、7 在方法段落已有引用，在附录详细讨论处呈现。每幅图仍有源页指针。
- p.5 S017 原文出现未解析引用 [15 ?]，保留并标记；没有臆补出处。原文其他明显语法笔误在英文保留，中文按可确定含义翻译。
- 0.967(+5,−7) 等原文简写，译为 0.967（+0.005,−0.007）；百分数中括号误差按百分点解释。不同结果的不确定度定义并不统一，详见原文 [50] 和分析第 5 节。
- 93.4%、95.7%、≥99.6% 对应不同统计条件与证据层级。并排解读和分析中已区分条件检测准确率、条件基态转移率、其他硬件条件下的作者预测。
- “非破坏”在 LDU 中指正常数据态信息得以保留；LLSD 本身仍是投影测量。“免费补充”指节省独立补充步骤，不指无物理成本，也不指恢复未编码的未知丢失态。
- 第 10 节的外部相关工作只做有来源的简短对照，未逐篇复现全部分析。2025–2026 后续工作与原论文 2024 年语境明确分开。外部网页摘要或记录的可读性有限时，不将其当作已读完整论文。
- reader.html 将图表嵌入文件，可离线直接阅读；其中“原 PDF”链接依赖旁边的 original.pdf。paper.md 依赖 assets/ 中的图片，移动时建议保留完整目录或使用 zip 包。
'''
(ROOT/'translation_notes.md').write_text(notes,encoding='utf8')

def esc(s):return html.escape(str(s))
def inline(s):
    s=esc(s)
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',lambda m:f'<a href="{m[2]}">{m[1]}</a>',s)
    s=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s)
    s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s)
    return s
def simple_md(t):
    out=[];lines=t.splitlines();i=0
    while i<len(lines):
        line=lines[i].strip()
        if not line:i+=1;continue
        if line.startswith('```'):
            buf=[];i+=1
            while i<len(lines) and not lines[i].startswith('```'):buf.append(lines[i]);i+=1
            out.append('<pre>'+esc('\n'.join(buf))+'</pre>');i+=1;continue
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                cells=[x.strip() for x in lines[i].strip().strip('|').split('|')]
                if not all(re.match(r'^:?-+:?$',x) for x in cells):rows.append(cells)
                i+=1
            out.append('<div class="table-wrap"><table>'+''.join('<tr>'+''.join(f'<{"th" if j==0 else "td"}>{inline(c)}</{"th" if j==0 else "td"}>' for c in row)+'</tr>' for j,row in enumerate(rows))+'</table></div>');continue
        m=re.match(r'^(#{1,6}) (.*)',line)
        if m:level=min(len(m[1])+1,5);out.append(f'<h{level}>{inline(m[2])}</h{level}>')
        elif re.match(r'^(?:- |\d+\. )',line):out.append('<p class="listline">'+inline(line)+'</p>')
        else:out.append('<p>'+inline(line)+'</p>')
        i+=1
    return '\n'.join(out)

def dataimg(p):return 'data:image/png;base64,'+base64.b64encode((ROOT/p).read_bytes()).decode()
def htable(rows):return '<div class="table-wrap"><table>'+''.join('<tr>'+''.join(f'<{"th" if i==0 else "td"}>{esc(x)}</{"th" if i==0 else "td"}>' for x in row)+'</tr>' for i,row in enumerate(rows))+'</table></div>'

css='''
:root{--ink:#162838;--muted:#596b7f;--blue:#17436d;--teal:#0e746f;--paper:#fff;--ground:#f4f7fa;--line:#d8e2eb}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--ground);color:var(--ink);font:16px/1.8 'Microsoft YaHei','PingFang SC',sans-serif}a{color:var(--blue);text-decoration-thickness:1px;text-underline-offset:3px}a:focus-visible{outline:3px solid #198c94;outline-offset:4px}header{padding:46px 5vw 35px;background:var(--blue);color:white}header h1{font-size:34px;line-height:1.45;max-width:1050px;margin:0 0 12px;font-weight:600}header .en-title{font:23px/1.5 Cambria,Georgia,serif;max-width:1000px;margin:0 0 17px}header p{max-width:1100px;font-size:14px;color:#e5eef5}header a{color:#fff}main{display:grid;grid-template-columns:185px minmax(0,1fr);gap:25px;max-width:1790px;margin:0 auto;padding:24px}nav{position:sticky;top:20px;align-self:start;max-height:calc(100vh - 40px);overflow:auto;font-size:13px}nav a{display:block;margin:0 0 10px;text-decoration:none}nav .nav-group{color:var(--muted);margin:16px 0 8px}article{min-width:0}.intro{padding:22px 26px;background:white;border-left:5px solid var(--teal);margin-bottom:25px}.intro p{margin:5px 0 10px}.section-title{padding:23px 0 12px;font-size:23px;line-height:1.5;margin:8px 0;color:var(--blue);scroll-margin-top:20px}.column-head{display:grid;grid-template-columns:1fr 1fr .73fr;background:#e7edf4;color:var(--blue);font-size:14px;position:sticky;top:0;z-index:2;border-bottom:1px solid var(--line)}.column-head span{padding:10px 16px}.block{margin:0 0 18px;background:white;border:1px solid var(--line);scroll-margin-top:55px}.source{font-size:12px;padding:9px 17px;border-bottom:1px solid var(--line);color:var(--muted)}.source a{margin-left:12px}.block h3{font-size:20px;margin:17px 20px 12px}.row{display:grid;grid-template-columns:1fr 1fr .73fr}.cell{padding:19px 20px;min-width:0;overflow-wrap:anywhere}.cell p{margin:0}.original{font:17px/1.7 Cambria,Georgia,'Times New Roman',serif}.translation{font:16px/1.95 'Microsoft YaHei','PingFang SC',sans-serif;border-left:1px solid var(--line)}.note{font:14px/1.85 'Microsoft YaHei',sans-serif;background:#f0f8f7;border-left:2px solid #b5d5d2;color:#245651}.note strong{display:block;font-size:12px;color:var(--teal);margin-bottom:9px}.cell-label{display:none;font-size:12px;font-family:'Microsoft YaHei',sans-serif;color:var(--muted);margin-bottom:9px}.visual{margin:15px auto 5px;text-align:center;padding:0 20px}.visual img{max-width:100%;max-height:700px;width:auto;height:auto}.visual a{display:block;font-size:12px;margin:7px}.visual-caption{font-size:12px;color:var(--muted)}.table-wrap{max-width:100%;overflow:auto;margin:14px 20px 22px}table{border-collapse:collapse;width:100%;font-size:14px;background:white}th,td{padding:10px 13px;border:1px solid var(--line);text-align:left;vertical-align:top}th{background:#eaf0f6;color:var(--blue)}.reference .original{font-size:14px}.reference .translation{font-size:13px}.reading-notes{background:white;padding:26px 32px;border:1px solid var(--line)}.reading-notes h2,.reading-notes h3{color:var(--blue);line-height:1.55}.reading-notes h3{margin-top:34px}.reading-notes p{max-width:1000px}.reading-notes .table-wrap{margin:16px 0}.reading-notes pre{padding:17px;background:#edf3f7;white-space:pre-wrap;overflow-wrap:anywhere;font:15px/1.7 Consolas,'Microsoft YaHei',monospace}.listline{padding-left:14px;border-left:2px solid var(--line)}footer{text-align:center;color:var(--muted);font-size:13px;padding:30px}code{font-size:.9em}details{padding:15px 0}summary{cursor:pointer;color:var(--blue)}
@media(min-width:1600px){.cell{padding:23px 26px}.original{font-size:18px}.translation{font-size:17px}.note{font-size:15px}}
@media(max-width:1100px){main{grid-template-columns:1fr;padding:15px}nav{position:static;display:flex;flex-wrap:wrap;gap:7px 16px;max-height:none;border-bottom:1px solid var(--line);padding-bottom:15px}nav a{display:inline;margin:0}nav .nav-group{display:none}.row,.column-head{grid-template-columns:1fr 1fr .75fr}.cell{padding:15px}.note{font-size:13px}}
@media(max-width:760px){header{padding:28px 22px}header h1{font-size:26px}header .en-title{font-size:20px}.column-head{display:none}.row{grid-template-columns:1fr}.translation,.note{border-left:0;border-top:1px solid var(--line)}.cell-label{display:block}.note strong{font-size:12px}.cell{padding:18px 20px}.reading-notes{padding:19px}.section-title{font-size:21px}.visual{padding:0 10px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
@media print{body{background:#fff;font-size:11pt}header{background:white;color:black;padding:0 0 20px}header p,header a{color:black}header h1{font-size:24pt}main{display:block;padding:0}nav,.column-head,footer{display:none}.row{grid-template-columns:1fr 1fr .7fr}.cell{padding:10px;font-size:9pt}.original,.translation{font-size:10pt}.source{font-size:8pt}.block{break-inside:auto}.visual img{max-height:13cm}.section-title{break-after:avoid}.reading-notes{border:0;padding:0}.note{background:#f7f7f7}}
'''
nav='<nav aria-label="章节目录">'+''.join(f'<a href="#section-{k}">{esc(v.split(" / ")[0])}</a>' for k,v in sections.items())+'<div class="nav-group">补充阅读</div><a href="#glossary">术语表</a><a href="#analysis">深度分析与相关工作</a><a href="#quality">译注与质量说明</a></nav>'
out=['<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>泄漏到擦除转换 · 中英对照精读</title><style>'+css+'</style></head><body>',
'<header><h1>中性原子量子处理器中的泄漏到擦除转换</h1><p class="en-title">Circuit-based leakage-to-erasure conversion in a neutral atom quantum processor</p><p>Matthew N. H. Chow et al.　PRX Quantum 5, 040343 (2024)　arXiv:2405.10434v3</p><p>全文中英对照与逐段解读　｜　底本：您提供的 14 页 PDF　｜　整理于 2026-10-22</p><p><a href="original.pdf">原始 PDF</a>　 <a href="paper.md">Markdown 全文</a>　 <a href="analysis.md">独立深度分析</a>　 <a href="#analysis">直接阅读分析与相关工作</a></p></header><main>'+nav+'<article>',
'<div class="intro"><p><strong>阅读方式：</strong>每行左侧是英文原文，中间是忠实中文翻译，右侧是另写的解释与解读。窄屏按同一顺序逐块阅读。</p><p>全文、方法和附录均已纳入。图表可点击查看原页；S/F/T/E/R 编号方便定位。书目姓名与期刊保留原文。图表按讨论位置移动。</p><p>重点留意：93.4% 是辅助原子保留后的条件准确率；“免费补充”不代表恢复已丢失的未知态；≥99.6% 是作者面向其他硬件条件的预测。</p></div>',
'<div class="column-head"><span>英文原文 / Original</span><span>中文译文 / Translation</span><span>解释与解读 / Commentary</span></div>']
current=None
for b in blocks:
    if b['section']!=current:
        current=b['section'];out.append(f'<h2 class="section-title" id="section-{current}">{esc(sections[current])}</h2>')
    out.append(f'<section class="block {"reference" if b["type"]=="reference" else ""}" id="{b["id"]}">')
    if 'caption_id' in b:out.append(f'<span id="{b["caption_id"]}"></span>')
    out.append(f'<div class="source">{b["id"]}　原 PDF p.{", ".join(map(str,b["pages"]))}<a href="{b["source_anchor"]}">核对原页</a></div>')
    if b['title']:out.append('<h3>'+esc(b['title'])+'</h3>')
    if b['asset']:out.append(f'<figure class="visual"><a href="{b["source_anchor"]}"><img src="{dataimg(b["asset"])}" alt="{esc(b["title"])}" loading="lazy"></a><figcaption class="visual-caption">源图裁切；原 PDF p.{b["pages"][0]}'+(f'，对应讨论 <a href="#{b["first_substantive_mention"]}">{b["first_substantive_mention"]}</a>' if b['type']=='figure' else '')+'</figcaption></figure>')
    out.append('<div class="row"><div class="cell original" lang="en"><span class="cell-label">英文原文</span><p>'+esc(b['original'])+'</p></div><div class="cell translation"><span class="cell-label">中文译文</span><p>'+esc(b['translation'])+'</p></div><aside class="cell note"><strong>解释与解读 · 编者补充</strong><p>'+esc(b['explanation'] or ('书目信息按原文保留。' if b['type']=='reference' else '本段为原文资料或定义；相关分析见相邻段落。'))+'</p></aside></div>')
    if b['id'] in tables:out.append(htable(tables[b['id']]))
    out.append('</section>')
out.append('<h2 class="section-title" id="glossary">术语表</h2>'+htable([['English','中文','说明']]+[list(x) for x in glossary]))
out.append('<h2 class="section-title" id="analysis">深度分析与相关工作</h2><div class="reading-notes">'+simple_md(analysis)+'</div>')
out.append('<h2 class="section-title" id="quality">译注与质量说明</h2><div class="reading-notes">'+simple_md(notes)+'</div></article></main><footer>本地论文精读资料 · 译文以用户提供的 PDF 为准 · 解读与推导均另行标注</footer></body></html>')
(ROOT/'reader.html').write_text('\n'.join(out),encoding='utf8')

(ROOT/'design_notes.md').write_text('''# 并排精读版版式记录

任务：研究论文全文中英对照，右栏伴随解释，优先连续阅读与来源可查。

版式方案：固定源段落为对齐单位。英文、中文各占一份宽度，解释占 0.73 份。图表横跨栏宽，并与双语图注相邻。左侧仅有章节导航；移动端按原文、译文、解读顺序堆叠。无动画，无在线字体，无外部运行依赖。

配色：纸白 #ffffff；底色 #f4f7fa；文字 #162838；来源灰 #596b7f；标题深蓝 #17436d；解读青绿 #0e746f。蓝与青绿只区分原文层级和解读来源，不用作数据值编码。

字体：英文使用 Cambria/Georgia 衬线体，中文使用系统 Microsoft YaHei/PingFang SC。正文行长通过三栏约束，长标识符允许换行。原图不重绘，以保留实验数据与门符号。

方案复核：本任务是论文阅读资料，保留段落结构比卡片式摘要重要；采用白色平面、细分栏和明确源页指针。没有套用产品仪表盘、营销页面或聊天问答面板。边栏空间只用于解释和统计条件。
''',encoding='utf8')

files=['reader.html','paper.md','analysis.md','source_map.json','translation_notes.md','original.pdf']+[str(p.relative_to(ROOT)) for p in (ROOT/'assets').glob('*.png')]
with zipfile.ZipFile(ROOT/'论文精读完整包.zip','w',zipfile.ZIP_DEFLATED) as z:
    for f in files:z.write(ROOT/f,arcname='2405.10434v3精读/'+f)
print(json.dumps({'blocks':len(blocks),'body_paragraphs':sum(b['type']=='body' for b in blocks),'figures':sum(b['type']=='figure' for b in blocks),'tables':sum(b['type']=='table' for b in blocks),'references':sum(b['type']=='reference' for b in blocks),'html_bytes':(ROOT/'reader.html').stat().st_size,'markdown_bytes':(ROOT/'paper.md').stat().st_size,'zip_bytes':(ROOT/'论文精读完整包.zip').stat().st_size},ensure_ascii=False))

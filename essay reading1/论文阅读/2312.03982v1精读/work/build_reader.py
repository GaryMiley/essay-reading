from pathlib import Path
import json,re,html,base64,hashlib,zipfile
from PIL import Image
R=Path(__file__).resolve().parent.parent
W=R/'work'
def read(n):return json.loads((W/n).read_text(encoding='utf8'))
main=read('main_blocks.json');a=read('methods_a_blocks.json');b=read('methods_b_blocks.json');refs=read('reference_blocks.json')
# Merge the shared p18 -> p19 color-code paragraph without changing its source.
assert a[-1]['id']=='A053' and b[0]['original'].startswith('code [88]')
a[-1]['original']+=' '+b[0]['original']
a[-1]['translation']='二维颜色码。二维颜色码是与表面码相似的拓扑编码[88]。这些颜色码通常呈三角形几何，由三种颜色的权重4和权重6稳定子铺砌，X_L和Z_L算符串沿编码的边界延伸。'+b[0]['translation'].split('。',1)[1]
a[-1]['pages']=[18,19]
a[-1]['explanation']='颜色码的二维三角几何支持对称的 X/Z 校验；本文的 d=3 实例与七比特 Steane 码等价。上下文中权重 4/6 是较大颜色码的一般结构，本文 d=3 仅含权重 4 校验。'
b=b[1:]
# Separate captions and put them next to the scientific discussion.
captions={x['figure']:x for x in main+b if x.get('figure')}
main=[x for x in main if not x.get('figure')]
b=[x for x in b if not x.get('figure')]
placements={'fig1':'M010','fig2':'M015','fig3':'M021','fig4':'M025','fig5':'M030','fig6':'M038'}
methods=a+b
specs={
'ed1':('System overview','Our experimental'),
'ed2':('Programmable single-qubit gates',''),
'ed3':('Midcircuit readout and feedforward',''),
'ed4':('Surface code and its implementation',''),
'ed5':('Correlated decoding in the surface code',''),
'ed6':('circuit implementation',''),
'ed7':('Physical qubit circuit implementations',''),
'ed8':('Simulation of bitstring probabilities',''),
'ed9':('Two-copy measurements',''),
}
for f,(section,starts) in specs.items():
    candidates=[x for x in methods if x['type']=='paragraph' and section.lower() in x['section'].lower() and (not starts or x['original'].startswith(starts))]
    if not candidates:
        candidates=[x for x in methods if x['type']=='paragraph' and (f'ED Fig. {int(f[2:])}' in x['original'] or f'Extended Data Fig. {int(f[2:])}' in x['original'])]
    assert candidates,(f,section)
    placements[f]=candidates[0]['id']
blocks=[]
for x in main+refs+methods:
    blocks.append(x)
    for f,origin in placements.items():
        if x['id']==origin:
            cap=captions[f];cap['placed_near_original_id']=origin;blocks.append(cap)
assert len(captions)==15 and all(v in [x['id'] for x in blocks] for v in placements.values())
orig_to_new={};s=0;f=0
for x in blocks:
    oid=x['id'];x['upstream_id']=oid
    if x['type']=='reference':nid=oid
    elif x['type']=='caption':f+=1;nid=f'F{f:03}';x['caption_id']=f'C{f:03}';x['asset']='assets/'+x['figure']+'.png'
    else:s+=1;nid=f'S{s:03}'
    orig_to_new[oid]=nid;x['id']=nid
    x['source_anchor']='p.'+','.join(map(str,x['pages']))+' '+nid
    x['confidence']='high; PDF text layer, paragraph reflow and visual equation checks'
for x in blocks:
    if x.get('placed_near_original_id'):x['placed_near']=orig_to_new[x['placed_near_original_id']]
    x['explanation']=re.sub(r'^解读[（(]非作者原文[）)][:：]\s*','',x['explanation'])
    x['original']=x['original'].replace('￾','')
    x['translation']=x['translation'].replace('二维码','二维量子纠错码').replace('色码','颜色码')
    x['translation']=x['translation'].replace('颜颜色码','颜色码')
    x['explanation']=x['explanation'].replace('色码','颜色码').replace('颜颜色码','颜色码')
sections=[];section='论文信息 / Paper information'
for x in blocks:
    if x.get('figure'):x['display_section']=section;continue
    if x['type']=='reference':section='参考文献 / References'
    elif x['upstream_id']=='M005':section='摘要 / Abstract'
    elif x['upstream_id']=='M006':section='引言 / Introduction'
    elif x['type']=='heading':section=x['translation']+' / '+x['original']
    elif x['upstream_id'].startswith(('A','B')) and x['section'] not in ['Methods']:
        # Inner method subheadings retained as part of paragraph; navigation follows explicit headings.
        if x['section'] in ['Data Availability','Acknowledgements','Author contributions','Competing interests','Correspondence']:
            section=x['section']
    x['display_section']=section
    if section not in sections:sections.append(section)
secids={v:f'sec-{i+1}' for i,v in enumerate(sections)}
caption_records=[dict(id=x['caption_id'],object_id=x['id'],pages=x['pages'],original=x['original'],translation=x['translation']) for x in blocks if x.get('caption_id')]
manifest=read('crop_manifest.json')
for x in blocks:
    if x.get('figure'):x['crop']=manifest[x['figure']]
metadata=dict(title='Logical quantum processor based on reconfigurable atom arrays',title_zh='基于可重构原子阵列的逻辑量子处理器',arxiv='2312.03982v1',source='original.pdf',source_sha256=hashlib.sha256((R/'original.pdf').read_bytes()).hexdigest(),pages=32,created='2026-10-23',scope='Full supplied PDF: main text, references, Methods, back matter, Extended Data captions',coverage={'aligned_blocks':len(blocks),'substantive_and_metadata_blocks':s,'references':111,'figures':15,'captions':15})
(R/'source_map.json').write_text(json.dumps(dict(metadata=metadata,blocks=blocks,captions=caption_records),ensure_ascii=False,indent=2),encoding='utf8')
terms='''| English | 中文 | 阅读提示 |
|---|---|---|
| logical / physical qubit | 逻辑 / 物理量子比特 | 编码自由度 / 实际原子两能级 |
| transversal gate | 横向门 | 对应物理比特分开作用，控制块内故障传播 |
| syndrome / detector | 综合征 / 探测器 | 校验信息 / 对已知或先前校验的异常判定 |
| correlated decoding | 关联解码 | 利用跨块门产生的错误传播相关性 |
| error detection / correction | 错误检测 / 纠错 | 判出并可丢弃 / 推断并校正或更新纠正帧 |
| postselection / accepted fraction | 后选择 / 保留率 | 条件质量必须与样本成本合看 |
| fault-tolerant / non-fault-tolerant | 容错 / 非容错 | 取决于故障传播与整个制备、测量协议 |
| surface code / color code | 表面码 / 颜色码 | 本文用于不同逻辑任务 |
| code distance | 码距 | 最小非平凡逻辑算符的权重 |
| feedforward | 前馈 | 根据测量结果控制后续操作 |
| cross-entropy benchmarking (XEB) | 交叉熵基准测试 | 本文采用按理想值归一化的线性分数 |
| IQP | 瞬时量子多项式时间电路 | 此处指特定对易采样电路类 |
| scrambling | 信息扰乱 | 信息扩展到非局域多体关联 |
| two-copy / Bell measurement | 双副本 / Bell 测量 | 共同测量相同态的两份副本 |
| second Rényi entropy | 二阶 Rényi 熵 | −log₂ Tr(ρ_A²) |
| additive Bell magic | 加性 Bell 魔性 | 非 Clifford 资源度量 |
| AOD / SLM / FPGA | 声光偏转器 / 空间光调制器 / 现场可编程门阵列 | 搬运与控制 / 静态光镊 / 实时处理 |
| SPAM | 态制备与测量 | 与门保真度分开评价 |
| erasure / atom loss | 擦除 / 原子丢失 | 已知错误位置 / 原子缺失 |
| break-even | 达到物理基准的收支平衡 | 本文需说明具体态和筛选口径 |'''
intro='''# 基于可重构原子阵列的逻辑量子处理器

**Logical quantum processor based on reconfigurable atom arrays** · Bluvstein et al. · arXiv:2312.03982v1

本阅读版完整处理用户提供的 32 页 PDF：正文、Methods、作者信息、111 条参考文献及 15 幅图的图注。英文原文和中文逐段对应；旁注与文末分析属于独立解读。数学上下标采用 Unicode/线性数学或 TeX 记法，精确排版可核对源页。

推荐打开 [三栏阅读版](reader.html)，另有 [详细分析与相关工作](analysis.md)、[翻译说明](translation_notes.md) 和 [源 PDF](original.pdf)。

## 章节目录
'''
md=[intro]+[f'- [{sec}](#{secids[sec]})' for sec in sections]
md+=['- [术语表](#terminology)','- [详细分析与相关工作](#critical-notes)','\n## 页码索引\n']
page_targets={p:next(x['id'] for x in blocks if p in x['pages']) for p in range(1,33)}
md.append(' · '.join(f'[p.{p}](#{target})' for p,target in page_targets.items()))
last=None
for x in blocks:
    if x['display_section']!=last:
        last=x['display_section'];md.append(f'\n<a id="{secids[last]}"></a>\n\n## {last}\n')
    md.append(f'\n<a id="{x["id"]}"></a>\n')
    md.append(f'**Source:** {x["source_anchor"]} · [核对 PDF](original.pdf#page={x["pages"][0]})\n')
    if x.get('asset'):
        md.append(f'<a id="{x["caption_id"]}"></a>\n\n**Placed near:** [{x["placed_near"]}](#{x["placed_near"]})\n\n![{x["figure"]}]({x["asset"]})\n')
    md.append('**Original:** '+x['original']+'\n')
    md.append('**中文:** '+x['translation']+'\n')
    if x['type']!='reference':md.append('**解读（非原文）:** '+x['explanation']+'\n')
    md.append('\n---\n')
analysis=(R/'analysis.md').read_text(encoding='utf8')
md+=['\n<a id="terminology"></a>\n\n## 术语表\n\n'+terms,'\n<a id="critical-notes"></a>\n\n'+analysis]
(R/'paper.md').write_text('\n'.join(md),encoding='utf8')
def esc(s):return html.escape(s,quote=True)
def inline(s):
    s=esc(s)
    s=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',r'<a href="\2">\1</a>',s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
    s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s)
    return s
def mdhtml(s):
    out=[];p=[];tab=[];li=[]
    def fp():
        if p:out.append('<p>'+inline(' '.join(p))+'</p>');p.clear()
    def ft():
        if tab:
            out.append('<div class="table-scroll"><table>')
            for i,row in enumerate(tab):
                if re.match(r'^\|[\s:|\-]+\|$',row):continue
                tag='th' if i==0 else 'td'
                out.append('<tr>'+''.join(f'<{tag}>'+inline(v.strip())+f'</{tag}>' for v in row.strip('|').split('|'))+'</tr>')
            out.append('</table></div>');tab.clear()
    def fl():
        if li:out.append('<ol>'+''.join('<li>'+inline(x)+'</li>' for x in li)+'</ol>');li.clear()
    for line in s.splitlines():
        if line.startswith('|'):fp();fl();tab.append(line);continue
        ft()
        m=re.match(r'^\d+\. (.*)',line)
        if m:fp();li.append(m[1]);continue
        fl()
        m=re.match(r'^(#{1,6})\s+(.+)',line)
        if m:fp();n=min(5,len(m[1])+1);out.append(f'<h{n}>'+inline(m[2])+f'</h{n}>');continue
        if not line.strip():fp();continue
        p.append(line)
    fp();ft();fl();return '\n'.join(out)
css=(W/'reader.css').read_text(encoding='utf8')
out=['<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>可重构原子阵列逻辑处理器 · 中英对照精读</title><style>'+css+'</style></head><body>']
out.append('''<header><h1>基于可重构原子阵列的逻辑量子处理器</h1><div class="subtitle">Logical quantum processor based on reconfigurable atom arrays</div><p class="lede">英文原文、中文翻译与逐段解释并排阅读。覆盖 32 页全文和 Methods，保留 6 幅主图、9 幅扩展数据图，附关键结果辨析与 9 项相关工作比较。</p><p class="meta">Bluvstein et al. · arXiv:2312.03982v1 · 2023-12-07 · 阅读版 2026-10-23</p><p class="meta">侧栏解读均为独立注释。先看图 1–6，再核对码距、关联解码、后选择保留率和 XEB 的指标口径。</p><div class="actions"><a href="#'''+secids['摘要 / Abstract']+'''">开始读摘要</a><a href="#critical-notes">详细分析与相关工作</a><a href="original.pdf">源 PDF</a><a href="paper.md">Markdown 全文</a><a href="translation_notes.md">翻译说明</a></div></header><div class="layout"><nav aria-label="章节目录"><strong>阅读目录</strong>''')
for sec in sections:out.append(f'<a href="#{secids[sec]}">{esc(sec.split(" / ")[0])}</a>')
out.append('<div class="group">辅助阅读</div><a href="#terminology">中英文术语</a><a href="#critical-notes">详细分析 · 相关工作</a><a href="#page-index">按原文页码定位</a></nav><main><div class="col-head"><span>英文原文</span><span>中文翻译</span><span>解释与解读（非原文）</span></div><div id="page-index" class="pageindex">')
for p,t in page_targets.items():out.append(f'<a href="#{t}">p.{p}</a>')
out.append('</div>');last=None
for x in blocks:
    if x['display_section']!=last:
        if last is not None:out.append('</section>')
        last=x['display_section'];out.append(f'<section><h2 class="section-title" id="{secids[last]}">{esc(last)}</h2>')
    out.append(f'<article class="block {"reference" if x["type"]=="reference" else ""}" id="{x["id"]}"><div class="source"><a href="#{x["id"]}">{esc(x["source_anchor"])}</a><a href="original.pdf#page={x["pages"][0]}">核对原 PDF</a></div>')
    if x.get('asset'):
        uri='data:image/png;base64,'+base64.b64encode((R/x['asset']).read_bytes()).decode()
        iw,ih=Image.open(R/x['asset']).size
        out.append(f'<figure class="figure" id="{x["caption_id"]}"><img src="{uri}" alt="{x["figure"]}" width="{iw}" height="{ih}"><figcaption class="figsource">{x["caption_id"]} · 原 PDF p.{x["pages"][0]} · 放置于 <a href="#{x["placed_near"]}">{x["placed_near"]}</a> 的讨论旁</figcaption></figure>')
    out.append('<div class="columns"><div class="cell en" lang="en">'+esc(x['original'])+'</div><div class="cell zh">'+esc(x['translation'])+'</div><aside class="cell note"><small>解读（非作者原文）</small>'+esc(x['explanation'])+'</aside></div></article>')
out.append('</section><section class="analysis" id="terminology"><h2>中英文术语</h2>'+mdhtml(terms)+'</section><section class="analysis" id="critical-notes">'+mdhtml(analysis)+'</section></main></div><footer>依据用户提供 PDF 制作。英文断行、数学上下标等已规范整理；公式疑点与来源限制见翻译说明。图片已内嵌，可离线阅读。外部文献链接需联网。</footer></body></html>')
(R/'reader.html').write_text('\n'.join(out),encoding='utf8')
print(json.dumps(metadata['coverage'],ensure_ascii=False));print('MD bytes', (R/'paper.md').stat().st_size,'HTML bytes',(R/'reader.html').stat().st_size)

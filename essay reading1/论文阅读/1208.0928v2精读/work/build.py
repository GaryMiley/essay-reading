from pathlib import Path
import json,re,hashlib,collections
import pypdfium2 as pdfium
from PIL import Image,ImageOps
R=Path(r'D:/论文阅读/1208.0928v2精读');W=R/'work'
base=json.loads((W/'blocks_base.json').read_text(encoding='utf8'));geo=json.loads((W/'blocks_geometry.json').read_text(encoding='utf8'));G={b['id']:b for b in geo};B={b['id']:b for b in base}
assert [(x['id'],x['original']) for x in base]==[(x['id'],x['original']) for x in geo]
# Recover the two final lines of the full-width Fig.27 caption, below normal text margins.
extra='the array, aligning the measure qubits in the patch with those in the larger array. The dashed box shows the location of the patch prior to these swaps. This sequence continues in Fig. 28.'
B['S0533']['original']+=' '+extra
B['S0533']['bbox'][3]=775
pdoc=pdfium.PdfDocument(R/'original.pdf');tp=pdoc[32].get_textpage();txt=tp.get_text_range();pos=0;extra_chars=[]
for ln in txt.splitlines(keepends=True):
 ix=[pos+j for j,c in enumerate(ln) if not c.isspace()];pos+=len(ln)
 if ix and 792-tp.get_charbox(ix[0])[3]>748:extra_chars += [[txt[j],list(tp.get_charbox(j))] for j in ix]
G['S0533']['lines'].append({'chars':extra_chars})
raw=[]
for a,z in [('01','18'),('19','36'),('37','54')]:raw+=json.loads((W/f'translations_{a}_{z}.json').read_text(encoding='utf8'))
used=[s for t in raw for s in t['source_ids']];assert collections.Counter(used)==collections.Counter(B.keys())
visuals=json.loads((W/'visuals.json').read_text(encoding='utf8'))
for v in visuals:
 if v['id']=='T006':v['bbox']=[52,51,313,136]
 if v['id']=='T007':v['bbox']=[52,518,302,652]
(W/'visuals.json').write_text(json.dumps(visuals,indent=2),encoding='utf8')
# Translations stay faithful; clarify the unverified noise-budget inference after audit.
for t in raw:
 if 'S0866' in t['source_ids']:
  t['explanation']='代入文中错误位置计数，d₂=34给120d₂P_L2≈1.224×10⁻¹⁵；d₁=17给1800d₁P_L1≈3.06×10⁻⁶，后者立方乘35约10⁻¹⁵。但正文式(11)的全噪声拟合在p=10⁻³、d=34时给P_L≈4.24×10⁻¹⁵，不能复现附录所引3×10⁻¹⁹；原文未充分交代这些估算间的模型口径。这里不能把更小的数值当成已由全文统一模型验证。注入误差、蒸馏逻辑故障和总失败率必须联合预算。'
 if 'S0874' in t['source_ids']:
  t['explanation']+=' 另：正文式(11)在p=10⁻⁴、d=8时给P_L≈2.84×10⁻⁹，而本段引用约3×10⁻¹⁵，属于原文不能直接复现的数值口径差异。'

def roman(n):
 out=''
 for a,b in [(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]:
  while n>=a:out+=b;n-=a
 return out
V={v['id']:v for v in visuals};blocks=[]
for t in raw:
 ids=t['source_ids'];bs=[B[s] for s in ids];pages=sorted(set(b['page'] for b in bs));assert len(pages)==1
 b=dict(id=ids[0],source_ids=ids,page=pages[0],type=t['type'],original=' '.join(x['original'] for x in bs),translation=t['translation'],explanation=t['explanation'],reading_order=len(blocks)+1,source_bboxes=[x['bbox'] for x in bs],confidence='high for prose; source raster authoritative for equations; author inconsistencies noted separately')
 assert b['translation'].strip() and b['explanation'].strip()
 m=re.search(r'\bFIG\.\s*(\d+)\.',b['original'])
 mt=re.search(r'\bTABLE\s+([IVX]+)\.',b['original'])
 if b['type']=='caption':
  vid=f'F{int(m[1]):03}' if m else next((f'T{i:03}' for i in range(1,8) if mt and roman(i)==mt[1]),None)
  assert vid,(b['id'],b['original'][:90]);b['visual_id']=vid;v=V[vid];v['caption_id']='C'+str(len([x for x in blocks if x['type']=='caption'])+1).zfill(3);v['caption_block']=b['id'];b['caption_id']=v['caption_id']
 blocks.append(b)
assert len([b for b in blocks if b['type']=='caption'])==42
# Exact source snippets reconstruct column continuations from character geometry, excluding diagram interiors.
for pi in range(1,55):
 page_image=pdoc[pi-1].render(scale=2.4).to_pil().convert('RGB')
 for b in (b for b in blocks if b['page']==pi):
  if b['type'] in ['reference','heading','metadata']:b['source_images']=[];continue
  chars=[ch for sid in b['source_ids'] for ln in G[sid]['lines'] for ch in ln['chars']]
  filtered=[]
  for ch,box in chars:
   x=(box[0]+box[2])/2;y=792-(box[1]+box[3])/2
   if not any(v['page']==pi and v['bbox'][0]-1<=x<=v['bbox'][2]+1 and v['bbox'][1]-1<=y<=v['bbox'][3]+1 for v in visuals):filtered.append((ch,[box[0],792-box[3],box[2],792-box[1]]))
  if not filtered:b['source_images']=[];continue
  full=(b['type']=='caption' and b['original'].startswith(('FIG. 19.','FIG. 20.','FIG. 21.','FIG. 22.','FIG. 24.','FIG. 27.','FIG. 28.')))
  bins=[filtered] if full else [[c for c in filtered if (c[1][0]+c[1][2])/2<309],[c for c in filtered if (c[1][0]+c[1][2])/2>=309]]
  crops=[]
  for cs in bins:
   if not cs:continue
   cs=sorted(cs,key=lambda c:c[1][1]);clusters=[]
   for c in cs:
    if not clusters or c[1][1]>max(x[1][3] for x in clusters[-1])+25:clusters.append([c])
    else:clusters[-1].append(c)
   for cl in clusters:
    # Exclude isolated extracted diagram-label fragments with no readable prose.
    if len(cl)<2:continue
    bb=[max(0,min(c[1][0] for c in cl)-2),max(0,min(c[1][1] for c in cl)-2),min(612,max(c[1][2] for c in cl)+2),min(792,max(c[1][3] for c in cl)+2)]
    im=page_image.crop(tuple(round(x*2.4) for x in bb));asset=f"assets/source_{b['id']}_{len(crops)+1}.png";im.save(R/asset);crops.append({'asset':asset,'bbox':bb,'width':im.width,'height':im.height})
  b['source_images']=crops
# Move visual+caption to the first substantive preceding mention, preserving a source-page backlink.
for v in visuals:
 n=int(v['id'][1:]);cap=next(b for b in blocks if b.get('visual_id')==v['id']);cand=[]
 pattern=(rf'\bFigs?\.\s*{n}(?!\d)' if v['id'][0]=='F' else rf'\bTable\s+{roman(n)}\b')
 for b in blocks:
  if b['reading_order']>=cap['reading_order']:break
  if b['type']=='body' and re.search(pattern,b['original'],re.I):cand.append(b)
 target=cand[0] if cand else None
 v['placed_after']=target['id'] if target else None;v['first_substantive_mention']=target['id'] if target else cap['id'];v['source_page']=v['page'];v['confidence']='tight PDF crop; all 42 visuals visually audited'
 cap['placed_after']=v['placed_after']
metadata={'title':'Surface codes: Towards practical large-scale quantum computation','title_zh':'表面码：迈向实用的大规模量子计算','authors':'Austin G. Fowler; Matteo Mariantoni; John M. Martinis; Andrew N. Cleland','arxiv':'1208.0928v2','journal':'Physical Review A 86, 032324 (2012)','doi':'10.1103/PhysRevA.86.032324','pdf_printed_date':'2012-10-26','arxiv_v2_submission_date':'2012-10-27','prepared_date':'2026-10-27','page_count':54,'figure_count':35,'table_count':7,'original_reference_count':66,'related_work_count':13,'reading_block_count':len(blocks),'source_block_count':len(base),'status':'complete_with_author_inconsistency_notes','source_sha256':hashlib.sha256((R/'original.pdf').read_bytes()).hexdigest(),'translation_characters':sum(len(b['translation']) for b in blocks),'explanation_characters':sum(len(b['explanation']) for b in blocks)}
(R/'source_map.json').write_text(json.dumps({'metadata':metadata,'blocks':blocks,'visuals':visuals,'source_blocks':base},ensure_ascii=False,indent=2),encoding='utf8')
terms='''| English / symbol | 中文 | 本文中的含义 |
|---|---|---|
| physical / logical qubit | 物理／逻辑量子比特 | 真实两能级系统／编码自由度 |
| data / measure qubit | 数据／测量量子比特 | 保存编码信息／辅助提取奇偶征兆 |
| stabilizer | 稳定子 | 彼此对易的Pauli乘积校验 |
| syndrome / detection event | 征兆／检测事件 | 校验结果／相邻轮结果的非预期变化 |
| quiescent state | 静止态 | 本文指稳定子测量确定的共同本征态，非硬件能量基态 |
| code distance d | 码距 | 最小非平凡逻辑Pauli串的权重 |
| threshold p_th | 错误门限 | 固定模型与译码下，增大码距开始改善逻辑性能的临界点 |
| p / P_L | 物理／逻辑错误概率 | 本文常按每电路步骤／每表面码周期计 |
| MWPM | 最小权完美匹配 | 为时空检测事件寻找较可能的错误链 |
| Pauli frame | Pauli帧 | 用经典记录追踪已知纠正，而不立即施加物理脉冲 |
| byproduct operator | 副产物算符 | 随机测量结果对应的已知逻辑纠正标签 |
| X-cut / Z-cut | X切割／Z切割逻辑比特 | 通过停用对应类型稳定子形成的孔洞编码 |
| braid / code deformation | 编织／码形变 | 改变孔洞路径或校验区域以实现逻辑变换 |
| lattice surgery | 晶格手术 | 后续比较工作中的码片合并与分裂操作 |
| Clifford / non-Clifford | Clifford／非Clifford | 将Pauli群映回自身的门／超出该门群的资源 |
| state injection / distillation | 态注入／态蒸馏 | 把目标态引入编码／消耗多份低纯度态生成高纯度态 |
| |Y_L⟩ / |A_L⟩ | Y辅助态／A辅助态 | 相位π/2的稳定子态／相位π/4的非Clifford资源态 |
| g,e / 0,1 | 基态、激发态／计算基 | 原文采用g,e；解读常以0,1说明对应关系 |
| Y=ZX | 本文的实矩阵Y | 原文与−iσ_y的等式有符号疑点，详见解读 |
'''
(R/'terminology.md').write_text(terms,encoding='utf8')
notes='''# 翻译、版式与校核说明

底本为用户提供的1208.0928v2.pdf；原文件完整复制为original.pdf。正文、脚注、附录A–M、图表注和原书目均覆盖。论文印刷日期2012-10-26与arXiv v2提交日期2012-10-27分别记录，不将其混淆。

## 结构与完整性

- 原PDF54页；35幅图、7张表、66条编号参考文献。
- 943个自动源片段全部各映射一次到542个人工合并译段；source_map.json保存源ID、页码、原文、译文、解读、截图坐标和映射。
- 图27图注在p33底部超出普通正文区域的末两行已从原页补全；独立过滤审计未发现其他实质正文漏句。
- 图表完整保留为原稿裁图；表格符号和数值以这些裁图为准。表头含义在配套解读中解释，不伪造重新排版的数值表。
- 67个reference类型阅读段承载66条编号书目及跨页续文；原文没有题名的书目不凭空补造题名。

## 数学与译文

英文默认提供原版段落截图，保留公式上下标、矩阵、括号和图注排版；可展开自动提取的英文用于复制和检索。自动提取文本中的帽号、上下标、尖括号、断词等可能不理想，截图与original.pdf是核对数学排印的依据。跨栏续段的原文截图可能分为两张。

中文逐段翻译全部可提取的实质文字。较长公式链以公式编号和必要的规范表达对应，原公式全貌同时保留在左侧原版截图中；不把补充推导冒充作者原话。中文中的“接上页”提示只用于定位跨页续句。原图内符号由图像保存，不把每个电路端口标签重复写成正文。

已核对并在解读中注明原文自身的Y定义符号、CNOT分支符号、个别稳定子指标、副产物读出规则、式L5归一化、蒸馏成功/失败率，以及附录M与正文经验式间的数值口径疑点。详见analysis.md和逐段解读。忠实译文保留作者表达；已知问题不被静默修成新原文。

## 文献与功能

13项相关工作使用arXiv作者稿或出版社原始论文核验；它们是精选阅读路线，不是完整的2026年前沿综述。后续实验、资源预测、不同连接结构的存储码分别说明比较边界。

reader.html可离线使用，含三栏并排、章节/页码导航、全文检索、英文显示切换、图表索引、深度分析和术语表。窄屏按段堆叠。字体与数学排版库在vendor/中；请保留整个文件夹或解压ZIP后打开reader.html。

## 已知局限

这是科研辅助译读稿，未经原作者审校。原文本身的近似模型、历史性能判断与数值疑点会影响复算；尤其“十亿物理比特”不是当前硬件能力或现代算法的下界。关键计算请依据原图公式并统一噪声、译码、时序与总失败预算。
'''
(R/'translation_notes.md').write_text(notes,encoding='utf8')
# Primary Markdown reader.
md=['---','title: "表面码：迈向实用的大规模量子计算"','source: "arXiv:1208.0928v2"','pages: 54','prepared: 2026-10-27','---','\n# 表面码：迈向实用的大规模量子计算','\n*Surface codes: Towards practical large-scale quantum computation*','\nFowler · Mariantoni · Martinis · Cleland，2012。全文逐段英中对照，配套解读均为阅读者补充。','\n[三栏阅读版](reader.html) · [原PDF](original.pdf) · [详细分析](analysis.md) · [13项相关工作](related_work.md) · [校核说明](translation_notes.md)','\n## 页码索引\n',' · '.join(f'[p.{p}](#P{p:02})' for p in range(1,55))]
byid={b['id']:b for b in blocks};placed=set()
def add_block(b):
 out=[f'\n<a id="{sid}"></a>' for sid in b['source_ids']]
 if b.get('caption_id'):out.append(f'<a id="{b["caption_id"]}"></a>')
 out.append(f'\n**Source:** p.{b["page"]} {", ".join(b["source_ids"])} · [原页](original.pdf#page={b["page"]})')
 if b.get('visual_id'):
  v=V[b['visual_id']];out += [f'\n<a id="{v["id"]}"></a>',f'\n![{v["id"]}](assets/{v["id"]}.png)',f'\n**Placed near:** {v["first_substantive_mention"]}; source p.{v["page"]}']
 out += [f'\n**Original:** {b["original"]}',f'\n**中文:** {b["translation"]}',f'\n**解读（阅读者补充）:** {b["explanation"]}']
 if b.get('source_images'):
  out+=['\n<details><summary>原版段落与公式截图</summary>\n']+[f'![{b["id"]} 原文]({a["asset"]})' for a in b['source_images']]+['\n</details>']
 return '\n'.join(out)
for p in range(1,55):
 md+= [f'\n<a id="P{p:02}"></a>\n## 原PDF第{p}页\n']
 for b in [b for b in blocks if b['page']==p]:
  if b['type']=='caption' and b.get('placed_after'):
   md.append(f'\n图表说明 {b.get("visual_id")} 已放在首次实质讨论处：[跳到图表](#{b.get("visual_id")})。')
   continue
  if b['id'] not in placed:md.append(add_block(b));placed.add(b['id'])
  for v in visuals:
   if v['placed_after']==b['id']:
    cap=byid[v['caption_block']];md.append(add_block(cap));placed.add(cap['id'])
assert len(placed)==len(blocks),(len(placed),len(blocks))
md+=['\n## 中英文术语\n',terms,'\n## 阅读提示\n','正文之后的[详细解读](analysis.md)系统讨论稳定子秩、时空译码、码距标度、Pauli帧、孔洞移动、编织CNOT、辅助态蒸馏与资源预算。[相关工作](related_work.md)给出13项可核验来源。原文疑点见[校核说明](translation_notes.md)。']
(R/'paper.md').write_text('\n'.join(md),encoding='utf8')
(W/'reader_data.json').write_text(json.dumps({'metadata':metadata,'blocks':blocks,'visuals':visuals,'analysis':(R/'analysis.md').read_text(encoding='utf8'),'related':(R/'related_work.md').read_text(encoding='utf8'),'terms':terms,'notes':notes},ensure_ascii=False),encoding='utf8')
print(json.dumps(metadata,ensure_ascii=False))


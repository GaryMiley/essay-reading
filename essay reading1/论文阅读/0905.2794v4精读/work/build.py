from pathlib import Path
import json,re,runpy,hashlib,shutil
R=Path(__file__).resolve().parent.parent
entries=runpy.run_path(str(R/'work/content.py'))['entries']
pages=json.loads((R/'work/body_pages.json').read_text(encoding='utf-8'))
pages[37]=pages[37].split('REFERENCES')[0].strip()
visuals=json.loads((R/'work/visuals.json').read_text(encoding='utf-8'))
vc=runpy.run_path(str(R/'work/visual_content.py'))['visual_content']
titles=runpy.run_path(str(R/'work/reference_titles.py'))['titles']
raw_pages=json.loads((R/'work/pages.json').read_text(encoding='utf-8'))
def clean(s):
    for old,new in {'ﬁ':'fi','ﬂ':'fl','ﬀ':'ff','ﬃ':'ffi','ﬄ':'ffl'}.items():s=s.replace(old,new)
    return re.sub(r'\s+',' ',re.sub(r'([A-Za-z])-\s*\n\s*([a-z])',r'\1\2',s)).strip()
blocks=[]; section='摘要 Abstract'
for page in range(1,39):
    es=[e for e in entries if e['page']==page]; t=pages[page-1]
    starts=[];cursor=0
    for e in es:
        at=t.index(e['start'],cursor);starts.append(at);cursor=at+len(e['start'])
    if es: assert starts[0]==0,(page,t[:starts[0]])
    elif t:raise ValueError(('untranslated page',page,t[:100]))
    for j,e in enumerate(es):
        if e['section']:section=e['section']
        b=dict(id=f'S{len(blocks)+1:03}',type='body',page=page,section=section,
               original=t[starts[j]:starts[j+1] if j+1<len(starts) else len(t)].strip(),
               translation=e['translation'],explanation=e['explanation'],
               source_text_start=starts[j],source_text_end=starts[j+1] if j+1<len(starts) else len(t),
               confidence='high for prose; PDF text extraction does not preserve mathematical layout; see original-page image',
               original_page_asset=f'assets/pages/p{page:02}.jpg')
        assert b['original'] and b['translation']
        blocks.append(b)
def find_block(page,start):
    e=next(x for x in entries if x['page']==page and x['start']==start)
    return blocks[entries.index(e)]
for v in visuals:
    title,zh,note,near_page,near_start=vc[v['id']]
    v.update(title=v['id'].replace('F','图 ').replace('T','表 ')+' · '+title,
             original=clean(v.pop('caption')),translation=zh,explanation=note,
             placed_after=find_block(near_page,near_start)['id'],caption_id='C'+v['id'][1:] if v['id'][0]=='F' else 'CT'+v['id'][1:])
    # Caption positions were read from the PDF, but graphic labels may share the text baseline.
    v['original']=re.sub(r'^.*?(?=FIG\.|TABLE)','',v['original'])
    if v['id']=='F011':
        v['original']='FIG. 11 Illustration explaining the concept of concatenation with the [[7, 1, 3]] code. 49 physical qubits are first encoded into seven level-1 logical qubits (seven blocks of seven qubits). These seven logical qubits are then encoded into a level-2 logical qubit. This level-2 qubit can correct unto a maximum of (3²−1)/2 = 4 errors on the 49 physical qubits forming the encoded block.'
    if v['id']=='F017':
        v['original']='FIG. 17 Circuit required to prepare the [[7, 1, 3]] logical |0⟩ state fault-tolerantly. Each of the X stabilizers are sequentially measured using the circuit in Fig. 16. To maintain fault-tolerance, each stabilizer is measured 2-3 times with a majority vote taken.'
    if v['id']=='F021':v['original']=v['original'].split('error correction.')[0]+'error correction.'
    if v['id']=='F023':v['original']=v['original'].split('each surface plaquette.')[0]+'each surface plaquette.'
    if v['id']=='T009':v['original']=v['original'].split('on the codespace.')[0]+'on the codespace.'
    v['type']='figure' if v['id'].startswith('F') else 'table'
    v['confidence']='manual tight PDF crop, visually inspected; caption is selectable text'
refs=json.loads((R/'work/references.json').read_text(encoding='utf-8'))
for i,b in enumerate(refs):
    assert b['key'] in titles,b['key']
    b.update(id=f'R{i+1:03}',number=b['key'],type='reference',original=clean(b['original']),translation=titles[b['key']],
             page=next(j+1 for j,p in enumerate(raw_pages) if '['+b['key']+']' in p))
metadata=dict(title='Quantum Error Correction for Beginners',title_zh='量子纠错入门：中英文全文对照与精读',
              authors='Simon J. Devitt · William J. Munro · Kae Nemoto（按本地PDF顺序）',
              affiliation='National Institute of Informatics, Tokyo · NTT Basic Research Laboratories, Atsugi, Japan',
              affiliation_zh='日本国立信息学研究所（东京）· NTT基础研究实验室（厚木）',
              arxiv='0905.2794v4',journal='Reports on Progress in Physics 76, 076001 (2013)',
              doi='10.1088/0034-4885/76/7/076001',version_date='2013-06-21 (arXiv metadata)',
              local_printed_date='2024-11-26',page_count=41,body_block_count=len(blocks),figure_count=24,table_count=9,
              reference_count=len(refs),prepared_date='2026-10-26',source_pdf='original.pdf',
              source_sha256=hashlib.sha256((R/'original.pdf').read_bytes()).hexdigest(),
              status='complete reading companion; see translation_notes.md for equation extraction and source-version discrepancies')
ordered=[]
for b in blocks:
    b['nearby_figures']=[v['id'] for v in visuals if v['placed_after']==b['id']]
    b['reading_order']=len(ordered)+1;ordered.append(b)
    for v in visuals:
        if v['placed_after']==b['id']:
            ordered.append(dict(v,reading_order=len(ordered)+1))
            ordered.append(dict(id=v['caption_id'],type='caption',page=v['page'],original=v['original'],translation=v['translation'],explanation=v['explanation'],visual=v['id'],reading_order=len(ordered)+1))
for b in refs:b['reading_order']=len(ordered)+1;ordered.append(b)
(R/'source_map.json').write_text(json.dumps(dict(metadata=metadata,blocks=ordered),ensure_ascii=False,indent=2),encoding='utf-8')
terminology='''| English / Symbol | 中文 | 阅读提醒 |
|---|---|---|
| quantum error correction / QEC | 量子纠错 | 通过编码、综合征和恢复保护未知态 |
| fault tolerance | 容错 | 针对码和故障模型限制错误传播 |
| physical / logical qubit | 物理 / 逻辑量子比特 | 载体自由度 / 编码后的受保护自由度 |
| code space / codeword | 码空间 / 码字 | 合法编码态空间 / 选定的编码基态 |
| syndrome | 综合征 | 检查本征值的经典记录；不是逻辑振幅 |
| stabilizer / generator | 稳定子 / 生成元 | 注意群元素与一组独立生成元的区别 |
| [[n,k,d]] | 物理数、逻辑数、码距 | 子系统码还需说明规范比特数 |
| weight | 权重 | Pauli串中非单位因子的个数 |
| distance d | 码距 | 最小非平凡逻辑Pauli的权重 |
| bit flip X / phase flip Z | 比特翻转 / 相位翻转 | Y=iXZ，两个扇区均会检出 |
| degeneracy | 简并性 | 不同错误对码空间可有等价作用 |
| coherent / stochastic error | 相干 / 随机错误 | 相同一次读出概率不代表相同累积效果 |
| dephasing / decoherence | 退相位 / 退相干 | 前者是后者的特定类型 |
| Kraus map / CPTP | Kraus映射 / 完全正保迹映射 | 注意算符左右顺序与保迹条件 |
| POVM / instrument | 正算符值测量 / 测量工具 | 效应给概率，工具还规定测后态 |
| loss / erasure / leakage | 丢失 / 擦除 / 泄漏 | 载体消失 / 位置已知的错误 / 离开计算子空间 |
| heralded | 预告的、带标记的 | 事件发生及位置可由记录得知 |
| post-selection | 后选择 | 只保留满足条件的结果；需计入成功率 |
| concatenation | 级联 | 以逻辑比特作为下一层物理输入 |
| transversal gate | 横向门 | 每个块内不耦合多个数据位置 |
| Clifford group | Clifford群 | 共轭保持Pauli群；不单独构成通用门集 |
| P / S / T gate | 相位门 / S门 / T门 | 本文P=diag(1,i)，T=diag(1,eⁱπ/⁴) |
| cat / GHZ state | 猫态 / GHZ态 | 容错辅助态通常需要验证 |
| gauge subsystem | 规范子系统 | 可以变化而不破坏受保护逻辑信息 |
| Bacon–Shor code | Bacon–Shor码 | 通过两比特规范检查简化高权重稳定子测量 |
| surface / toric code | 表面码 / 环面码 | 边界、拓扑与逻辑数必须一起说明 |
| plaquette / star | 面（胞元）/ 星（顶点） | 本文Aₚ是Z检查，Bᵥ是X检查 |
| primal / dual lattice | 原格 / 对偶格 | 对应X/Z纠错的两套交错结构 |
| MWPM / decoder | 最小权重完美匹配 / 译码器 | 恢复等价类，不必还原实际错误 |
| threshold / pseudo-threshold | 阈值 / 伪阈值 | 渐近可扩展边界 / 有限组件与物理性能交点 |
| code-capacity / circuit-level | 码容量级 / 电路级 | 是否把综合征测量电路的故障计入 |
| break-even | 盈亏平衡、纠错获益界 | 比较对象与具体性能指标要说明 |
| quantum LDPC / BB code | 量子低密度奇偶校验 / 二元多项式自行车码 | 低权重稀疏检查不自动保证二维局域 |
'''
(R/'work/terminology.md').write_text(terminology,encoding='utf-8')
md=['# '+metadata['title_zh']+'\n\n'+metadata['title'],
    '**作者：** '+metadata['authors']+'\n\n**单位：** '+metadata['affiliation']+'；'+metadata['affiliation_zh'],
    '**底本：** 用户提供的41页PDF，页边标记arXiv:0905.2794v4（2013-06-21）；首页另印2024-11-26。正式论文：'+metadata['journal']+'。[arXiv记录](https://arxiv.org/abs/0905.2794) · [出版DOI](https://doi.org/'+metadata['doi']+')。本地页数、图数及首页日期与网页注释存在差别，详见翻译说明。',
    '**阅读方式：** [三栏HTML阅读版](reader.html)将英文、中文和解读并排。[详细分析与11篇相关工作](analysis.md)补充推导、限制和学习路线。Original是PDF抽取正文，修复断行与连字；中文侧重保留技术含义，并重新排版公式。英文公式的分数、上下标可能在文本抽取中展平，应点原页图像或PDF核对。解读栏均为阅读者补充。',
    '## 页面与章节索引\n\n| PDF页 | 定位 |\n|---|---|']
for p in range(1,42):
    bs=[b for b in blocks if b['page']==p]
    if bs:target=bs[0]['id'];desc=bs[0]['section']
    elif p==30:target='F017';desc='完整容错制备电路（全页图17）'
    else:target=next(b['id'] for b in refs if b['page']==p);desc='原参考文献'
    md.append(f'| {p} | [{desc}](#{target}) · [原页图像](assets/pages/p{p:02}.jpg) |')
last=None
for b in blocks:
    if last!=b['section']:last=b['section'];md.append('\n## '+last+'\n')
    md.append(f'\n<a id="{b["id"]}"></a>\n\n**Source:** p.{b["page"]} {b["id"]} · [原页](assets/pages/p{b["page"]:02}.jpg)\n\n**Original:** {b["original"]}\n\n**中文:** {b["translation"]}\n\n**解读（阅读者补充）:** {b["explanation"] or "本段为原文论述的衔接；解释请结合本节相邻段落与analysis.md。"}\n')
    for v in visuals:
        if v['placed_after']==b['id']:
            md.append(f'\n<a id="{v["id"]}"></a>\n\n### {v["title"]}\n\n**Placed near:** p.{b["page"]} {b["id"]}\n\n**Source:** p.{v["page"]} {v["id"]} / {v["caption_id"]}\n\n![{v["title"]}]({v["asset"]})\n\n<a id="{v["caption_id"]}"></a>\n\n**Original caption:** {v["original"]}\n\n**中文图注:** {v["translation"]}\n\n**Reading note:** {v["explanation"]}\n')
md.append('\n## 原参考文献 References\n\n全部157条按原稿保留；中文对应题名，姓名、刊名、卷页以英文为准。原书目部分出版信息可能有误，不在这里静默更改；独立核实的精选工作见analysis.md。\n')
for b in refs:md.append(f'<a id="{b["id"]}"></a>\n\n**Source:** p.{b["page"]} {b["id"]}\n\n**Original:** [{b["key"]}] {b["original"]}\n\n**中文:** [{b["key"]}] {b["translation"]}。作者及出版信息见对应英文条目。\n')
md+=['\n## 术语表\n\n'+terminology,'\n## 阅读提示\n\n建议先读第IV、VII–X节，再研究图15–17的容错构造。本文论证条件、补充推导及后续文献比较，见[详细分析](analysis.md)。\n']
(R/'paper.md').write_text('\n'.join(md),encoding='utf-8')
(R/'work/reader_data.json').write_text(json.dumps(dict(metadata=metadata,blocks=blocks,figures=visuals,references=refs,analysis=(R/'analysis.md').read_text(encoding='utf-8'),terminology=terminology),ensure_ascii=False),encoding='utf-8')
print(json.dumps(dict(body=len(blocks),figures=24,tables=9,refs=len(refs),source_map=len(ordered)),ensure_ascii=False))

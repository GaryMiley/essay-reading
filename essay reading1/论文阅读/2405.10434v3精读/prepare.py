from pathlib import Path
import re,json,hashlib
from pypdf import PdfReader
from PIL import Image

ROOT=Path(__file__).parent
reader=PdfReader(ROOT/'original.pdf')
pages=[p.extract_text() for p in reader.pages]
def span(p,start,end=None):
    t=pages[p-1]; a=t.index(start); b=t.index(end,a+len(start)) if end else len(t)
    return t[a:b]
def norm(t):
    t=re.sub(r'([A-Za-z])-\n([a-z])',r'\1\2',t)
    t=re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]','',t)
    return re.sub(r'\s+',' ',t).strip()
blocks=[]
def add(id,section,parts,kind='body',title='',asset=None,original=None):
    text=' '.join(span(*x) for x in parts) if original is None else original
    blocks.append(dict(id=id,section=section,pages=sorted(set(x[0] for x in parts)),type=kind,title=title,original=norm(text),translation='',explanation='',reading_order=len(blocks)+1,asset=asset,nearby_references=re.findall(r'(?:Fig\.|Table)\s*[A-ZIVX\d]+',norm(text)),confidence='high',source_file='original.pdf'))

add('M001','metadata',[(1,'Circuit-based','Atom loss errors')],kind='metadata',title='论文信息')
add('M002','metadata',[(1,'∗ mchow','specific methods')],kind='metadata',original='mchow@unm.edu; bsdvikas@unm.edu. These authors contributed equally to this work.')
add('S001','abstract',[(1,'Atom loss errors','I. INTRODUCTION')])
add('S002','intro',[(1,'Neutral atoms have seen','To deal with')])
add('S003','intro',[(1,'To deal with','∗ mchow'),(1,'specific methods','In the absence')])
add('S004','intro',[(1,'In the absence','In this work')])
add('S005','intro',[(1,'In this work','arXiv:'),(2,'state qubits','In Sec. II')])
add('F001','intro',[(3,'FIG. 1:','of the apparatus')],kind='figure',title='图 1：三类泄漏通道',asset='assets/fig1.png')
add('S006','intro',[(2,'In Sec. II','These demonstrations')])
add('S007','intro',[(2,'These demonstrations','In addition to detecting')])
add('S008','intro',[(2,'In addition to detecting','A. Methods')])
add('S009','methods',[(2,'The entangling gate','Independent state detection')])
add('S010','methods',[(2,'Independent state detection'),(3,'of the apparatus','Finally, we note')])
add('S011','methods',[(3,'Finally, we note','II. STANDARD')])
add('S012','standard',[(3,'We use an LDU','A. Atom loss')])
add('F002','standard',[(4,'FIG. 2:','|ψ⟩d Atom present')],kind='figure',title='图 2：标准 LDU 与相干性检验',asset='assets/fig2.png')
add('S013','atomloss',[(3,'Since atom loss','We also demonstrate')])
add('S014','atomloss',[(3,'We also demonstrate')])
add('S015','atomloss',[(4,'To confirm that','B. Rydberg leakage')])
add('T001','atomloss',[(4,'TABLE I:','To confirm that')],kind='table',title='表 I：六种输入态的检测准确率',asset='assets/table1.png')
add('S016','rydberg',[(4,'Having demonstrated'),(5,'10% probability','Since the Rydberg')])
add('S017','rydberg',[(5,'Since the Rydberg','With LLSD capability')])
add('F005','rydberg',[(9,'FIG. 5:','2. Full shot-by-shot')],kind='figure',title='图 5：里德伯态反俘获',asset='assets/fig5.png')
add('S018','rydberg',[(5,'With LLSD capability','C. Hyperfine leakage')])
add('S019','hyperfine',[(5,'Finally, we test','Our qubit computational')])
add('S020','hyperfine',[(5,'Our qubit computational','When we use this')])
add('S021','hyperfine',[(5,'When we use this','III. SWAP LDUS')])
add('S022','swap',[(5,'For neutral-atom platforms'),(6,'matically supplying','In the near term')])
add('F003','swap',[(6,'FIG. 3:','matically supplying')],kind='figure',title='图 3：SWAP LDU 的补充与替换优势',asset='assets/fig3.png')
add('S023','swap',[(6,'In the near term','These prospects')])
add('S024','swap',[(6,'These prospects','A. Teleportation-based')])
add('S025','teleport',[(6,'In the SWAP LDU'),(7,'error correction.','We consider this')])
add('S026','teleport',[(7,'We consider this','In a similar vein')])
add('F004','teleport',[(8,'FIG. 4:','atoms. However')],kind='figure',title='图 4：单比特传态 LDU',asset='assets/fig4.png')
add('S027','teleport',[(7,'In a similar vein','This teleportation-based')])
add('S028','teleport',[(7,'This teleportation-based','Data atom loss errors')])
add('S029','teleport',[(7,'Data atom loss errors','More importantly')])
add('S030','teleport',[(7,'More importantly','To check the coherence')])
add('S031','teleport',[(7,'To check the coherence','IV. SUMMARY')])
add('S032','outlook',[(7,'The experiments in this work','We benchmarked')])
add('S033','outlook',[(7,'We benchmarked','Next, we considered')])
add('S034','outlook',[(7,'Next, we considered'),(8,'atoms. However','We then considered')])
add('S035','outlook',[(8,'We then considered','The SWAP LDU is a promising')])
add('S036','outlook',[(8,'The SWAP LDU is a promising','The majority of the errors')])
add('S037','outlook',[(8,'The majority of the errors','The LDUs in this work')])
add('S038','outlook',[(8,'The LDUs in this work','These proof-of-principle')])
add('F008','outlook',[(11,'FIG. 8:','5. LDU failure')],kind='figure',title='图 8：全局寻址与硬件优化编译',asset='assets/fig8.png')
add('S039','outlook',[(8,'These proof-of-principle')])
add('S040','ack',[(9,'We thank Anupam','This work was supported')])
add('S041','ack',[(9,'This work was supported','Appendix A:')])
add('S042','appendix1',[(9,'Rydberg state anti-trapping speed','/uni00000013')])
add('S043','appendix2',[(9,'For completion and clarity','Additionally, we provide')])
add('S044','appendix2',[(9,'Additionally, we provide'),(10,'which could allow','Data atom Ancilla')])
add('T002','appendix2',[(10,'TABLE II:','3. Entangling gate')],kind='table',title='表 II：标准 LDU 的全部 2,000 次实验',asset='assets/table2.png')
add('S045','appendix3',[(10,'The entangling gate throughout','4. Bell state')])
add('F006','appendix3',[(10,'FIG. 6:','which could allow')],kind='figure',title='图 6：纠缠门的回波脉冲序列',asset='assets/fig6.png')
add('S046','appendix4',[(10,'Data used in determining','F =')])
add('E001','appendix4',[(10,'F =','where A')],kind='equation',title='式 A1：Bell 态保真度',asset='assets/equation_A1.png',original='F = (ρ₀₀ + ρ₁₁)/2 + A/2. (A1)')
add('S047','appendix4',[(10,'where A','(a)')])
add('F007','appendix4',[(10,'FIG. 7:')],kind='figure',title='图 7：用重复纠缠门估计保真度',asset='assets/fig7.png')
add('S048','appendix5',[(11,'Here we consider','For the SWAP LDU')])
add('S049','appendix5',[(11,'For the SWAP LDU','6. Generic matrix')])
add('S050','appendix6',[(11,'Here we provide','')])
add('E002','appendix6',[(11,'','7. Low-loss')],kind='equation',title='式 A2：标准 LDU 在扩展空间中的矩阵',asset='assets/equation_A2.png',original='Basis: {00, 01, 10, 11, ℓ0, ℓ1}. The upper 4 × 4 block is I₄; the lower 2 × 2 block is [[0, exp(iϕ)], [exp(−iϕ), 0]]; all other entries are zero. (A2)')
add('S051','appendix7',[(11,'Low-loss state detection is performed')])

# Keep all reference entries, including discursive endnotes.
refs='\n'.join(re.sub(r'^\d+\s*\n','',x) for x in pages[11:])
matches=list(re.finditer(r'(?m)^\[(\d+)\]',refs))
for i,m in enumerate(matches):
    n=int(m.group(1)); text=refs[m.start():matches[i+1].start() if i+1<len(matches) else len(refs)]
    add(f'R{n:03}','references',[(12 if n<=27 else 13 if n<=54 else 14,'')],kind='reference',original=text)
    if n in (27,54): blocks[-1]['pages'].append(13 if n==27 else 14)

(ROOT/'source_map.json').write_text(json.dumps({'metadata':{'title':'Circuit-based leakage-to-erasure conversion in a neutral atom quantum processor','source_pdf':str(ROOT/'original.pdf'),'user_original':'C:/Users/31329/Desktop/2405.10434v3.pdf','sha256':hashlib.sha256((ROOT/'original.pdf').read_bytes()).hexdigest(),'pages':14,'version':'arXiv:2405.10434v3, 16 Dec 2024','journal':'PRX Quantum 5, 040343 (2024)','created':'2026-10-22','translation_basis':'user-provided local PDF, not online abstract','status':'translation pending'},'blocks':blocks},ensure_ascii=False,indent=2),encoding='utf-8')

# Coordinates use the inspected rendered page at scale 1.3, with captions excluded.
crops={'fig1':(3,(88,74,707,248)),'fig2':(4,(50,73,407,481)),'fig3':(6,(111,75,697,336)),'fig4':(8,(50,73,408,476)),'fig5':(9,(435,252,707,471)),'fig6':(10,(82,80,378,127)),'fig7':(10,(411,287,707,760)),'fig8':(11,(50,73,407,222)),'table1':(4,(420,64,724,205)),'table2':(10,(71,368,387,495)),'equation_A1':(10,(498,180,733,218)),'equation_A2':(11,(432,108,733,224))}
for name,(p,box) in crops.items():
    Image.open(ROOT/f'assets/page{p}.png').crop(box).save(ROOT/f'assets/{name}.png')
print('Source map:',len(blocks),'blocks;',sum(b['type']=='body' for b in blocks),'body paragraphs;',len(crops),'crops')

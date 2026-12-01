from pathlib import Path
import json,re,pypdfium2 as pdfium
from PIL import Image,ImageChops
R=Path(r'D:/论文阅读/1208.0928v2精读');d=pdfium.PdfDocument(R/'original.pdf')
# Source-coordinate rectangles exclude diagrams/table cells, whose exact appearance is preserved separately.
visuals=[
('T001',2,317,51,563,138),('T002',5,100,51,254,121),('F001',6,65,50,294,313),('T003',6,364,50,514,235),
('F002',8,66,52,289,280),('F003',9,335,51,553,235),('F004',12,56,51,297,350),('F005',12,333,52,551,174),
('F006',13,55,51,298,236),('F007',14,58,51,298,494),('F008',14,322,51,561,233),('F009',15,364,51,516,210),
('F010',16,325,51,554,234),('F011',17,66,52,289,257),('F012',18,55,51,294,345),('F013',19,64,51,290,215),
('F014',20,60,51,296,375),('F015',20,323,51,559,376),('F016',22,71,51,285,208),('F017',23,324,51,554,254),
('F018',24,341,51,536,252),('F019',27,54,51,563,165),('F020',27,54,324,563,427),('F021',28,54,51,563,174),
('F022',28,54,329,563,422),('F023',29,57,51,295,316),('F024',31,54,51,563,281),('F025',31,60,413,295,514),
('F026',32,66,51,289,372),('F027',33,54,51,563,584),('F028',34,54,51,563,412),('F029',35,65,51,289,121),
('F030',36,66,51,289,103),('T004',37,54,51,299,146),('F031',37,334,51,545,267),('F032',38,55,51,296,215),
('F033',38,319,51,561,412),('T005',41,54,415,300,613),('F034',41,343,51,540,187),('F035',50,320,548,562,625),
('T006',51,54,51,299,136),('T007',52,54,518,299,652)]

def tidy(s):
 s=re.sub(r'\ufffe(?=[A-Z])','-',s).replace('\ufffe','')
 s=re.sub(r'([a-z])-\s*\n\s*([a-z])',r'\1\2',s)
 s=re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]',' ',s)
 return re.sub(r'\s+',' ',s).strip()
blocks=[];counter=0
for pi,p in enumerate(d,1):
 tp=p.get_textpage();t=tp.get_text_range();pos=0;group=[];kind='body';lastcol=None;lasty=0
 def flush():
  global counter,group
  if not group:return
  tx=tidy(' '.join(a['text'] for a in group))
  if not tx:group=[];return
  counter+=1;bx=[min(a['bbox'][0] for a in group),min(a['bbox'][1] for a in group),max(a['bbox'][2] for a in group),max(a['bbox'][3] for a in group)]
  blocks.append({'id':f'S{counter:04d}','page':pi,'type':kind,'original':tx,'translation':'','explanation':'','bbox':bx,'reading_order':counter,'confidence':'selectable PDF text; exact source crop is authoritative for mathematical typography','lines':group.copy()})
  group=[]
 for line in t.splitlines(keepends=True):
  ix=[pos+j for j,c in enumerate(line) if not c.isspace()];pos+=len(line)
  if not ix:continue
  bs=[tp.get_charbox(j) for j in ix];b0=bs[0];x=b0[0];y=792-b0[3];bbox=[min(b[0] for b in bs),792-max(b[3] for b in bs),max(b[2] for b in bs),792-min(b[1] for b in bs)]
  if y<45 or y>748:continue
  if any(v[1]==pi and v[2]-1<=x<=v[4]+1 and v[3]-1<=y<=v[5]+1 for v in visuals):continue
  s=line.strip();col=0 if x<309 else 1
  caption=bool(re.match(r'^(FIG\.\s*\d+\.|TABLE\s+[IVX]+\.)',s))
  heading=bool(re.match(r'^(?:[IVX]+\.\s+[A-Z]|[A-E]\.\s+[A-Z]|Appendix\s+[A-M]:|ACKNOWLEDGMENTS)',s))
  indent=(abs(x-(64 if col==0 else 327))<2.2 and bool(re.match(r'^[A-Z0-9(“]',s)))
  ref=pi>=53 and bool(re.match(r'^\[\d+\]',s))
  if pi==1 and y<396:
   if group and (y-lasty>15 or (y>210 and lasty<210)):flush()
   kind='metadata' if y<210 else 'abstract'
  elif group and (caption or heading or ref or (indent and (not kind=='caption' or y-lasty>14)) or col!=lastcol or y<lasty-8 or y-lasty>25):
   flush();kind='caption' if caption else 'heading' if heading else 'reference' if ref else 'body'
  elif not group:kind='caption' if caption else 'heading' if heading else 'reference' if ref else 'body'
  group.append({'text':s,'bbox':bbox,'chars':[[t[j],list(bs[k])] for k,j in enumerate(ix)]});lastcol=col;lasty=y
 flush()
(R/'work/blocks_geometry.json').write_text(json.dumps(blocks,ensure_ascii=False,indent=2),encoding='utf8')
(R/'work/visuals_initial.json').write_text(json.dumps([dict(id=v[0],page=v[1],bbox=list(v[2:]),asset=f'assets/{v[0]}.png') for v in visuals],indent=2),encoding='utf8')
# Complete source map is established before translation; translations are filled incrementally.
(R/'source_map_initial.json').write_text(json.dumps({'status':'translation_in_progress','page_count':54,'blocks':blocks},ensure_ascii=False,indent=2),encoding='utf8')
for lo in range(1,55,6):
 out=[]
 for b in blocks:
  if lo<=b['page']<lo+6:out.append(f"\n[{b['id']} p.{b['page']} {b['type']}]\n{b['original']}\n")
 (R/'work'/f'blocks_{lo:02d}.txt').write_text(''.join(out),encoding='utf8')
print('Geometry records',len(blocks))

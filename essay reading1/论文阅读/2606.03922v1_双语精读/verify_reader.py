from pathlib import Path
import json,re,zipfile,math,shutil
from html.parser import HTMLParser
p=Path(r'D:/论文阅读/2606.03922v1_双语精读')
s=json.loads((p/'source_map.json').read_text(encoding='utf-8'))
# Ref continuation spans visible in original PDF.
for b in s['blocks']:
 if b['id'] in ['R020','R029']:b['pages']=[9,10] if b['id']=='R020' else [10];b['source_page_label']='9–10' if b['id']=='R020' else '10'
 if b['id']=='R054':b['pages']=[11]
(p/'source_map.json').write_text(json.dumps(s,ensure_ascii=False,indent=2),encoding='utf-8')
md=(p/'paper.md').read_text(encoding='utf-8')
html=(p/'reader.html').read_text(encoding='utf-8')
assert md.count('**Original:**')==md.count('**中文:**')==108
assert len(s['figures'])==6
assert len([b for b in s['blocks'] if b['type']=='reference'])==61
assert len({b['id'] for b in s['blocks']})==108
for b in s['blocks']:assert b['original'] and b['translation'] and b['id'] in md and b['id'] in html
for f in s['figures']:assert (p/f['asset']).is_file() and f['asset'] in md
class Check(HTMLParser):
 def __init__(self):super().__init__();self.ids=set();self.refs=[];self.images=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.add(a['id'])
  if tag=='a' and a.get('href','').startswith('#'):self.refs.append(a['href'][1:])
  if tag=='img':self.images.append(a.get('src',''))
x=Check();x.feed(html)
assert all(k in x.ids for k in x.refs)
assert len(x.images)==6 and all(z.startswith('data:image/png;base64,') for z in x.images)
# Every source prose block is represented. Exclude headings, page numbers and arXiv watermark.
excluded={5,10,11,16,23,25,30,32,37,42,47,49,52,55,57,67,68,70,74,77,78,82,84,86,93,98,101}
covered=set(i for b in s['blocks'] for i in b.get('raw_block_indices',[]))
assert set(range(104))-covered-excluded==set(),set(range(104))-covered-excluded
assert abs(10000/64.8-154.32098765)<1e-6
report={'bilingual_pairs':108,'body_and_captions':47,'references':61,'original_figures':6,'missing_prose_blocks':0,'broken_internal_anchors':0,'offline_embedded_images':6,'visual_check':'Desktop screenshot reviewed; all six tight crops reviewed in montage','scope':'v1 full-text reader; related-work comparisons based on verified primary abstracts/pages'}
(p/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
q=p/'qa';q.mkdir(exist_ok=True)
for name in ['layout_check.png','reader_preview.png']:
 src=p/'assets'/name
 if src.exists():shutil.move(str(src),str(q/name))
files=['reader.html','paper.md','analysis.md','translation_notes.md','source_map.json','README.md','verification.json']
with zipfile.ZipFile(p.parent/'2606.03922v1_中英对照精读.zip','w',zipfile.ZIP_DEFLATED) as z:
 for name in files:z.write(p/name,name)
 for f in s['figures']:z.write(p/f['asset'],f['asset'])
print(json.dumps(report,ensure_ascii=False,indent=2))
print('ZIP bytes', (p.parent/'2606.03922v1_中英对照精读.zip').stat().st_size)

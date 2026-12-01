from pathlib import Path
import json,re,collections,hashlib,zipfile
from html.parser import HTMLParser
R=Path(r'D:/论文阅读/1208.0928v2精读');W=R/'work'
d=json.loads((R/'source_map.json').read_text(encoding='utf8'));d['visuals']=json.loads((W/'visuals.json').read_text(encoding='utf8'));(R/'source_map.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
terms=(R/'terminology.md').read_text(encoding='utf8').replace('| |Y_L⟩ / |A_L⟩ |','| Y辅助态 / A辅助态 |');(R/'terminology.md').write_text(terms,encoding='utf8')
p=R/'paper.md';p.write_text(p.read_text(encoding='utf8').replace('| |Y_L⟩ / |A_L⟩ |','| Y辅助态 / A辅助态 |'),encoding='utf8')
readme='''# 1208.0928v2 全文精读包

建议首先用浏览器打开 reader.html：英文原文、中文翻译、解读三栏对应，可离线阅读。

- paper.md：全文中英文逐段对照，含脚注、附录A–M及原参考文献。
- analysis.md：详细分析、关键推导、数字复算及原文疑点。
- related_work.md：13项相关工作与比较边界。
- related_work.bib / related_work.ris：本文与扩展文献，可导入文献管理器。
- terminology.md：中英文术语表。
- translation_notes.md：翻译方式、原稿疑点、校核与使用说明。
- original.pdf：用户提供的原稿副本。
- source_map.json：943个源片段到542个阅读段落的页码、图表和翻译映射。
- validation.json：完整性、图表资产、链接、数学排版与浏览器检查结果。
- assets/：35图、7表和原版段落／公式截图。
- vendor/：离线数学排版所需文件；KaTeX许可同时保留。

解压整个ZIP后再打开reader.html，保留assets与vendor的相对位置。所有解读属于阅读者补充，忠实翻译与原文问题的解释分别标示。整理完成：2026-10-27。
'''
(R/'README.md').write_text(readme,encoding='utf8')
# Fresh verification of the assembled artifacts, not only delegated reports.
used=[s for b in d['blocks'] for s in b['source_ids']];expected=[s['id'] for s in d['source_blocks']]
assert collections.Counter(used)==collections.Counter(expected)
assert set(b['page'] for b in d['blocks'])==set(range(1,55))
assert all(b['translation'].strip() and b['explanation'].strip() for b in d['blocks'])
assert len(d['visuals'])==42 and sum(v['id'].startswith('F') for v in d['visuals'])==35
assert sum(v['id'].startswith('T') for v in d['visuals'])==7
nums=[]
for b in d['blocks']:
 if b['type']=='reference':nums+=re.findall(r'\[(\d+)\]',b['original'])
assert set(map(int,nums))==set(range(1,67)),sorted(set(map(int,nums)))
md=(R/'paper.md').read_text(encoding='utf8');assert md.count('**Original:**')==542 and md.count('**中文:**')==542
assert 'This sequence continues in Fig. 28.' in next(b['original'] for b in d['blocks'] if b['id']=='S0533')
assets=[v['asset'] for v in d['visuals']]+[a['asset'] for b in d['blocks'] for a in b.get('source_images',[])]
assert all((R/a).is_file() for a in assets)
assert set(assets)==set(str(f.relative_to(R)).replace('\\','/') for f in (R/'assets').glob('*.png'))
class Links(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=[]
 def handle_starttag(self,tag,attrs):
  z=dict(attrs)
  if z.get('id'):self.ids.append(z['id'])
  for a in ['src','href']:
   if z.get(a):self.links.append(z[a])
p=Links();p.feed((R/'reader.html').read_text(encoding='utf8'));bad=[]
for url in p.links:
 if url.startswith(('http:','https:','data:','javascript:')):continue
 if url.startswith('#'):
  if url[1:] not in p.ids:bad.append(url)
 else:
  file=url.split('#')[0]
  if not (R/file).exists():bad.append(url)
assert not bad,bad
assert not [x for x,c in collections.Counter(p.ids).items() if c>1]
math=json.loads((W/'math_validation.json').read_text(encoding='utf8'));browser=json.loads((W/'browser_validation.json').read_text(encoding='utf8'))
assert not math['errors'] and not browser['errors'] and not browser['failed']
assert browser['desktop']['entries']==542 and browser['desktop']['figures']==42
assert not browser['desktop']['missingImages'] and not browser['desktop']['duplicateIds']
assert browser['mobile']['scrollWidth']==browser['mobile']['width']
assert hashlib.sha256((R/'original.pdf').read_bytes()).hexdigest()==d['metadata']['source_sha256']
report={'status':'passed','prepared_date':'2026-10-27','source_pages':54,'source_blocks':943,'bilingual_blocks':542,'all_source_ids_exactly_once':True,'figures':35,'tables':7,'original_references':66,'related_works':13,'image_assets':len(assets),'broken_html_links':bad,'math':math,'browser':browser,'known_limitations':'Author inconsistencies and historical/noise-model assumptions are preserved and explained in translation_notes.md and analysis.md.'}
(R/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
files=[f for f in R.iterdir() if f.is_file()]+list((R/'assets').rglob('*'))+list((R/'vendor').rglob('*'))
zpath=R.parent/'1208.0928v2精读.zip'
with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for f in files:
  if f.is_file():z.write(f,str(Path(R.name)/f.relative_to(R)))
with zipfile.ZipFile(zpath) as z:assert z.testzip() is None;count=len(z.namelist())
print(json.dumps({'status':'passed','blocks':542,'figures':35,'tables':7,'references':66,'image_assets':len(assets),'zip_files':count,'zip_MB':round(zpath.stat().st_size/1e6,2),'zip_path':str(zpath)},ensure_ascii=False))


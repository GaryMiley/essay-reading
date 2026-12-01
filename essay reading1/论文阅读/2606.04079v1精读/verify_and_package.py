from pathlib import Path
import json,re,hashlib,zipfile
from collections import Counter
from PIL import Image
ROOT=Path(__file__).parent
d=json.loads((ROOT/'source_map.json').read_text(encoding='utf-8'))
b=d['blocks'];md=(ROOT/'paper.md').read_text(encoding='utf-8');ht=(ROOT/'reader.html').read_text(encoding='utf-8')
assert len(b)==146
assert Counter(x['type'] for x in b)==dict(body=69,reference=62,figure=11,metadata=3,table=1)
assert md.count('**Original:**')==md.count('**中文:**')==146
assert all(x['original'] and x['translation'] and x['explanation'] for x in b)
assert len({x['id'] for x in b})==len(b)
assert set(p for x in b for p in x['pages'])==set(range(1,20))
assert len(d['captions'])==12
assets=[x['asset'] for x in b if x.get('asset')]
assert len(assets)==len(set(assets))==12
assert set(p.name for p in (ROOT/'assets').glob('fig*.png'))|{'tableS1.png'}==set(Path(x).name for x in assets)
for a in assets:
 assert (ROOT/a).exists()
 im=Image.open(ROOT/a);assert min(im.size)>250
 assert f']({a})' in md
for target in re.findall(r'\]\(([^)]+)\)',md):
 if target.startswith(('https://','http://','#')):continue
 assert (ROOT/target.split('#')[0]).exists(),target
assert all(f'id="{x["id"]}"' in ht for x in b)
assert ht.count('<img ')==12
assert '<script' not in ht
assert not any(bad in md for bad in ['distanceshows','distancesizes','de- coherence','compu- tations','con- tribution'])
lookup={x['id']:x for x in b}
key_numbers={
 'S014':['[[1,2],[0,8]]','[[1,3],[0,16]]'],
 'S026':['0.74','0.56','0.38','1.9','1.20','1.30','39,000','23,500'],
 'S028':['70','90','0.63','0.64','660','710'],
 'S031':['10.5(4)','15.6(5)','44(1)','225(33)','0.5','95'],
 'F003':['3.4','3.0','0.63','0.64'],
 'S052':['L_t/2','50%'],
 'S058':['2t_total/(3τ_decay²)','400'],
 'S057':['9.6(2.0)','4.3(1.9)','1.9'],
 'T001':['3.45(1.0)','4.03(1.8)','9.6(2.0)','5.1(0.9)','1.9(0.5)','5.4(1.2)','2.7(1.1)','2.3(0.2)','3.5(0.7)','2.0(0.4)','6.8(6.8)','9.5(4.6)']}
for id,values in key_numbers.items():
 for val in values:assert val in lookup[id]['translation'],(id,val)
source=Path(d['metadata']['user_original'])
assert hashlib.sha256(source.read_bytes()).hexdigest()==d['metadata']['sha256']==hashlib.sha256((ROOT/'original.pdf').read_bytes()).hexdigest()
qa=json.loads((ROOT/'qa_browser.json').read_text(encoding='utf-8'))
assert not qa['errors'] and not qa['links'] and not qa['desktop']['brokenImages']
assert qa['desktop']['blocks']==qa['desktop']['originals']==qa['desktop']['translations']==146
assert qa['mobile']['width']==qa['mobile']['scrollWidth']
pages=json.loads((ROOT/'raw_pages.json').read_text(encoding='utf-8'))
covered=[set() for _ in pages]
for x in b:
 for s in x['source_spans']:covered[s['page']-1].update(range(s['start_character'],s['end_character']))
unmapped={str(i+1):''.join(c for j,c in enumerate(t) if j not in covered[i]) for i,t in enumerate(pages) if i not in (8,9)}
# Unmapped text was manually reviewed: only section headings, page/footer text,
# and labels/numeric ticks already retained in figure crops.
report=dict(status='passed',aligned_blocks=146,body_blocks=69,figures=11,tables=1,references=62,all_pages_represented=True,no_untranslated_blocks=True,all_assets_present=True,source_sha256_matches=True,key_numeric_checks=sum(map(len,key_numbers.values())),browser=qa,source_coverage_note='Every non-reference substantive prose span is mapped. Remaining text contains headings, figure labels/ticks and page/footer text, visually retained in crops or represented by section titles.',unmapped_text_for_audit=unmapped)
(ROOT/'qa_content.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
out=ROOT/'完整阅读包.zip'
files=['README.md','reader.html','paper.md','analysis.md','translation_notes.md','source_map.json','original.pdf','raw_pages.json','qa_content.json','qa_browser.json']+assets
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files:z.write(ROOT/f,arcname='2606.04079v1精读/'+f)
with zipfile.ZipFile(out) as z:assert z.testzip() is None
print(json.dumps(dict(status='passed',aligned_blocks=len(b),figures=11,tables=1,key_numeric_checks=report['key_numeric_checks'],zip_files=len(files),zip_mb=round(out.stat().st_size/1e6,2)),ensure_ascii=False))

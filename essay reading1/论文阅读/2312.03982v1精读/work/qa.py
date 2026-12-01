from pathlib import Path
import json,re,hashlib
from html.parser import HTMLParser
R=Path(__file__).resolve().parent.parent
d=json.loads((R/'source_map.json').read_text(encoding='utf8'));b=d['blocks']
assert len(set(x['id'] for x in b))==len(b)
assert all(x.get('original') and x.get('translation') and x.get('explanation') for x in b)
assert set(p for x in b for p in x['pages'])==set(range(1,33))
assert {x['figure'] for x in b if x.get('figure')}=={f'fig{i}' for i in range(1,7)}|{f'ed{i}' for i in range(1,10)}
assert all((R/x['asset']).exists() for x in b if x.get('asset'))
md=(R/'paper.md').read_text(encoding='utf8')
assert md.count('**Original:**')==len(b)==md.count('**中文:**')
assert not any('二维码' in x['translation'] for x in b)
assert hashlib.sha256((R/'original.pdf').read_bytes()).hexdigest()==hashlib.sha256(Path('C:/Users/31329/Downloads/2312.03982v1.pdf').read_bytes()).hexdigest()
class Check(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.local=[];self.imgs=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='a' and a.get('href','').startswith('#'):self.local.append(a['href'][1:])
        if tag=='img':self.imgs.append(a['src'])
c=Check();c.feed((R/'reader.html').read_text(encoding='utf8'))
assert len(c.ids)==len(set(c.ids))
assert all(a in c.ids for a in c.local),set(c.local)-set(c.ids)
assert len(c.imgs)==15 and all(x.startswith('data:image/png;base64,') for x in c.imgs)
def norm(s):
    s=s.replace('￾','');s=re.sub(r'(?<=[a-z])-\s*\n(?=[a-z])','',s)
    return re.findall(r'[a-z]+',s.lower())
words=norm(' '.join(x['original'] for x in b));grams=set(tuple(words[i:i+6]) for i in range(len(words)-5))
pages=json.loads((R/'work/pdfium_pages.json').read_text(encoding='utf8'))
missing=[]
for p in pages:
    w=norm(p['text']);run=[]
    for i in range(len(w)-5):
        if tuple(w[i:i+6]) not in grams:run.append(i)
        else:
            if len(run)>=15:missing.append({'page':p['page'],'words':' '.join(w[run[0]:run[-1]+6]),'ngrams':len(run)})
            run=[]
    if len(run)>=15:missing.append({'page':p['page'],'words':' '.join(w[run[0]:run[-1]+6]),'ngrams':len(run)})
(R/'work'/'coverage_audit.json').write_text(json.dumps(missing,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({'aligned_blocks':len(b),'figures':len(c.imgs),'pages':32,'source_identical':True,'internal_links':len(c.local),'all_links_resolve':True,'potential_missing_long_runs':len(missing)},ensure_ascii=False))
for m in missing:print(m)

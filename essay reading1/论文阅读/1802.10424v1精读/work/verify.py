from pathlib import Path
import json,re,hashlib,math,zipfile
from PIL import Image
R=Path(__file__).resolve().parent.parent
sm=json.loads((R/'source_map.json').read_text(encoding='utf-8'))
md=(R/'paper.md').read_text(encoding='utf-8')
html=(R/'reader.html').read_text(encoding='utf-8')
ids=[b['id'] for b in sm['blocks']]
assert len(ids)==len(set(ids))==112
assert len([x for x in ids if x.startswith('S')])==37
assert len([x for x in ids if x.startswith('F')])==9
assert len([x for x in ids if x.startswith('C')])==9
assert len([x for x in ids if x.startswith('R')])==57
assert md.count('**Original:**')==94
assert md.count('**中文:**')==94
assert md.count('**Original caption:**')==9
assert md.count('**中文图注:**')==9
for b in sm['blocks']:
    assert f'id="{b["id"]}"' in md,b['id']
    if b['type'] not in ['figure']:
        assert b.get('original') and b.get('translation'),b['id']
for n in range(1,10):
    p=R/f'assets/fig{n}.png'
    im=Image.open(p);assert im.width>300 and im.height>200
    assert str(p.relative_to(R)).replace('\\','/') in md
assert len(list((R/'assets').glob('*.png')))==9
assert not re.search(r'\(cid:',md)
assert hashlib.sha256((R/'original.pdf').read_bytes()).hexdigest()==sm['metadata']['source_sha256']
for url in re.findall(r'(?:href|src)="([^"]+)"',html):
    if url.startswith(('http:','https:','#','data:')):continue
    assert (R/url.split('#')[0]).exists(),url
fonts=re.findall(r'url\(([^)]+)\)',(R/'vendor/katex.min.css').read_text())
for font in fonts: assert (R/'vendor'/font.strip('"\'')).exists(),font
maths=json.loads((R/'work/math_validation.json').read_text())
assert maths['errors']==[]
browser=json.loads((R/'work/browser_validation.json').read_text())
assert not browser['errors'] and not browser['requests']
assert not browser['desktop']['missingImages']
assert browser['search'] and browser['toggle']
assert browser['desktop']['scrollWidth']==1600 and browser['mobile']['scrollWidth']==390
m=1.4431606e-25;k=math.sqrt((2*math.pi/795e-9)**2+(2*math.pi/475e-9)**2);v=math.sqrt(1.380649e-23*30e-6/m)
calc={'k_eff_m-1':k,'v_rms_m_s':v,'doppler_Hz':k*v/(2*math.pi),'optimal_scattering_MHz':35**2/(2*740),'red_coupling_at_2MHz_MHz':2*740*2/35,'alpha_as_printed':(352+382)*(352-382)/352**2}
report={'status':'passed','source_pages':9,'body_blocks':37,'figures':9,'captions':9,'references':57,'math_formulas':maths['formulasRendered'],'local_font_files':len(fonts),'browser_desktop_mobile':'passed','numeric_crosschecks':calc}
(R/'work/validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
# Portable delivery includes all primary files, assets and fonts; working scripts remain in source folder.
zip_path=R.parent/(R.name+'.zip')
with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED) as z:
    for p in R.rglob('*'):
        if p.is_file() and 'work' not in p.relative_to(R).parts:
            z.write(p,str(Path(R.name)/p.relative_to(R)))
print(json.dumps(report,ensure_ascii=False,indent=2))
print('ZIP',zip_path,zip_path.stat().st_size)

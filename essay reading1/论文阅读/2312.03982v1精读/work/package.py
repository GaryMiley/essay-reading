from pathlib import Path
import zipfile,json
r=Path(__file__).resolve().parent.parent
files=[r/n for n in ['reader.html','paper.md','analysis.md','translation_notes.md','README.md','source_map.json','original.pdf']]+list((r/'assets').glob('*.png'))
target=r.parent/(r.name+'.zip')
with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p in files:z.write(p,arcname=r.name+'/'+p.relative_to(r).as_posix())
with zipfile.ZipFile(target) as z:
    assert z.testzip() is None
    assert len(z.namelist())==22
print('Package',str(target),'bytes',target.stat().st_size,'files',len(files))

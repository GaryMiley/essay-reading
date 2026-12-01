from pathlib import Path
import json,re,shutil,hashlib
from pypdf import PdfReader
import pypdfium2 as pdfium
ROOT=Path(__file__).parent
src=Path(r'C:\Users\31329\Desktop\2606.04079v1.pdf')
shutil.copy2(src,ROOT/'original.pdf')
r=PdfReader(src)
pages=[p.extract_text() for p in r.pages]
(ROOT/'raw_pages.json').write_text(json.dumps(pages,ensure_ascii=False,indent=2),encoding='utf-8')
(ROOT/'extracted.txt').write_text('\n\n'.join(f'=== PAGE {i+1} ===\n{t}' for i,t in enumerate(pages)),encoding='utf-8')
d=pdfium.PdfDocument(src)
for i in range(len(d)):
    im=d[i].render(scale=1.35).to_pil()
    im.save(ROOT/f'assets/page{i+1}.png')
print('Pages',len(pages),'Characters',sum(map(len,pages)))
for i,t in enumerate(pages): print(i+1,len(t),repr(t[:110]))

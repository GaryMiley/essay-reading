from pathlib import Path
import json,re
import pypdfium2 as pdfium
root=Path(__file__).resolve().parent
pages=json.loads((root/'pdfium_pages.json').read_text(encoding='utf8'))
for x in pages:
    t=x['text'].replace('\r\n','\n')
    (root/('page_%02d.txt'%x['page'])).write_text(t,encoding='utf8')
    print(x['page'],t[:100].replace('\n',' '),'...',t[-100:].replace('\n',' '))
doc=pdfium.PdfDocument(root.parent/'original.pdf')
for i,p in enumerate(doc):
    p.render(scale=1.15).to_pil().save(root/('page_%02d.png'%(i+1)))
(root/'source_inventory.json').write_text(json.dumps({'source':'../original.pdf','page_count':32,'pages':[{'id':'P%02d'%x['page'],'page':x['page'],'original':x['text']} for x in pages]},ensure_ascii=False,indent=2),encoding='utf8')

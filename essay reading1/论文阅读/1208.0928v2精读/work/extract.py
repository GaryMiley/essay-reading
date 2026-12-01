from pathlib import Path
import pypdfium2 as pdfium, json
r=Path(r'D:/论文阅读/1208.0928v2精读'); d=pdfium.PdfDocument(r/'original.pdf'); pages=[]
for i,p in enumerate(d):
 t=p.get_textpage().get_text_range(); pages.append({'page':i+1,'text':t}); (r/'work'/f'page_{i+1:02}.txt').write_text(t,encoding='utf8')
 p.render(scale=1.2).to_pil().save(r/'work'/f'page_{i+1:02}.png')
(r/'work/pages.json').write_text(json.dumps(pages,ensure_ascii=False,indent=2),encoding='utf8')
print('PAGES',len(d));print(pages[0]['text']);print('CHARS',sum(len(p['text']) for p in pages))

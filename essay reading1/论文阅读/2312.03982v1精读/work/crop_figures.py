from pathlib import Path
import pypdfium2 as pdfium
import json
r=Path(__file__).resolve().parent.parent
# Boxes measured on inspected 704 x 911 previews; captions excluded.
boxes={
'fig1':(2,(122,57,590,300)),
'fig2':(3,(362,56,650,456)),
'fig3':(4,(158,57,564,300)),
'fig4':(5,(360,57,651,401)),
'fig5':(6,(68,57,646,394)),
'fig6':(7,(362,56,650,321)),
'ed1':(24,(60,55,642,300)),
'ed2':(25,(63,54,646,573)),
'ed3':(26,(62,56,645,479)),
'ed4':(27,(62,55,647,614)),
'ed5':(28,(61,57,645,345)),
'ed6':(29,(74,71,640,502)),
'ed7':(30,(68,57,642,425)),
'ed8':(31,(73,57,644,220)),
'ed9':(32,(78,57,620,590)),
}
d=pdfium.PdfDocument(r/'original.pdf')
for name,(p,box) in boxes.items():
    im=d[p-1].render(scale=3).to_pil();w,h=im.size
    im=im.crop(tuple(round(v*(w/704 if i%2==0 else h/911)) for i,v in enumerate(box)))
    im.save(r/'assets'/f'{name}.png')
(r/'work'/'crop_manifest.json').write_text(json.dumps({k:{'page':p,'box':b,'reference_size':[704,911]} for k,(p,b) in boxes.items()},indent=2),encoding='utf8')
print('Cropped',len(boxes),'figures')

from pathlib import Path
import json,re,pypdfium2 as pdfium
from PIL import Image,ImageOps,ImageDraw
R=Path(r'D:/论文阅读/1208.0928v2精读');vs=json.loads((R/'work/visuals.json').read_text());doc=pdfium.PdfDocument(R/'original.pdf')
for v in vs:
 p=doc[v['page']-1].render(scale=3).to_pil().convert('RGB');b=v['bbox'];im=p.crop(tuple(round(x*3) for x in b));mask=ImageOps.grayscale(im).point(lambda a:255 if a<210 else 0);bb=mask.getbbox()
 if bb:
  pad=9;bb=(max(0,bb[0]-pad),max(0,bb[1]-pad),min(im.width,bb[2]+pad),min(im.height,bb[3]+pad));im=im.crop(bb);v['tight_bbox']=[b[0]+bb[0]/3,b[1]+bb[1]/3,b[0]+bb[2]/3,b[1]+bb[3]/3]
 im.save(R/v['asset']);v['size']=list(im.size)
(R/'work/visuals.json').write_text(json.dumps(vs,indent=2),encoding='utf8')
for start in range(0,len(vs),9):
 out=Image.new('RGB',(1200,3*420),'#e5e7eb');dr=ImageDraw.Draw(out)
 for j,v in enumerate(vs[start:start+9]):
  im=Image.open(R/v['asset']);im.thumbnail((380,380));x=j%3*400;y=j//3*420;out.paste(im,(x,y+25));dr.text((x+10,y+5),f"{v['id']} p{v['page']}",fill='black')
 out.save(R/'work'/f'visual_montage_{start:02}.jpg')
print(len(vs),'visuals')

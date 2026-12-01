from pathlib import Path
from PIL import Image,ImageDraw
r=Path(__file__).resolve().parent.parent
names=[f'fig{i}' for i in range(1,7)]+[f'ed{i}' for i in range(1,10)]
out=Image.new('RGB',(1400,5*450),'#e5e5e5')
for j,name in enumerate(names):
    im=Image.open(r/'assets'/f'{name}.png');im.thumbnail((450,410))
    x=(j%3)*466;y=(j//3)*450
    out.paste(im,(x+(450-im.width)//2,y+25));ImageDraw.Draw(out).text((x+12,y+7),name,fill='black')
out.save(r/'work/crop_contact.png')

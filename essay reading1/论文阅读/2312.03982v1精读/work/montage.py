from PIL import Image,ImageOps,ImageDraw
from pathlib import Path
r=Path(__file__).parent
for name,nums in [('main',range(1,9)),('ed',range(24,33))]:
    out=Image.new('RGB',(1200,((len(nums)+2)//3)*550),'#ddd')
    for j,i in enumerate(nums):
        im=Image.open(r/f'page_{i:02}.png');im.thumbnail((390,515))
        x=(j%3)*400;y=(j//3)*550
        out.paste(im,(x,y+25));ImageDraw.Draw(out).text((x+10,y+5),f'PAGE {i}',fill='black')
    out.save(r/f'montage_{name}.png')

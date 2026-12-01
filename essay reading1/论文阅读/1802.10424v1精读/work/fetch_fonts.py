from pathlib import Path
import re,urllib.request,concurrent.futures
root=Path(__file__).resolve().parent.parent/'vendor'
css=(root/'katex.min.css').read_text(encoding='utf-8')
paths=sorted(set(re.findall(r'fonts/[^)]+?\.woff2',css)))
(root/'fonts').mkdir(exist_ok=True)
def fetch(path):
    urllib.request.urlretrieve('https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/'+path,root/path)
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:list(pool.map(fetch,paths))
urllib.request.urlretrieve('https://cdn.jsdelivr.net/npm/katex@0.16.11/LICENSE',root/'KATEX-LICENSE.txt')
css=re.sub(r',url\([^)]*\.woff\) format\("woff"\),url\([^)]*\.ttf\) format\("truetype"\)','',css)
(root/'katex.min.css').write_text(css,encoding='utf-8')
print('Downloaded',len(paths),'offline KaTeX fonts')

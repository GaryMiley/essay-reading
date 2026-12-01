import json,pathlib,re,html,markdown,shutil,pymupdf
P=pathlib.Path('D:/论文阅读/2110.06902_双语精读');data=json.loads((P/'reader_data.json').read_text(encoding='utf8'));body=data['body'];assets=data['assets'];analysis=(P/'analysis.md').read_text(encoding='utf-8-sig')
# Join paragraphs across PDF column/page boundaries for reading, retaining all original source IDs.
merge={'S004':'S005','S008':'S009','S010':'S011','S013':'S014','S018':'S019','S021':'S022','S023':'S024','S026':'S027','S034':'S035'}
byid={b['id']:b for b in body};skip=set(merge.values());groups=[]
for b in body:
 if b['id'] in skip:continue
 g=dict(b);g['members']=[b]
 if b['id'] in merge:
  n=byid[merge[b['id']]];g['members'].append(n)
  a=b['original'];c=n['original'];g['original']=(a[:-1]+c if a.endswith('-') else a+' '+c)
  g['translation']=b['translation']+n['translation']
  g['translation']=re.sub('〔(?:本句跨栏续接下段。|续上段。|续下页|续右栏)〕','',g['translation'])
  g['commentary']=b.get('commentary','')+'\n\n'+n.get('commentary','')
 if b['id']=='S010':g['original']=g['original'].replace('ad-dressing','addressing')
 g['original']=g['original'].replace('= q RYb/(I6p1/2 −E)', '= √[RYb/(I6p1/2 −E)]')
 groups.append(g)
for a in assets:
 if a['id']=='F001':a['placed_after']='S004'
insert={}
for a in assets:
 # Attach to the end of the group that contains the indicated anchor.
 target=next((g['id'] for g in groups if a['placed_after'] in [b['id'] for b in g['members']]),a['placed_after'])
 insert.setdefault(target,[]).append(a)
index={1:'摘要与引言',2:'理论与资源标度',3:'光谱和单原子实验',4:'双原子实验与卫星谱线',5:'结论、致谢',7:'补充材料：MQDT',8:'MQDT限制与保真度测量',9:'补充材料：动力学模拟',10:'探测映射和经验修正'}
intro='''# 利用离子实跃迁控制碱土类原子光镊阵列中的里德堡激发

**Controlling Rydberg excitations using ion core transitions in alkaline earth atom tweezer arrays**

Alex P. Burgers, Shuo Ma, Sam Saskin, Jack Wilson, Miguel A. Alarcón, Chris H. Greene, Jeff D. Thompson.

来源：用户提供的 arXiv:2110.06902v1，2021-10-13，共10页（正文与文献p.1–6，补充材料p.7–10）。以此版本为翻译依据。机构：Princeton University电气与计算机工程系、物理系；Purdue University物理与天文学系及量子科学与工程研究所。通讯邮箱：jdthompson@princeton.edu。

阅读方式：下方每段按“英文原文—中文翻译—解读”对齐。页码始终指PDF物理页码，补充材料印刷页码另从1开始。解读为阅读者分析；不属于作者原文。复杂公式用原PDF高清裁图保存。文献编号保留作者原有编号，新增相关工作位于文末。

[详细分析](#analysis) · [补充材料](#page7) · [相关工作](analysis.md) · [源PDF](source.pdf) · [三栏阅读版](reader.html)

'''
md=[intro,'## 页码索引\n\n'+' · '.join(f'[p.{p} {v}](#page{p})' for p,v in index.items())+'\n\n']
htmlrows=[];lastpage=0
for g in groups:
 pn=g['page'];ids=[b['id'] for b in g['members']];loc=' / '.join(f"p.{b['page']} {b['id']}" for b in g['members'])
 if pn!=lastpage and pn in index:
  title=f'p.{pn} · {index[pn]}';md.append(f'<a id="page{pn}"></a>\n\n## {title}\n\n');htmlrows.append(f'<h2 id="page{pn}">{title}</h2>');lastpage=pn
 anchors=''.join(f'<a id="{i}"></a>' for i in ids);md.append(anchors+f'\n\n**Source:** {loc}\n\n')
 def cell(t):return t.replace('|','&#124;').replace('\n','<br>')
 md.append('| English original | 中文翻译 | 解释与解读 |\n|---|---|---|\n'+f"| **Original:** {cell(g['original'])} | **中文:** {cell(g['translation'])} | {cell(g.get('commentary',''))} |\n\n")
 def safe(t):return html.escape(t).replace('\n\n','</p><p>').replace('\n','<br>')
 htmlrows.append(f'<article>{anchors}<div class="location">{loc}</div><div class="columns"><section lang="en"><p>{safe(g["original"])}</p></section><section lang="zh"><p>{safe(g["translation"])}</p></section><aside><p>{safe(g.get("commentary",""))}</p></aside></div></article>')
 for a in insert.get(g['id'],[]):
  desc=f"p.{a['page']} {a['id']}；Placed near: {loc}"
  md.append(f'<a id="{a["id"]}"></a>\n\n### {a["title"]}\n\n**Source:** {desc}\n\n![{a["title"]}]({a["asset"]})\n\n')
  if a['original']:md.append(f'**Original caption:** {a["original"]}\n\n')
  md.append(f'**中文图注／公式说明:** {a["translation"]}\n\n')
  htmlrows.append(f'<figure id="{a["id"]}"><h3>{a["title"]}</h3><div class="location">{desc}</div><img src="{a["asset"]}" alt="{a["title"]}"><figcaption><p lang="en">{safe(a["original"])}</p><p>{safe(a["translation"])}</p></figcaption></figure>')
md.append('<a id="analysis"></a>\n\n'+analysis+'\n\n')
# Stable source pointers for reference lists; bibliography metadata retained in its original form.
md.append('## 原文参考文献与补充参考文献\n\n作者姓名、期刊名与卷页号按原文保留，不进行可能损坏检索标识的音译。正文[30]与[35]的实质性说明已在S049、S050提供中英对照。\n\n')
for ident,ref,loc in [('B001',data['refs'],'p.5–6'),('B002',data['supprefs'],'p.10')]:
 md.append(f'<a id="{ident}"></a>\n\n**Source:** {loc} {ident}\n\n'+re.sub(r'\s+(\[\d+\])',r'\n\n\1',ref)+'\n\n')
(P/'paper.md').write_text(''.join(md),encoding='utf8')
# HTML is an offline three-column reading companion; no external JS/fonts are needed.
style='''*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#f5f4f0;color:#202c35;font:16px/1.85 "Segoe UI","Microsoft YaHei",sans-serif}header,main{max-width:1560px;margin:auto;padding:28px 38px}header{padding-top:52px}header h1{font-size:32px;line-height:1.5;max-width:1000px}header .subtitle{color:#546571;font-size:19px}nav{position:sticky;top:0;z-index:2;background:#fcfbf8ed;backdrop-filter:blur(10px);border-block:1px solid #dcdedb;padding:12px 38px;display:flex;gap:22px;flex-wrap:wrap}a{color:#176d79}h2{margin:50px 0 20px;border-bottom:2px solid #bbc9c7;padding-bottom:10px;scroll-margin-top:110px}h3{color:#284f59}article,figure{background:#fff;margin:18px 0;border:1px solid #e0e3df;border-radius:8px;overflow:hidden;scroll-margin-top:110px}.location{font-size:12px;color:#667c7e;background:#eff4f2;padding:7px 18px;letter-spacing:.4px}.columns{display:grid;grid-template-columns:36fr 38fr 26fr}.columns>section,.columns>aside{padding:10px 22px;border-right:1px solid #e6e9e4}.columns>aside{background:#f5f8f4;border:0;font-size:14px;color:#375749}.columns p{margin:12px 0}section[lang=en]{font-family:Georgia,"Times New Roman",serif;font-size:17px;line-height:1.75}.column-head{position:sticky;top:70px;z-index:1;display:grid;grid-template-columns:36fr 38fr 26fr;color:#fff;background:#254953;border-radius:6px}.column-head div{padding:9px 22px}figure{padding:18px 22px}figure img{display:block;max-width:100%;height:auto;margin:15px auto}figcaption{color:#44545e;font-size:14px}#analysis{background:white;padding:25px 35px;border-radius:8px;scroll-margin-top:100px}#analysis h1{font-size:27px}table{border-collapse:collapse;width:100%;font-size:14px;display:block;overflow:auto;margin:20px 0}th,td{border:1px solid #d7dfdc;padding:10px 13px;text-align:left;min-width:105px}th{background:#eaf1ee}blockquote{border-left:3px solid #528c8b;padding:8px 20px;background:#f5f8f6;margin:20px 0}.bibliography{font-size:14px;color:#52636b;overflow-wrap:anywhere}.guide{border-left:4px solid #518e88;padding:10px 20px;background:white}footer{padding:30px;text-align:center;color:#63746c}@media(max-width:950px){header,main{padding:22px 16px}.columns{grid-template-columns:1fr}.columns>section,.columns>aside{border:0;border-bottom:1px solid #ddd}.column-head{display:none}nav{position:static;padding:10px 16px}#analysis{padding:15px}header h1{font-size:25px}}@media print{nav,.column-head{position:static}body{background:white}article,figure{break-inside:avoid}header,main{padding:10px}.columns{grid-template-columns:36fr 38fr 26fr}}'''
nav='<nav><a href="#page1">全文对照</a><a href="#page7">补充材料</a><a href="#analysis">详细分析与相关工作</a><a href="paper.md">Markdown</a><a href="source.pdf">源PDF</a></nav>'
refshtml=markdown.markdown(re.sub(r'\s+(\[\d+\])',r'\n\n\1',data['refs'])+'\n\n'+re.sub(r'\s+(\[\d+\])',r'\n\n\1',data['supprefs']))
page='<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>离子实控制里德堡激发｜中英对照精读</title><style>'+style+'</style></head><body><header><div>ARXIV:2110.06902v1 · 2021-10-13 · 全文＋补充材料</div><h1>利用离子实跃迁控制碱土类原子<br>光镊阵列中的里德堡激发</h1><p class="subtitle">Controlling Rydberg excitations using ion core transitions in alkaline earth atom tweezer arrays</p><p>Alex P. Burgers · Shuo Ma · Sam Saskin · Jack Wilson · Miguel A. Alarcón · Chris H. Greene · Jeff D. Thompson</p><p>Princeton University / Purdue University · 普林斯顿大学／普渡大学</p><div class="guide">左栏保留英文原文，中栏提供中文翻译，右栏解释物理、公式与证据边界。图表和原公式嵌入对应段落附近。详细分析、标度推导和6项相关工作位于文末。所有页码均指源PDF物理页码。</div></header>'+nav+'<main><div class="column-head"><div>ENGLISH ORIGINAL</div><div>中文翻译</div><div>解释与解读</div></div>'+''.join(htmlrows)+'<div id="analysis">'+markdown.markdown(analysis,extensions=['tables','fenced_code'])+'</div><h2>原文参考文献</h2><div class="bibliography">'+refshtml+'</div></main><footer>以用户提供的v1为依据 · 原文与阅读者分析分栏呈现 · 源位置见各段S编号</footer></body></html>'
(P/'reader.html').write_text(page,encoding='utf8')
shutil.copy2(r'C:/Users/31329/Desktop/2110.06902v1.pdf',P/'source.pdf')
# Update source map with readable groups, bibliographic anchors and metadata.
sm=json.loads((P/'source_map.json').read_text(encoding='utf8'));sm['reading_groups']=[{'anchor':g['id'],'source_blocks':[b['id'] for b in g['members']]} for g in groups];sm['assets']=assets;sm['bibliography']=[{'id':'B001','pages':[5,6],'original':data['refs']},{'id':'B002','pages':[10],'original':data['supprefs']}];(P/'source_map.json').write_text(json.dumps(sm,ensure_ascii=False,indent=2),encoding='utf8')
print('reader groups',len(groups),'MD bytes',(P/'paper.md').stat().st_size,'HTML bytes',(P/'reader.html').stat().st_size)

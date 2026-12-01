from pathlib import Path
import json,re,html,shutil,hashlib
import build_reader as b
ROOT=Path(__file__).parent
# In Markdown tables a ket's vertical bar must not create extra columns.
for filename in ['analysis.md','related_work.md','translation_notes.md']:
    source=(ROOT/filename).read_text(encoding='utf-8')
    fixed=[]
    for line in source.splitlines():
        if line.startswith('|') and not re.match(r'^\|[\s:|\-]+\|$',line):
            cells=re.split(r'\s+\|\s+',line.strip().strip('|').strip())
            line='| '+' | '.join(c.replace('|','∣') for c in cells)+' |'
        fixed.append(line)
    (ROOT/filename).write_text('\n'.join(fixed)+'\n',encoding='utf-8')
blocks=json.loads((ROOT/'blocks.json').read_text(encoding='utf-8'))
assets=json.loads((ROOT/'asset_map.json').read_text(encoding='utf-8'))
titles=(ROOT/'ref_titles_zh.txt').read_text(encoding='utf-8').strip().splitlines()
refs=[s.strip() for s in re.split(r'(?=\[\d+\])',b.clean(b.refs_all)) if s.strip()]
assert len(refs)==len(titles)==82,(len(refs),len(titles))
refblocks=[]
for i,(original,title) in enumerate(zip(refs,titles),1):
    p=next(p for p in range(23,27) if re.search(r'\['+str(i)+r'\]',b.pages[p-1]))
    refblocks.append(dict(id=f'R{i:03}',page=p,type='reference',original=original,translation=f'[{i}] 标题译名：{title}。作者、期刊、出版信息及链接按左栏英文保留。',note='论文原有参考文献。'+('与 [52] 重复，按原文保留。' if i==72 else '')))

# Place visual evidence beside the first substantive explanation, not at an unrelated page break.
targets={'F001':(4,'developing'),'F002':(6,'be detected'),'F003':(9,'where C'),'F004':(10,'The circuit'),'F005':(12,'An encoder'),'F006':(14,'Figure 6'),'F007':(17,'5.1.'),'F008':(17,'5.2.'),'F009':(18,'Figure 9a'),'F010':(19,'5.3.'),'T001':(7,'Figure 2 shows'),'T002':(9,'where C'),'T003':(13,'single-qubit'),'T004':(16,'Table 4'),'AFC1':(27,'C.1.'),'AFC2':(28,'C.2.'),'AFC3':(28,'C.3.'),'AFC4':(28,'C.3.'),'AFC5':(28,'C.4.')}
for a in assets:
    p,m=targets[a['id']]
    target=next(x for x in blocks if x['page']==p and x['marker'].startswith(m))
    a['placed_near']=target['id']

metadata=dict(title='Quantum Error Correction: An Introductory Guide',title_zh='量子纠错：入门指南',author='Joschka Roffe',affiliation='Department of Physics & Astronomy, University of Sheffield, Sheffield, S3 7RH, United Kingdom',affiliation_zh='英国谢菲尔德大学物理与天文学系',contact='j.roffe@sheffield.ac.uk',arxiv='1907.11157v1',source_file=str(b.SOURCE),pages=29,date_pdf='2019-07-26',date_arxiv='2019-07-25',prepared='2026-10-26',source_sha256=hashlib.sha256(b.SOURCE.read_bytes()).hexdigest())
captions=[dict(id=a['caption_id'],page=a['page'],type='caption',original=a['original'],translation=a['translation'],parent=a['id']) for a in assets if 'caption_id' in a]
def source_order(x):
    try:
        marker=f'[{int(x["id"][1:])}]' if x['type']=='reference' else x['original'][:50]
        offset=b.position(b.pages[x['page']-1],marker)
    except ValueError:offset=100000
    return x['page'],offset
ordered_blocks=sorted(blocks+refblocks+captions,key=source_order)
for index,x in enumerate(ordered_blocks,1):
    x['reading_order_index']=index
    x['source_pointer']=f"p.{x['page']} {x['id']}"
source_map=dict(metadata=metadata,blocks=ordered_blocks,visuals=assets,equations=list(b.EQ_META.values()),footnotes=[dict(id='N001',page=4,original='For a more detailed definition of the Pauli group, and details of the Pauli notation used in this review, see appendix B.',translation='Pauli 群的更详细定义和本文采用的 Pauli 记号见附录 B。')],page_index=[dict(page=p,blocks=[x['id'] for x in ordered_blocks if x['page']==p],original_page=f'assets/page{p:02}.png') for p in range(1,30)],coverage=dict(body_blocks=113,references=82,figures=10,tables=4,equations=56,appendix_circuits=5,source_pages=29,untranslated_blocks=0,skipped_body_pages=[]))
(ROOT/'source_map.json').write_text(json.dumps(source_map,ensure_ascii=False,indent=2),encoding='utf-8')

terms=[('quantum error correction','量子纠错','不读取未知逻辑内容而恢复信息'),('physical / logical qubit','物理／逻辑量子比特','多个物理系统共同编码一个或多个逻辑自由度'),('codespace','码空间','全部稳定子的共同 +1 本征空间'),('stabilizer / generator','稳定子／生成元','约束与其独立生成集合'),('syndrome','综合征','稳定子测量结果组成的经典比特串'),('code distance','码距','最小非平凡逻辑 Pauli 权重'),('weight / support','权重／支撑','非 I 作用数／位置集合'),('decoder','解码器','由综合征估计恢复的经典程序'),('degeneracy','简并性','不同物理错误可以具有等价逻辑作用'),('threshold','阈值','指定噪声、电路、解码器下的可扩展抑错分界'),('fault tolerance','容错','控制电路故障传播、保持可恢复能力'),('postselection','后选择','按测量结果保留部分运行样本'),('transversal gate','横向门','限制故障跨码块传播的门结构'),('magic state','魔态','补充非 Clifford 计算资源'),('lattice surgery','晶格手术','通过合并／分裂码片进行逻辑操作'),('qLDPC','量子低密度奇偶校验码','校验与比特的关联度受限；不自动保证几何局域')]
sections=[('Abstract',1,'摘要与引言'),('Section2',2,'从经典到量子'),('Section3',5,'冗余与测量'),('Section4',10,'稳定子码'),('Section5',16,'表面码'),('Section6',19,'实践考虑'),('Section7',22,'展望与总结'),('References',23,'参考文献'),('Appendices',26,'附录 A–D')]

def visual_md(a):
    caption_anchor=f'<a id="{a["caption_id"]}"></a>\n' if 'caption_id' in a else ''
    return f'''\n<a id="{a['id']}"></a>\n### {a['title']}\n\n**Placed near:** {a['placed_near']}  \n**Source:** p.{a['page']} {a.get('caption_id',a['id'])}\n\n![{a['title']}]({a['asset']})\n\n{caption_anchor}**Original caption:** {a['original']}\n\n**中文图注:** {a['translation']}\n\n**Reading note:** {a['note']}\n'''

md=['# 量子纠错：入门指南｜全文中英文对照与旁注\n',f"作者：Joschka Roffe；英国谢菲尔德大学物理与天文学系。\n\n英文题名：*{metadata['title']}*。源版本：1907.11157v1，29 页。联系邮箱：{metadata['contact']}。\n\n[三栏阅读版](reader.html) · [详细解读](analysis.md) · [相关工作](related_work.md) · [翻译与校勘](translation_notes.md) · [原始 PDF](source.pdf)\n",'本稿完整翻译论文正文与附录；公式以原图为准。**解释、推导和勘误均为阅读稿补充，不是原文。** 2019 年的实验和资源预测保留其历史语境。\n','## 页码索引\n',' · '.join(f'[p.{p}](#page{p})' for p in range(1,30))+'\n']
for p in range(1,30):
    md.append(f'\n<a id="page{p}"></a>\n## PDF 第 {p} 页\n\n[查看原始页](assets/page{p:02}.png)\n')
    local=[x for x in blocks if x['page']==p]
    for x in local:
        md.append(f'''\n<a id="{x['id']}"></a>\n**Source:** p.{p} {x['id']}\n\n**Original:** {x['original']}\n\n**中文:** {x['translation']}\n\n**解释与解读:** {x['note']}\n''')
        for eq in dict.fromkeys(x['equation_ids']):
            md.append(f"\n<a id=\"E{eq}\"></a>\n**原版公式 ({eq})，p.{p}：**\n\n![原版公式 ({eq})]({b.EQ_META[eq]['asset']})\n")
        for a in assets:
            if a['placed_near']==x['id']:md.append(visual_md(a))
    for r in refblocks:
        if r['page']==p:
            md.append(f"\n<a id=\"{r['id']}\"></a>\n**Source:** p.{p} {r['id']}\n\n**Original:** {r['original']}\n\n**中文:** {r['translation']}\n")
md.extend(['\n## 术语表\n','| English | 中文 | 说明 |\n|---|---|---|\n'+'\n'.join('| '+' | '.join(t)+' |' for t in terms),'\n## 阅读提示与延伸\n\n两比特检测码展示测量为什么不破坏逻辑信息；三比特码展示综合征如何定位受限错误；四比特码展示一般 Pauli 检测；Shor 码展示简并恢复；表面码将其转换成局域几何构造。完整推导、局限与比较见 [详细解读](analysis.md) 和 [相关工作](related_work.md)。\n'])
(ROOT/'paper.md').write_text('\n'.join(md),encoding='utf-8')

esc=html.escape
def inline(s):
    s=esc(s)
    s=re.sub(r'\[([^\]]+)\]\((https?://[^\s)]+|[^\s)]+\.md)\)',r'<a href="\2">\1</a>',s)
    s=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s)
    return s
def md_html(t):
    out=[]; table=[]; para=[]; inlist=False
    def flush():
        if para:out.append('<p>'+inline(' '.join(para))+'</p>');para.clear()
    def flushtable():
        if not table:return
        rows=[x for x in table if not re.match(r'^\|[\s:|\-]+\|$',x)]
        out.append('<div class="table-scroll"><table>')
        for i,row in enumerate(rows):
            tag='th' if i==0 else 'td';out.append('<tr>'+''.join(f'<{tag}>{inline(c.strip())}</{tag}>' for c in re.split(r'\s+\|\s+',row.strip().strip('|').strip()))+'</tr>')
        out.append('</table></div>');table.clear()
    for line in t.splitlines():
        if line.startswith('|'):flush();table.append(line);continue
        flushtable()
        if not line.strip():flush();continue
        if line.startswith('#'):
            flush();level=min(len(line)-len(line.lstrip('#')),4);out.append(f'<h{level}>'+inline(line.lstrip('#').strip())+f'</h{level}>');continue
        if re.match(r'^\d+\. ',line):
            flush();out.append('<p class="exercise">'+inline(line)+'</p>');continue
        para.append(line)
    flush();flushtable();return '\n'.join(out)

def visual_html(a):
    return f'''<figure id="{a['id']}" class="visual"><figcaption><b>{a['title']}</b><span>源 p.{a['page']} · {a.get('caption_id',a['id'])} · 配于 {a['placed_near']}</span></figcaption><a href="{a['asset']}" target="_blank"><img src="{a['asset']}" loading="lazy" alt="{a['title']}"></a><div class="visual-text"><p lang="en">{esc(a['original'])}</p><p>{esc(a['translation'])}</p><aside>{esc(a['note'])}</aside></div></figure>'''

content=[]
for p in range(1,30):
    content.append(f'<section class="page" id="page{p}" data-page="{p}"><div class="page-title"><h2>PDF 第 {p} 页</h2><a href="source.pdf#page={p}" target="_blank">核对 PDF</a><details><summary>原始页图</summary><img loading="lazy" src="assets/page{p:02}.png" alt="原始 PDF 第 {p} 页"></details></div>')
    for x in [x for x in blocks if x['page']==p]:
        eqs=''.join(f'<a class="equation" id="E{n}" href="{b.EQ_META[n]["asset"]}" target="_blank"><span>原版公式 ({n})</span><img loading="lazy" src="{b.EQ_META[n]["asset"]}" alt="公式 ({n})"></a>' for n in dict.fromkeys(x['equation_ids']))
        content.append(f'''<article class="parallel" id="{x['id']}"><div class="loc"><a href="#{x['id']}">{x['id']}</a><span>p.{p}</span></div><div class="en" lang="en"><p>{esc(x['original'])}</p>{eqs}</div><div class="zh"><p>{esc(x['translation'])}</p></div><aside class="note"><span class="note-label">解释与解读</span><p>{esc(x['note'])}</p></aside></article>''')
        content.extend(visual_html(a) for a in assets if a['placed_near']==x['id'])
    for x in [r for r in refblocks if r['page']==p]:
        content.append(f'<article class="parallel reference" id="{x["id"]}"><div class="loc">{x["id"]}</div><div class="en" lang="en"><p>{inline(x["original"])}</p></div><div class="zh"><p>{esc(x["translation"])}</p></div><aside class="note"><p>{esc(x["note"])}</p></aside></article>')
    content.append('</section>')

css='''
:root{--ink:#152e41;--muted:#516775;--paper:#fff;--bg:#edf3f7;--blue:#17617b;--line:#d6e1e7;--note:#f0f7fa;--accent:#9d4f24;--size:17px}*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:135px}body{margin:0;color:var(--ink);background:var(--bg);font:var(--size)/1.8 'Microsoft YaHei','Noto Sans CJK SC',sans-serif}a{color:var(--blue);text-underline-offset:3px}button,input,select{font:inherit}button,select{padding:5px 10px;border:1px solid #9ab5c3;border-radius:5px;color:var(--ink);background:white;cursor:pointer}button:hover{background:#e3f2f7}a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible,summary:focus-visible{outline:3px solid #d58342;outline-offset:3px}.shell{max-width:1740px;margin:auto;padding:0 34px}.masthead{padding:48px 0 24px;max-width:1080px}.masthead h1{font:600 clamp(28px,3vw,46px)/1.35 'Cambria','Microsoft YaHei',serif;letter-spacing:-.5px;margin:10px 0}.masthead .english-title{font:24px/1.4 Cambria,Georgia,serif;color:var(--blue);margin:0}.masthead .meta{font-size:14px;color:var(--muted)}.masthead p{margin:12px 0}.controls{position:sticky;top:0;background:#edf3f7f5;border-bottom:1px solid #c4d4df;backdrop-filter:blur(12px);z-index:5;padding:10px 0}.toolbar{display:flex;gap:9px;align-items:center;flex-wrap:wrap}.toolbar input{width:260px;padding:5px 10px;border:1px solid #9ab5c3;border-radius:5px}.toolbar label{font-size:14px}nav{display:flex;gap:20px;flex-wrap:wrap;font-size:14px;margin-top:5px}.column-head{display:grid;grid-template-columns:1.05fr 1.05fr .72fr;gap:26px;padding:7px 22px 0 68px;font-size:14px;color:var(--muted)}.page{margin:32px 0;background:var(--paper);border:1px solid var(--line);border-radius:10px;overflow:clip}.page-title{padding:18px 24px;display:flex;align-items:center;gap:22px;background:#e3edf3;flex-wrap:wrap}.page-title h2{font-size:22px;margin:0}.page-title a,.page-title summary{font-size:14px}.page-title details[open]{width:100%}.page-title details>img{width:min(100%,750px);display:block;margin:12px auto}.parallel{position:relative;display:grid;grid-template-columns:1.05fr 1.05fr .72fr;gap:26px;padding:25px 22px 25px 68px;border-top:1px solid var(--line);scroll-margin-top:145px}.parallel p{margin:0 0 13px;overflow-wrap:anywhere}.loc{position:absolute;top:8px;left:9px;font:11px/1.6 'Microsoft YaHei',sans-serif;color:var(--muted);display:flex;flex-direction:column}.en{font:calc(var(--size) + 1px)/1.7 Cambria,Georgia,'Times New Roman',serif;min-width:0}.zh{min-width:0}.note{font-size:calc(var(--size) - 2px);background:var(--note);padding:14px 16px;align-self:start;border-left:3px solid #7faec0;min-width:0}.note-label{display:block;color:#406b7d;font-size:12px;margin-bottom:7px}.note p{margin:0}.equation{display:block;margin:15px -8px 10px;background:white}.equation span{font:12px/1.5 'Microsoft YaHei',sans-serif;color:var(--muted)}.equation img{width:100%;height:auto;display:block}.visual{padding:22px 28px;margin:0;border-top:1px solid var(--line);background:#fcfdfe;scroll-margin-top:145px}.visual figcaption{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;margin-bottom:16px}.visual figcaption span{font-size:12px;color:var(--muted)}.visual>a{display:block;text-align:center}.visual>a img{max-width:min(100%,960px);max-height:650px;object-fit:contain;background:white}.visual-text{display:grid;grid-template-columns:1.05fr 1.05fr .72fr;gap:26px;margin-top:16px;font-size:15px}.visual-text [lang=en]{font-family:Cambria,Georgia,serif}.visual-text p{margin:0}.visual-text aside{color:#426677}.supplement{background:white;padding:30px 42px;margin:32px 0;border:1px solid var(--line);border-radius:10px}.supplement>h1{font-size:28px}.supplement h2{font-size:23px;margin:28px 0 12px}.supplement h3{font-size:20px}.supplement p{max-width:1050px}.table-scroll{overflow:auto}table{border-collapse:collapse;width:100%;font-size:15px;line-height:1.75;margin:20px 0}td,th{padding:12px 15px;border:1px solid var(--line);text-align:left;vertical-align:top}th{background:#e6f0f5}.reference{font-size:14px}.reference .en{font-size:15px}.no-en .parallel{grid-template-columns:1.5fr 1fr}.no-en .parallel>.en{display:none}.no-en .column-head{grid-template-columns:1.5fr 1fr}.no-en .column-head .label-en{display:none}.filtered-out{display:none!important}.hit{background:#fff2c4}.footer{padding:25px 0 45px;font-size:14px;color:var(--muted)}#result{font-size:13px;color:var(--muted)}.toplink{position:fixed;right:18px;bottom:18px;background:#17617b;color:white;padding:8px 13px;border-radius:6px;text-decoration:none}.reading-mode .note{background:#f0f7fa} @media(min-width:1700px){.shell{padding:0 45px}}@media(max-width:1100px){.parallel{grid-template-columns:1fr 1fr}.note{grid-column:1/-1}.column-head{grid-template-columns:1fr 1fr}.column-head span:last-child{display:none}.visual-text{grid-template-columns:1fr 1fr}.visual-text aside{grid-column:1/-1}}@media(max-width:720px){.shell{padding:0 12px}.masthead{padding:25px 7px 15px}.masthead .english-title{font-size:19px}.column-head{display:none}.controls{position:relative}.toolbar input{width:100%}nav{gap:9px 16px}.parallel,.no-en .parallel{grid-template-columns:1fr;padding:35px 18px 20px;gap:12px}.loc{top:5px;left:18px;flex-direction:row;gap:10px}.note{grid-column:auto}.en{border-bottom:1px dashed #c6d5dd;padding-bottom:12px}.visual{padding:18px}.visual-text{grid-template-columns:1fr}.visual-text aside{grid-column:auto}.supplement{padding:20px}.page{margin:20px 0}.page-title{padding:12px 18px}.page-title h2{font-size:19px}.toplink{font-size:12px}}@media print{body{background:white;font-size:11px}.controls,.toplink,.page-title details,.masthead .meta a{display:none}.shell{max-width:none;padding:0}.masthead{padding-top:0}.page,.supplement{border:0;margin:0;border-radius:0;overflow:visible}.parallel{gap:15px;padding:15px 5px 15px 40px;break-inside:avoid}.visual{break-inside:avoid}.supplement{page-break-before:always;padding:10px}a{color:inherit}.page-title{padding:10px 0}.note{font-size:10px}html{scroll-behavior:auto}}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
'''
css+='\n.equation{margin:15px 0 10px}.supplement p{overflow-wrap:anywhere}.page-title details>img{height:auto}\n'
script='''
const qs=s=>document.querySelector(s);let searchTimer;
function runSearch(){const term=qs('#search').value.trim().toLowerCase();let n=0;document.querySelectorAll('.parallel').forEach(el=>{let hit=!term||el.textContent.toLowerCase().includes(term);el.classList.toggle('filtered-out',!hit);if(hit)n++});document.querySelectorAll('.visual').forEach(el=>el.classList.toggle('filtered-out',!!term&&!el.textContent.toLowerCase().includes(term)));qs('#result').textContent=term?`找到 ${n} 个对照块`:'113 个正文块 · 82 条参考文献'}
qs('#search').addEventListener('input',()=>{clearTimeout(searchTimer);searchTimer=setTimeout(runSearch,180)});
qs('#toggle-en').addEventListener('click',()=>{let hidden=document.body.classList.toggle('no-en');qs('#toggle-en').textContent=hidden?'显示英文':'隐藏英文';qs('#toggle-en').setAttribute('aria-pressed',String(hidden))});
qs('#font-up').addEventListener('click',()=>{let n=parseInt(getComputedStyle(document.documentElement).getPropertyValue('--size'));document.documentElement.style.setProperty('--size',Math.min(n+1,23)+'px')});
qs('#font-down').addEventListener('click',()=>{let n=parseInt(getComputedStyle(document.documentElement).getPropertyValue('--size'));document.documentElement.style.setProperty('--size',Math.max(n-1,14)+'px')});
qs('#jump').addEventListener('change',e=>{qs('#search').value='';runSearch();location.hash=e.target.value});
qs('#print').addEventListener('click',()=>window.print());
'''
supplements=''.join(f'<section class="supplement" id="{id}">{md_html((ROOT/file).read_text(encoding="utf-8"))}</section>' for id,file in [('analysis','analysis.md'),('related','related_work.md'),('notes','translation_notes.md')])
termshtml='<section class="supplement" id="terms"><h1>术语表</h1><div class="table-scroll"><table><tr><th>英文</th><th>中文</th><th>解释</th></tr>'+''.join('<tr>'+''.join('<td>'+esc(c)+'</td>' for c in row)+'</tr>' for row in terms)+'</table></div></section>'
doc=f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>量子纠错：入门指南｜中英对照精读</title><style>{css}</style></head><body><div class="shell" id="top"><header class="masthead"><p class="english-title">Quantum Error Correction: An Introductory Guide</p><h1>量子纠错：入门指南</h1><p class="meta">Joschka Roffe · University of Sheffield · arXiv:1907.11157v1 · 29 页 · 2019</p><p>沿着原文，从最小检测码读到表面码。左栏核对英文，中栏阅读全文翻译，右栏理解推导与适用条件。</p><p class="meta">完整包含摘要、正文、图表、附录与参考文献。旁注和后续工作为阅读稿补充。公式采用原 PDF 裁图。<a href="source.pdf" target="_blank">打开原始 PDF</a> · <a href="paper.md">Markdown 版</a></p></header></div><div class="controls"><div class="shell"><div class="toolbar"><label for="jump">页码</label><select id="jump">{''.join(f'<option value="page{p}">p.{p}</option>' for p in range(1,30))}</select><input id="search" type="search" aria-label="搜索全文中英文对照" placeholder="搜索英文、中文或公式编号"><button id="toggle-en" aria-pressed="false">隐藏英文</button><button id="font-down" aria-label="减小字号">字号 −</button><button id="font-up" aria-label="增大字号">字号 ＋</button><button id="print">打印</button><span id="result">113 个正文块 · 82 条参考文献</span></div><nav aria-label="阅读导航"><a href="#page1">全文对照</a><a href="#page10">稳定子码</a><a href="#page16">表面码</a><a href="#page26">附录</a><a href="#analysis">详细解读</a><a href="#related">相关工作</a><a href="#notes">勘误与说明</a><a href="#terms">术语表</a></nav><div class="column-head"><span class="label-en">英文原文 / Original</span><span>中文翻译</span><span>解释、推导与校勘</span></div></div></div><main class="shell">{''.join(content)}{termshtml}{supplements}</main><footer class="shell footer">基于用户提供的 v1 PDF 制作。外部文献链接核对日期 2026-10-26。英文提取存在少量字体／空格异常时，以原版公式和原始页为准。</footer><a class="toplink" href="#top">回到顶部</a><script>{script}</script></body></html>'''
from PIL import Image
def image_dimensions(m):
    tag=m.group(0);src=re.search(r'src="([^"]+)"',tag).group(1)
    with Image.open(ROOT/src) as im: w,h=im.size
    return tag[:-1]+f' width="{w}" height="{h}">'
doc=re.sub(r'<img\b[^>]*>',image_dimensions,doc)
(ROOT/'reader.html').write_text(doc,encoding='utf-8')
shutil.copyfile(b.SOURCE,ROOT/'source.pdf')
(ROOT/'README.md').write_text('''# 1907.11157v1 精读包

建议先打开 **reader.html**：左英文、中翻译、右解读，可搜索、调字号、按页跳转，离线可用。

- paper.md：全文中英文对照、图表、公式与旁注。
- analysis.md：详细分析和关键推导。
- related_work.md：12 篇基础及后续工作的对应阅读路线。
- translation_notes.md：原文勘误、翻译范围及提取限制。
- source_map.json：稳定来源 ID、页码、图表及公式元数据。
- source.pdf：用户提供的原始 v1 副本。
- assets/：10 幅主图、4 张表、56 个公式、5 个附录电路及 29 页原始页图。

编号 S 是正文对照块，R 是原文参考文献，F/T 是图表，C 是图注，E 是公式。右栏为补充解释，不属于论文作者原话。将整个文件夹一起移动，图片链接才能保持有效。
''',encoding='utf-8')
print('Published',len(blocks),'body blocks;',len(refblocks),'references;',len(assets),'visuals')

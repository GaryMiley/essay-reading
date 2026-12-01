from pathlib import Path
import shutil
R=Path(__file__).resolve().parent.parent
old=R.parent/'1802.10424v1精读'
shutil.copytree(old/'vendor',R/'vendor',dirs_exist_ok=True)
p=R/'work/content.py'
s=p.read_text(encoding='utf-8').replace("''','","''',r'")
p.write_text(s,encoding='utf-8')
s=(old/'work/render.cjs').read_text(encoding='utf-8')
s=s.replace('1802.10424v1','0905.2794v4')
s=s.replace('arXiv:0905.2794v4，2018-02-28 · Physical Review A 97, 053803 (2018)','arXiv:0905.2794v4 · Reports on Progress in Physics 76, 076001 (2013) · 本地PDF 41页')
s=s.replace('覆盖全文9页、37个正文/公式/附录块、9张图及双语图注、全部57条原参考文献，并附9篇精选相关工作。所有页码指原PDF。公式已离线排版。','覆盖本地全文41页、189个正文/公式段落组、24张图、9张表及双语图注、157条原参考文献题名翻译，并附11篇精选相关工作。所有页码指本地原PDF。中文公式已离线排版；英文抽取中的数学上下标和分数可能展平，可点击每段“原页图像”核对。')
s=s.replace('原参考文献57条','原参考文献157条').replace('展开全部57条中英文条目','展开全部157条中英文条目')
s=s.replace('57条原v1条目完整保留；中文对应题名或技术注释。[35]是私人交流，[55]是当时的筹备中工作，不将它们伪装为已发表论文。','157条按本地原稿保留，中文对应题名；作者、期刊与卷页以英文为准。原书目存在可能的出版信息混淆，未静默更改；经独立核实的精选工作见上方分析。')
s=s.replace('例如 S019、Doppler、假阴性','例如 S060、syndrome、阈值')
s=s.replace('${b.id}</a></div><div class="triple">','${b.id}</a> <a href="assets/pages/p${String(parseInt(b.page)).padStart(2,"0")}.jpg" target="_blank">原页图像</a></div><div class="triple">')
s=s.replace('${md(b.explanation)}</aside>','${md(b.explanation||"本段为论述衔接，请结合本节相邻旁注和下方深度分析。")}</aside>')
s=s.replace('原图均来自你提供的PDF；点击图片可查看原尺寸。','原图与表格均来自你提供的PDF；点击可查看原尺寸。')
s=s.replace('所有正文、分析和原图','所有正文、分析和原图')
# Allow narrow English columns to wrap long extracted expressions; retain internal formula scroll.
s=s.replace('.english{font-family:', '.english{overflow-wrap:anywhere;font-family:')
# Keep all original page images accessible without placing 41 pages into the main reading flow.
s=s.replace('<a href="#references">原参考文献157条</a>','<a href="#references">原参考文献157条</a><a href="assets/pages/p30.jpg" target="_blank">p.30 全页图17原稿</a>')
(R/'work/render.cjs').write_text(s,encoding='utf-8')
s=(old/'work/visual_check.cjs').read_text(encoding='utf-8')
s=s.replace('#S019','#S060').replace('S034','S189').replace('#S034','#S189')
(R/'work/visual_check.cjs').write_text(s,encoding='utf-8')
print('Renderer and offline assets prepared')

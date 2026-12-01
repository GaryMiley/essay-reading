import json,re,html,base64,pathlib,fitz,markdown,zipfile
from PIL import Image, ImageChops, ImageOps
O=pathlib.Path(__file__).parent
P=fitz.open(r'C:/Users/31329/Desktop/毕业论文/毕业论文开题/文献/1905.05721v3.pdf')
B={x['id']:x for x in json.loads((O/'blocks.json').read_text(encoding='utf8'))}
Z=json.loads((O/'translations.json').read_text(encoding='utf8'))
def ids(a,b):return [f'S{i:03}' for i in range(a,b+1)]
def clean(s):
    s=s.replace('ﬀ','ff').replace('ﬁ','fi').replace('ﬂ','fl').replace('Schr¨odinger','Schrödinger')
    s=s.replace('\f\fAN\n\x0b','|ĀN⟩').replace('\f\fA20\n\x0b','|Ā20⟩')
    s=re.sub(r'([a-zA-Z])-\n([a-zA-Z])',r'\1\2',s)
    s=re.sub(r'[\x00-\x1f]+',' ',s)
    return re.sub(r'\s+',' ',s).strip()
def crop(name,page,box):
    path=O/'assets'/f'{name}.png'
    P[page-1].get_pixmap(matrix=fitz.Matrix(2,2),clip=fitz.Rect(box)).save(str(path))
    im=Image.open(path).convert('RGB')
    mask=ImageChops.difference(im,Image.new('RGB',im.size,'white')).convert('L').point(lambda v:255 if v>35 else 0)
    bounds=mask.getbbox()
    if bounds: ImageOps.expand(im.crop(bounds),border=8,fill='white').save(path)
    return f'assets/{name}.png'
records=[]
notes={
'S004':'主张包含“制备、认证、操控”三部分；20指量子比特数。应用前景并非已经完成的计量或纠错实验。',
'S005':'F>0.5认证真正N体纠缠。只看计算基布居无法区分GHZ与经典混合；下文必须测非对角相干元。',
'S009':'Ω提供构型间耦合，Δ控制激发倾向，局域δ选择目标子空间。本文直接以短寿命里德堡态作为|1⟩。',
'S019':'V和Ω均以角频率计。强阻塞限制相邻11构型，但不是把所有长程相互作用都删除。',
'S044':'看B图：边缘能移抬高竞争构型；灰线不在初态可达的对称扇区。末端严格零驱动时应注意目标态简并，不能单凭经典能量证明相干叠加。',
'S045':'开放边界下，具有最大激发数的构型有N/2+1个；例如N=4还有1001，所以需要额外的边界选择。',
'S046':'边缘δ为负，与哈密顿量−Δᵢnᵢ结合后使边缘激发更昂贵。原文“third site”与下标4,N−3的表述不一致，复现时须核实；详见翻译说明。',
'S068':'A只证明目标布居；C提供相干证据。橙色数据已修正探测误判，蓝色为原始值。',
'S069':'交错场使两个目标分量能量差达Nℏδ，因此相位速度正比N。读出旋转把相位变成可测宇称。',
'S071':'探测误差修正有独立标定依据。20个原子的联合读出误差可显著大于单原子误差，不能把橙柱当作未经模型处理的直接频数。',
'S074':'最高Nδ频率振荡是全局相干的证据。远端Bell对需要相干解除中间原子的纠缠，直接忽略中间原子不能得到纯Bell对。',
'S089':'重点比较橙圆与蓝菱形的差距：已建模噪声不能解释全部实验损失。灰区表示读出可认证范围的限制，不是制备态物理上不允许达到的区域。',
'S092':'核算：(0.729+0.481)/2=0.605。阵列两端“远距”指同一原子阵列内的分离，不代表已实现跨实验室通信。',
'S093':'改进并非保证每一时刻更接近基态，而是利用中途激发后回收来改善有限时间的最终态。电路时间比较不是严格速度极限证明。',
'S109':'已经修正探测错分；没有修正相互作用导致的分析旋转损失。这是保真度仍称下界的原因。',
'S110':'1/√N依赖近静态、独立频移噪声的模型，不是所有噪声下的普适规律。详见analysis.md的推导。',
'S134':'这一步相当于把全局纠缠资源重新集中到两端，而不是先测掉中间原子并后选择成功事件。',
'S137':'基态超精细编码在本文是扩展方案，不能写成本实验已实现的长期存储结果。',
'S143':'这里双光子公式中的Δ是中间态失谐，与正文扫描的有效双光子失谐要按上下文区分。前馈校正是把优化波形真实施加到原子的关键。',
'S145':'FoM是评价指标。RedCRAB是最优控制算法的远程实现，不是另一种物理相互作用。',
'S146':'循环既可接数值模拟，也可接实验；本文实际只接了数值模拟，即开环优化。',
'S147':'随机傅里叶基降低优化维数；Γ约束端点。算法搜索更好的候选波形，并不自动提供当前约束下的全局最优证明。',
'S155':'各N独立优化但都固定为1.1 μs，便于公平比较。图示曲线不是可直接使用的精确数值波形文件。',
'S156':'正文对未来闭环稳健性的说法是展望；真实闭环仍取决于统计噪声、漂移、控制约束与优化收敛。',
'S164':'中心Bell对向两边扩散给出约1 μs参照。比较的是总层序列与有效层保真度，不能把0.94当作单个双比特门的实测保真度。',
'S179':'不仅与简单线性扫描比较，还与降低非绝热跃迁的扫描比较；更快来自改变动力学策略。',
'S181':'图S4最值得看：小能隙区确有激发态短暂布居，而末端大部分回到基态。这说明优化利用非绝热过程。',
'S183':'把未激发原子与里德堡衰减后再俘获区分开，是标定可靠性的核心；否则会把π脉冲制备误差算进读出错误。',
'S197':'这里的even parity sector指哈密顿量相关空间对称性扇区，不要与随后测量的激发数宇称P混淆。数值截断的英文原句予以保留。',
'S200':'长程密度关联支持构型有序，但经典混合也可具有同样关联，仍须最高频相干测量。',
'S208':'正文称最大似然，补充材料具体描述最小化平方残差；复现应注明采用的代价函数和概率非负、归一化约束。',
'S222':'由推断母分布再加模拟误差，检验能否重现原始分布，是探测模型的自洽检查。',
'S223':'目标两组由最大交错磁化±N唯一确定，避免对全部2^N微观构型逐一反演。',
'S230':'β是单个非对角元，最大为1/2；表S1的coherence数值是振荡幅度C，对应2|β|的下界。',
'S243':'证明不要求U为理想独立π/2旋转；但要求相位累积时间变化时使用同一个读出U。',
'S251':'只有目标两构型达到±N，因此只有它们能贡献最大频率Nδ；这是频谱选择性认证的核心。',
'S261':'|矩阵元|≤1使C/2成为相干元下界。arg(β)=φ还用了本文读出矩阵元为正实数的相位约定。',
'S264':'理想Pₓ可直接感知相位，但实验的相互作用使独立旋转不可直接实现。',
'S267':'阻塞排除|11⟩，每对原子剩三个状态，可用自旋1二聚体解释。只是有效图像，不是原子真正变成自旋1粒子。',
'S280':'这种二点密度关联不是GHZ全局相干的独立证明。',
'S282':'单体σₓ操作映射为二聚体自旋1旋转，有√2的耦合系数变化。',
'S293':'次近邻相互作用是V/2⁶=V/64，仍会降低分析旋转的对比度。',
'S309':'单独照射偶数格点并不直接等于正负交替场；作者还用激光相位补偿未照射格点的等效相位。',
'S320':'误差来源分别为计数统计、振荡拟合与探测标定传播；不应对整张表任意套同一种误差模型。',
'S323':'有限温度同时影响多普勒失谐和原子间距，因此既影响单体相位，也影响相互作用。',
'S325':'20比特修正下界：(0.782+0.301)/2=0.5415。0.542(18)读作0.542±0.018；C不是|β|本身。',
'S327':'更大中间态失谐可减散射，但维持相同双光子耦合通常需要更多激光功率。',
'S328':'这里150 μs是单个70S态寿命估计，不是20比特GHZ相干寿命。',
'S329':'N=24是数值预测和可行性判断，不是本文已完成的实验。',
'S331':'用里德堡态产生相互作用、再映射到长寿命内部态，是后续架构的重要方向；相关工作见分析文档第10节。'
}
def add(src,zk=None,typ='body',note=None):
    src=[src] if isinstance(src,str) else src
    xx=[B[s] for s in src]; key=zk or src[0]
    cn=Z.get(key,'')
    if not cn:raise ValueError(key)
    r=dict(id=src[0],type=typ,page=xx[0]['page'],pages=sorted(set(x['page'] for x in xx)),source_blocks=src,original=clean('\n'.join(x['original'] for x in xx)),translation=cn,note=note if note is not None else notes.get(key,'译文对应左栏原文；相关论证和适用范围见文末精读分析。'),reading_order=len(records),confidence='selectable-text; equation typography checked against crops')
    r['source_regions']=[dict(page=x['page'],bbox=x['bbox']) for x in xx]
    records.append(r);return r
def formula(eid,page,src,cn,note):
    xx=[B[s] for s in src];box=[min(x['bbox'][0] for x in xx)-2,min(x['bbox'][1] for x in xx)-2,max(x['bbox'][2] for x in xx)+2,max(x['bbox'][3] for x in xx)+2]
    r=dict(id=eid,type='equation',page=page,pages=[page],source_blocks=src,original='原文公式（以PDF裁图保留分式、共轭、上下标及反铁磁互补态横线）',translation=cn,note=note,image=crop(eid,page,box),source_regions=[dict(page=page,bbox=box)],reading_order=len(records),confidence='source equation image')
    records.append(r)
figspec={
'S044':('F001',2,[54,55,299,351]),'S068':('F002',3,[135,53,485,230]),'S089':('F003',4,[54,53,562,270]),'S134':('F004',5,[54,54,299,261]),
'S146':('F005',7,[317,70,562,270]),'S155':('F006',8,[54,50,562,175]),'S179':('F007',9,[54,53,299,224]),'S197':('F008',10,[54,53,299,292]),'S207':('F009',10,[317,53,562,157]),'S222':('F010',11,[54,51,562,205]),'S280':('F011',12,[317,53,562,152]),'S306':('F012',13,[54,53,299,195]),'S318':('F013',13,[317,53,562,225]),'S326':('T001',14,[167,49,449,145])}
def fig(key,extra=None):
    r=add(extra or key,zk=key,typ='caption'); fid,p,box=figspec[key]
    r['figure_id']=fid;r['image']=crop(fid,p,box);r['figure_source_region']=dict(page=p,bbox=box);r['placed_near']=records[-2]['id'] if len(records)>1 else 'paper start'

add('S001');add('S002',note='姓名不音译，便于检索及引用。');add('S003',note='机构名称译为中文，邮址保留在原文。');add('S004');add('S005')
formula('E001',1,ids(6,7),'式(1)：|GHZₙ⟩=(|0101…⟩+|1010…⟩)/√2。','两个分量全局可区分，但激发总数均为N/2。')
add(['S008','S009'],zk='S009');formula('E002',1,ids(10,18),'式(2)：H/ℏ=(Ω(t)/2)Σᵢσₓ⁽ⁱ⁾−ΣᵢΔᵢ(t)nᵢ+Σᵢ<ⱼ[V/|i−j|⁶]nᵢnⱼ。','依次是驱动、失谐与范德瓦耳斯相互作用。')
add('S019');fig('S044');add('S045');add('S046');formula('E003',2,ids(47,48),'式(3)：F=⟨GHZₙ|ρ|GHZₙ⟩=(pA+pĀ+cₙ+cₙ*)/2。','必须同时知道布居与相干；这是整篇认证逻辑的起点。');add(['S049','S050'],zk='S049')
fig('S068');add(['S069','S070'],zk='S069');Z['S069']+=' '+Z['S070'];records[-1]['translation']=Z['S069'];add('S071');add(['S074','S090','S091'],zk='S074');fig('S089');add('S092');add(['S093','S108'],zk='S093');add('S109');add(['S110','S135','S136'],zk='S110');records[-1]['translation']+='其时间尺度为1/√N。'+Z['S136'];fig('S134');add('S137');add('S139',note='资助项目与编号按原文保留。')

# 保留完整参考文献；参考条目的人名、期刊、卷页不作无意义的音译。
def reference(rid,page,text):
    records.append(dict(id=rid,type='reference',page=page,pages=[page],source_blocks=[],original=clean(text),translation='参考文献／作者说明：书目信息按原文保留，便于精确检索。共同第一作者及通讯作者标记见原文。',note='本篇精选相关工作及阅读关系另见analysis.md第10节。',reading_order=len(records),confidence='source bibliography',source_regions=[dict(page=page,bbox=[54,50,562,730])]))
reference('R001',5,B['S140']['original']);reference('R002',6,P[5].get_text(sort=True))
add('S143');add('S145');fig('S146');add('S147');fig('S155');add(['S156','S162'],zk='S156');add(['S164','S165'],zk='S164');records[-1]['translation']+=' '+Z['S165']
formula('E004',8,ids(166,171),'非绝热指标 D=(ds/dt)² Σₙ>₀ |⟨Eₙ(s)|∂ₛH(s)|E₀(s)⟩|²/[Eₙ(s)−E₀(s)]²。','该式用来评价局部扫描的非绝热程度，不等于本文最优控制的全部目标函数。')
add(['S172','S180'],zk='S172');records[-1]['translation']+=' '+Z['S180'];fig('S179');add('S181');add('S183');fig('S197');add('S198');add('S200');fig('S207');add('S208');fig('S222');add('S223');add('S225')
formula('E005',11,ids(226,229),'补充式(1)：ρ=α₁|A⟩⟨A|+α₂|Ā⟩⟨Ā|+β|A⟩⟨Ā|+β*|Ā⟩⟨A|+ρ′。','显式分出目标子空间的布居、相干及其余项。');add('S230')
formula('E006',11,ids(231,232),'补充式(2)：F=(α₁+α₂)/2+Re(β)。','若目标相位没有匹配，相干元的实部不能任意替换为其模。');add('S233')
formula('E007',11,ids(234,236),'补充式(3)：Hst=(ℏδ/2)Σᵢ(−1)ⁱσz⁽ⁱ⁾。','每个格点相位交替，使反铁磁GHZ的两分量具有最大能差。');add('S243')
formula('E008',11,ids(244,246),'补充式(4)：E(T)=Tr[ρU†(T)U†PUU(T)]，并在计算基插入求和。','U(T)负责相位积累，U负责读出；两者不可混淆。');add('S247')
formula('E009',11,ids(248,249),'补充式(5)：Hst|n⟩=(ℏδMₙ/2)|n⟩；U(T)|n⟩=exp(−iδTMₙ/2)|n⟩。','计算基对角化交错场，每个构型以交错磁化决定的速度积累相位。');add('S250');add('S251')
formula('E010',12,ids(252,255),'补充式(6)：E(T)=Σₙ,ₘexp[−iδT(Mₙ−Mₘ)/2]⟨n|ρ|m⟩⟨m|U†PU|n⟩。','每一个非对角元贡献的频率由两构型磁化差决定。');add('S256')
formula('E011',12,ids(257,260),'补充式(7)：最高频分量F(T)=2Re[βexp(−iNδT)⟨Ā|U†PU|A⟩]。','这里F(T)是一个随时间变化的频率分量；不是保真度F。');add('S261')
formula('E012',12,['S262'],'补充式(8)：|β|≥C/2；arg(β)=φ。','幅度给下界，后一个相位等式还依赖本文特定读出矩阵元及相位约定。')
add(['S264','S265','S266','S267'],zk='S264');records[-1]['translation']=' '.join(Z[x] for x in ['S264','S265','S266','S267']);records[-1]['note']=notes['S267']
formula('E013',12,ids(268,269),'补充式(9)：|GHZₙ⟩=(|+++…⟩+|−−−…⟩)/√2。','N个原子映射为N/2个自旋1二聚体；并非N个自旋1粒子。');fig('S280',['S280','S281'])
add(ids(282,288),zk='S282');records[-1]['translation']=Z['S282']+' '+Z['S287']
formula('E014',12,ids(289,291),'补充式(10)：P=∏ⱼ[−|+⟩⟨+|ⱼ−|−⟩⟨−|ⱼ+|0⟩⟨0|ⱼ]。','单个二聚体的±态含一个激发，宇称为负；0态不含激发，宇称为正。');add(['S292','S293'],zk='S292');records[-1]['translation']+=' '+Z['S293']
# 式(11)与下一段共处同一PDF块，单独精确裁图，文字原句仍在S298保留。
records.append(dict(id='E015',type='equation',page=12,pages=[12],source_blocks=ids(294,298),original='补充式(11)，原文公式裁图',translation='Hint/ℏ=Σⱼ[V₂|+⟩⟨+|ⱼ|+⟩⟨+|ⱼ₊₁+V₂|−⟩⟨−|ⱼ|−⟩⟨−|ⱼ₊₁+V|−⟩⟨−|ⱼ|+⟩⟨+|ⱼ₊₁]。',note='第一、二项为较弱次近邻相互作用；第三项为阻塞相邻二聚体边界处的最近邻激发。',image=crop('E015',12,[317,600,570,665]),source_regions=[dict(page=12,bbox=[317,600,570,665])],confidence='source equation image',reading_order=len(records)))
add(['S298','S307'],zk='S298');fig('S306');add('S309');add('S310');fig('S318');add('S320');add('S322');add('S323');add(['S324','S325'],zk='S325');fig('S326');add('S327');add('S328');add('S329');add('S331');add('S332');reference('R003',14,B['S333']['original']);reference('R004',15,B['S334']['original'])

# 按原文明确的段落起句拆分跨行PDF文本块；保留a/b后缀和共同源框。
splits={
'S005':['Here, we demonstrate'],
'S046':['In practice,','Our experiments','To characterize'],
'S074':['This protocol','As an application'],
'S137':['During the completion'],
'S143':['To drive the optimal','The local addressing'],
'S147':['In this work,'],
'S156':['In the RedCRAB','For the open-loop'],
'S164':['It is interesting to compare'],
'S181':[],
'S183':['Atoms in state','To quantify the π pulse','Detection errors of'],
'S208':['Coherences:','Populations:'],
'S243':['Proof:'],
'S264':['While it is not obvious'],
'S292':[],
}
cn_splits={
'S005':['本文展示'], 'S046':['实际中，','实验基于','为表征实验'],
'S074':['我们将协议','作为纠缠操控'], 'S137':['在完成本文期间'],
'S143':['为产生最优','局域寻址光束'], 'S147':['本文通过'],
'S156':['RedCRAB服务器','开环优化中'], 'S164':['还可与'],
'S183':['|1⟩ 原子','为量化π脉冲','在光镊中'], 'S208':['相干度：','布居：'],
'S243':['证明：'],'S264':['这种宇称观测量']}
def chunks(text,starts):
    positions=[0]+[text.index(s) for s in starts]+[len(text)]
    assert positions==sorted(positions)
    return [text[a:b].strip() for a,b in zip(positions,positions[1:])]
rr=[]
for r in records:
    if r['id'] in cn_splits:
        try:
            en=chunks(r['original'],splits[r['id']]);cn=chunks(r['translation'],cn_splits[r['id']]);assert len(en)==len(cn)
            for i,(e,c) in enumerate(zip(en,cn)):
                q=dict(r);q.update(id=r['id']+chr(97+i),original=e,translation=c);rr.append(q)
        except (ValueError,AssertionError):
            rr.append(r)
    else:rr.append(r)
records=rr
for i,r in enumerate(records):r['reading_order']=i+1

header='''# 里德堡原子阵列中薛定谔猫态的产生与操控

**Generation and manipulation of Schrödinger cat states in Rydberg atom arrays**  
A. Omran et al. · Science 365, 570–574 (2019) · arXiv:1905.05721v3

来源：用户提供的15页PDF。正文、补充材料、全部图表图注均纳入。英文按PDF文本层提取并修复行末断词；复杂公式以原PDF裁图为准。参考书目信息保留原文，不音译人名及卷页。翻译与阅读版解读分开标记。PDF内部页码即本文件p.1–15。

配套：[详细分析与相关工作](analysis.md) · [翻译及疑点说明](translation_notes.md) · [三栏并排阅读版](reader.html) · [来源映射](source_map.json)

## 阅读索引

- p.1–2：研究问题、哈密顿量、能谱工程与制备
- p.3–5：GHZ认证、系统尺寸、寿命与纠缠分配
- p.5–6：致谢与参考文献
- p.7–10：实验细节、RedCRAB、动力学及探测标定
- p.10–12：探测误差反演、相干度下界证明、宇称读出
- p.13–15：场标定、全尺寸数据、误差预算、基态编码与补充参考文献

'''
md=[header];hr=[]
def h(s):return html.escape(s).replace('\n\n','</p><p>')
def imguri(path):return 'data:image/png;base64,'+base64.b64encode((O/path).read_bytes()).decode()
prevpage=0
for r in records:
    if r['page']!=prevpage:
        md.append(f'\n## PDF p.{r["page"]}\n');hr.append(f'<h2 id="page{r["page"]}">PDF p.{r["page"]}</h2>');prevpage=r['page']
    rid=r['id'];loc=' / '.join('p.'+str(x) for x in r['pages'])+' '+rid
    md.append(f'\n<a id="{rid}"></a>\n**Source:** {loc}\n')
    if r.get('figure_id'):
        md.append(f'\n<a id="{r["figure_id"]}"></a>\n### {r["figure_id"]} · {r["original"].split(".")[0]}\n\n**Placed near:** {r["placed_near"]}\n\n![{r["figure_id"]}]({r["image"]})\n')
    md.append('\n**Original:** '+r['original']+'\n')
    if r['type']=='equation':md.append(f'\n![{rid} 原文公式]({r["image"]})\n')
    md.append('\n**中文:** '+r['translation']+'\n\n**解读（阅读版）：** '+r['note']+'\n')
    visual=f'<div class="figure"><img src="{imguri(r["image"])}" alt="{rid}"></div>' if 'image' in r else ''
    hr.append(f'<article id="{rid}"><div class="loc">{loc}</div>{visual}<div class="row"><div class="en"><b>English · 原文</b><p>{h(r["original"])}</p></div><div class="zh"><b>中文译文</b><p>{h(r["translation"])}</p></div><aside><b>解释与解读</b><p>{h(r["note"])}</p></aside></div></article>')
terms='''
## 术语表

| English | 中文与含义 |
|---|---|
| Rydberg blockade | 里德堡阻塞：强相互作用压制邻近原子同时激发 |
| GHZ state | GHZ态：两个全局可区分构型的相干叠加 |
| population / coherence | 布居／相干度：密度矩阵对角／非对角信息 |
| parity | 宇称：由激发数奇偶决定的全局测量量 |
| staggered field | 交错场：格点间符号交替的有效局域场 |
| detuning / light shift | 失谐／光移：驱动与跃迁频差／光场引起的能级偏移 |
| optimal control | 最优控制：在给定目标和约束下搜索控制波形 |
| diabatic transition | 非绝热跃迁：不保持瞬时本征态的动力学转移 |
| dressed CRAB / RedCRAB | 修饰截断随机基优化／其远程实现 |
| FoM | 评价指标，不是单指某一固定物理量 |
| quantum many-body scar | 量子多体疤痕：与特殊非热化动力学相关的结构 |
| open-loop / closed-loop | 开环／闭环；本文只做数值开环优化 |
| inferred / raw | 统计推断／原始测量；不能混为同一数据口径 |

## 阅读提示

先看图1–2和保真度公式，再看补充材料最高频相干证明；最后阅读[详细分析](analysis.md)，其中含数字核算、限制条件和8项相关工作。正文应用展望与阅读版提出的研究建议均不等同于已完成实验。
'''
md.append(terms)
(O/'paper.md').write_text('\n'.join(md),encoding='utf8')
(O/'source_map.json').write_text(json.dumps(dict(source=str(P.name),pdf_pages=len(P),version='1905.05721v3',records=records),ensure_ascii=False,indent=2),encoding='utf8')
analysis=markdown.markdown((O/'analysis.md').read_text(encoding='utf8'),extensions=['tables','fenced_code'])
css='''*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#f5f3ee;color:#243345;font:16px/1.85 "Microsoft YaHei",system-ui,sans-serif}header{background:#173647;color:#fff;padding:42px max(28px,5vw)}header small{color:#b9d1da;letter-spacing:.12em}h1{line-height:1.35;font-size:30px;max-width:1100px}header p{max-width:1150px;color:#d7e3e7}nav{position:sticky;top:0;background:#fffefbee;border-bottom:1px solid #d8dcd9;padding:10px 4vw;z-index:5;display:flex;gap:13px;flex-wrap:wrap}a{color:#186780}nav a{text-decoration:none;font-size:14px}main{padding:16px 3vw 70px;max-width:1900px;margin:auto}h2{color:#173647;border-bottom:2px solid #cad4d5;padding:22px 0 10px}article{background:#fffefb;border:1px solid #dddeda;border-radius:9px;margin:18px 0;overflow:hidden;scroll-margin-top:105px}.loc{font-size:13px;color:#66777e;padding:8px 20px;background:#eaf0ef;letter-spacing:.05em}.row{display:grid;grid-template-columns:1fr 1fr .72fr}.row>div,.row>aside{padding:22px 25px;min-width:0}.en{font-family:Georgia,"Times New Roman",serif;border-right:1px solid #e5e5de;font-size:16px}.zh{border-right:1px solid #e5e5de}aside{background:#f1f6f5;color:#395b60;font-size:15px}b{font-family:"Microsoft YaHei",sans-serif;font-size:13px;letter-spacing:.04em}p{margin:10px 0;overflow-wrap:anywhere}.figure{text-align:center;padding:23px;background:white;border-bottom:1px solid #e5e5de}.figure img{max-width:min(100%,1100px);max-height:700px;object-fit:contain}.analysis{background:#fffefb;padding:20px 38px;margin-top:50px;border-radius:9px;scroll-margin-top:100px}.analysis h1{font-size:25px}.analysis table{border-collapse:collapse;font-size:14px;width:100%;display:block;overflow:auto}.analysis td,.analysis th{border:1px solid #d5dfdf;padding:10px;text-align:left}.analysis th{background:#eaf0ef}footer{padding:20px;color:#66777e}article:target{outline:2px solid #72a8ad}@media(max-width:1000px){.row{grid-template-columns:1fr 1fr}aside{grid-column:1/-1}.zh{border:0}}@media(max-width:650px){.row{display:block}.en{border:0;border-bottom:1px solid #ddd}header{padding:25px}h1{font-size:24px}.analysis{padding:18px}}@media print{nav{position:static}body{background:white}.row{grid-template-columns:1fr 1fr .7fr}article{break-inside:auto}h2{break-after:avoid}.figure img{max-height:400px}header{background:white;color:#173647}header p{color:#243345}}'''
doc='<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Omran 2019｜中英文对照与精读</title><style>'+css+'</style><header><small>PAPER COMPANION · 2019 / RYDBERG ARRAYS</small><h1>里德堡原子阵列中薛定谔猫态的产生与操控</h1><p>Generation and manipulation of Schrödinger cat states in Rydberg atom arrays<br>A. Omran et al. · Science 365, 570–574 · arXiv:1905.05721v3</p><p>英文原文 · 中文译文 · 旁注解读。覆盖15页原文件的正文与补充材料，含原图、原公式及来源定位。下方附详细分析和相关工作。公式以原文裁图为准；书目信息保留原文。所有图像已嵌入，本文件可离线阅读。</p></header><nav>'+''.join(f'<a href="#page{i}">p.{i}</a>' for i in range(1,16))+'<a href="#analysis">详细分析 · 相关工作</a></nav><main>'+''.join(hr)+'<section class="analysis">'+markdown.markdown(terms,extensions=['tables'])+'</section><section class="analysis" id="analysis">'+analysis+'</section></main><footer>阅读版整理于2026-11-04。原文与译文对应；旁注及分析为本阅读版撰写。详见 translation_notes.md。</footer></html>'
(O/'reader.html').write_text(doc,encoding='utf8')
notes_text='''# 翻译、覆盖范围与疑点说明

输入为用户提供的1905.05721v3.pdf，共15页；本阅读包处理了全部正文、实验与理论补充材料、4幅正文图、9幅补充图、表S1以及参考文献。参考文献保留可检索的原始姓名、期刊及卷页，不为无标题条目杜撰中文题名。作者名、邮址及仪器型号在原文保留，单位名称另给中文。

英文由PDF文本层提取，合并换行、行末断词和常见fi/fl连字。部分PDF块跨越段落或页栏，能明确识别的段落已拆开，其他相邻块按语义合并，来源映射保留全部原始块与坐标。映射中a/b等后缀为同一源块内的段落。source_map.json中pages和source_regions才是跨页块的完整来源；paper.md的页标题只是导航起点。

复杂公式不依赖不可靠的PDF文字顺序，提供15幅原文公式裁图与中文解释；正文内行式公式仍可能缺少上标、下标或互补态横线，须以裁图及原PDF为准。Ā表示互补反铁磁构型，不是另一独立参数。个别希腊字母与括号因PDF字体映射可能不够美观，未据此猜改物理内容。

待核对的原文疑点：p.2把δ₄,ₙ₋₃光移位置称为“third site from both edges”；按通常从1开始的编号，4对应第4格点。译文同时保留原下标和原文字称谓，未擅自判定哪一个正确。若复现实验需核对作者实际控制布局。

原文正文将探测反演称maximum-likelihood estimation，补充材料写出的实现是最小化平方残差‖MV−W‖²；阅读版保留两种原始表述，未假定二者在所有统计条件下完全等价。

正文和补充材料公式各自从(1)编号，故阅读包用E001–E015另设唯一定位。补充证明中的F(T)是最高频信号分量，并非保真度F。表S1的coherence为振荡幅度／两倍相干元的下界，不能直接当作|β|。

所有中文译文为本阅读版翻译；“解读”“推导”“评价”“建议”不是作者原文。相关工作以在线核查到的摘要／出版社资料为基础；不声称已经逐篇精读所有相关论文，也不声称是穷尽的最新进展综述。

reader.html把英文、译文及解释并列，图像全部嵌入，离线可打开；Markdown与assets目录适合继续做笔记。没有遗漏的待翻译正文页；书目、图轴文字、公式符号按上述方式保留。中文没有逐一翻译图内每个坐标轴刻度数字；对应含义在双语图注及旁注解释。
'''
(O/'translation_notes.md').write_text(notes_text,encoding='utf8')
print(json.dumps(dict(records=len(records),translated=sum(bool(r['translation']) for r in records),figures=len(figspec),equations=sum(r['type']=='equation' for r in records),pages=sorted(set(p for r in records for p in r['pages'])),html_bytes=(O/'reader.html').stat().st_size),ensure_ascii=False))

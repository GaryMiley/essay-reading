import json,pathlib,re,html,unicodedata,pymupdf,shutil
P=pathlib.Path('D:/论文阅读/2110.06902_双语精读'); d=pymupdf.open(r'C:/Users/31329/Desktop/2110.06902v1.pdf')
body=json.loads((P/'body.json').read_text(encoding='utf8'));tr=json.loads((P/'translations.json').read_text(encoding='utf8'));raw=json.loads((P/'raw_blocks.json').read_text(encoding='utf8'))
def clean(t):
 t=unicodedata.normalize('NFKC',t).replace('\f\fg′\x0b','|g′⟩').replace('\f\fr′\x0b','|r′⟩').replace('\f\fφ+\x0b','|φ⁺⟩');t=re.sub(r'(\w)-\s+(\w)',r'\1\2',t);return re.sub(r'\s+',' ',t).strip()
notes={
'S001':'摘要提出两项收益：移动里德堡能级降低寻址散射；利用卫星线进一步降低自电离。第一项是普适控制策略，第二项依赖双电子光谱。实验对象是¹⁷⁴Yb，不能直接当作¹⁷¹Yb核自旋量子门的实现。',
'S002':'先区分两种工具：光镊负责原子的空间定位；里德堡激发提供原子之间强相互作用。本文解决的是“哪些原子参与激发”的选择问题。',
'S003':'深紫外光束若逐点寻址，需要同时控制功率、位置、频率；全局激发加局域失谐，把较复杂的激发光路与空间选择分开。',
'S004':'控制光照到的旁观原子被移出共振；未照到的目标原子仍可参与全局门。因此，本文控制光在基本示意中充当“禁止激发”的开关。',
'S005':'大光移抑制非目标激发，但传统方案中基态一直有布居，控制光也就一直可能散射。这是理论比较的出发点。',
'S006':'关键多出一个小因子P_r：只有旁观原子那一点被非共振激发的里德堡布居，才容易被控制光散射。它仍有虚激发和残余布居，并非完全没有光作用。',
'S007':'Yb是类碱土原子。一个价电子到高n轨道后，剩余的6s电子构成可光学激发的Yb⁺离子实。吸收369 nm光主要激发离子实；外层电子仍参与态结构与自电离。',
'S008':'ε⁻³和ε⁻²是带有特定误差预算与门时长假设的渐近标度；不能只根据指数，断言任意两套实验装置的绝对功率比。',
'S009':'1.3 μW是按衍射极限光斑折算的功率，实际演示使用约15 μm半径的宽光束。贝尔态F的数值是下界。实现局域逻辑门还需要单格点聚焦和第二个稳定编码态。',
'S010':'这里比较的是旁观原子保护的资源开销。不是完整门误差的无条件最优化。',
'S011':'Ω_c是控制光对离子实跃迁的拉比频率；Ω_r是全局里德堡激发的拉比频率。Δ_LS是能级位移；Γ_LS是处于被移动态时的散射率。别将其与包含P_r的实际旁观原子散射误差混淆。',
'S012':'设目标ε下降，则作者同时要求Ω_r∝Γ_r/ε，使门更快；因而功率标度包含Γ_r。若把Ω_r固定，不能原样搬用ε⁻³/ε⁻²结论。',
'S013':'两种方案的非共振激发概率相同，差别在于发生散射所要求的初态布居不同。',
'S014':'【原文疑似笔误】固定Δ时，Γ_LS=ΓΩ_c²/(4Δ²)应∝Ω_c²，而ε_sc=Γ_LS t_g P_r∝Ω_c⁻²。原文写Γ_LS∝Ω_c⁻²很可能把ε_sc写成Γ_LS。这由同页/前页公式直接判断，译文没有静默更改。',
'S015':'读出前的强369 nm脉冲是有意使里德堡原子自电离，以区分|g⟩与|r⟩；门过程中较弱且失谐的控制光则用于光移。两者用途、功率和时序不同。',
'S016':'仅仅看见振荡消失不能排除原子被损坏；这里还观察到原子高概率留在|g⟩，支持“抑制激发且损耗较小”。折算公式P=I₀πw₀²/2给出约1.28 μW。',
'S017':'Δ_LS由共振位置读出，Γ_LS由已制备里德堡态的寿命读出；这是两项独立测量。控制实验中原子主要处于基态，其实际损失还要乘受抑制的里德堡占据。',
'S018':'近共振时分母保留Γ²，远失谐才恢复1/Δ和1/Δ²形式。正文混用以Hz标注的失谐和角频率记号，复现时应统一到角频率：δ=2π×频率失谐，Ω与Γ也用s⁻¹。',
'S019':'30%的幅值差异是实质性模型限制，补充材料用经验重标度修正。n*=n−4.439；n*⁻³标度符合Rydberg能级密度和核心穿透效应的典型趋势，但并不等于完整模型已获唯一验证。',
'S020':'98.7(2)%表示98.7%±0.2个百分点的报告不确定度。它是指定脉冲条件下保持|g⟩的概率，既不是完整逻辑门保真度，也不等于所有散射过程的单独误差预算。',
'S021':'接下来从单粒子开关推进到有相互作用的集体激发。',
'S022':'强阻塞排除|rr⟩，|gg⟩与对称单激发态的耦合增强为√2Ω_r，因此π脉冲从约700 ns缩短至约500 ns。作者把该态记为φ⁺；在常用计算基约定中它也常被称为Ψ⁺，这里保持原记号。',
'S023':'“shake-up”指离子实被激发时外电子量子态也改变，例如75s→74s。卫星线不只是额外吸收峰，附近还能有波函数重叠为零造成的抑制谷。',
'S024':'34倍是相对于二能级模型在相应失谐的散射率预测，不是相对于所有基态寻址方案的固定改进倍数，也不是门保真度提高34倍。',
'S025':'图4中光移平滑但散射有窄谷：可以维持失谐屏蔽，同时减少损耗。最小处“在实验分辨率内消失”是上限受测量能力限制的表述，不能外推为严格零散射。',
'S026':'结论跨页，论证仍围绕光移控制的可行性及资源优势。',
'S027':'J=0核自旋编码有利于抑制两个编码态的差分光移，但本文未实测完整核自旋量子比特的局域门串扰、随机基准或误差校正性能。',
'S028':'本段为致谢与经费信息，按原文保留项目编号。',
'S029':'MQDT将短程电子相关与长程库仑运动分开：不同角动量和阈值定义不同通道。“开放”通道可让电子逃逸，闭通道对应尚未达到该离化阈值的束缚分量。',
'S030':'所谓五通道是J′=0子空间2个、J′=1子空间3个的总数；不能误读为每个对称性各有5个。此处主动截断了更完整的18通道描述。',
'S031':'tan(πμ)是矩阵函数，通常通过对角化等方式定义；不能简单对每个矩阵元素分别取正切。',
'S032':'S1原式以高清裁图保留。可将其分成“离子实跃迁强度×外电子径向重叠平方×通道混合权重”三部分理解；计算时务必统一原子单位、频率和波数单位。',
'S033':'ν不是简单整数n，而是相对特定离化阈值定义的有效量子数；初末态的阈值不同。Z项承载MQDT通道耦合信息，不能忽略后把整个光谱当作纯二能级。',
'S034':'S1中的sin[π(ν−ν₀)]使非零整数差处出现零点；ν=ν₀时分子分母同时趋零，应取极限而非判为零。',
'S035':'实验的有限谷底可能来自被截断通道或初态混合。作者明确说明缺乏完整模型，这是重要的不确定性来源。',
'S036':'模型能解释结构并不意味着参数唯一。模型中的额外窄结构未被稀疏数据证实，因此不能把这些结构当作实验发现。',
'S037':'S2给出复能移：实部是色散光移，虚部是不可逆损耗。下面的完整原式使用图片，避免多栏PDF抽取破坏括号和上下标。',
'S038':'损耗由特定频率处的吸收决定；光移与整个频谱的主值积分有关，所以局域吸收窄谷不必对应同样显著的光移突变。0.7缩放也再次说明拟合仍含经验修正。',
'S039':'仅有|gr⟩和|rg⟩各约一半的布居，无法区分纠缠叠加与经典混合；这里通过回转后的纯度约束间接限制相干项，才能给出保真度下界。',
'S040':'这些原始布居没有SPAM（态制备与测量）校正。阅读不同论文的保真度时应检查是否下界、是否后选择、是否做了SPAM校正。',
'S041':'这是对实验曲线的主方程建模说明，不是完整容错量子门的性能模拟。',
'S042':'H₁的基底至少含|g⟩、|r⟩、|r′⟩和损耗汇|d⟩。取ℏ=1，驱动项含Ω/2；−ΔP_r′来自选定旋转参考系。',
'S043':'Γ描述核心激发态向损耗态的不可逆衰变；γ_r是为匹配实验振荡引入的唯象退相位参数。退相位主要损坏相干性，不等同于人口损失。',
'S044':'模拟中乘探测保真度，是把理论结果映射到原始测量可见量，不能据此声称实验结果已被校正到理想探测。',
'S045':'U_int P_r⊗P_r只抬升双里德堡态|rr⟩的能量。它与单原子光移是两个独立作用。',
'S046':'S6每列和为1：探测漏失会把真实|gg⟩误记成单失原子或双失原子结果。需沿用矩阵的基底顺序，才能正确复现。',
'S047':'绿色理论曲线与红色可测下界的差距反映诊断方式的保守性；它不提供对真实实验保真度的直接测量，也不能拿更高的理论值替代实验下界。',
'S048':'修正Γ→Γ/0.7、I→0.7I后，远失谐光移乘0.7，而ΓI近似保持不变，因此散射率近似不变。这是一种同时匹配两类实测量的经验修正。'
}
# Preserve page-spanning source IDs; join only exact hyphen splits in normalized English.
for b in body:
 b['original']=clean(b.pop('text')); b['translation']=tr[b['id']];b['type']='body';b['commentary']=notes.get(b['id'],'');b['confidence']='high, except formula typography noted separately';b['reading_order']=len([x for x in body if x['id']<b['id']])+1
# assets include exact original equation layout rather than unreliable OCR
specs=[('F001',2,(50,48,562,185),'图1：方案、能级和开关演示','S009'),('F002',3,(315,53,557,298),'图2：近共振光移与散射谱','S019'),('F003',4,(54,52,298,282),'图3：单原子与双原子开关','S022'),('F004',4,(315,52,558,334),'图4：卫星谱线与低损耗工作点','S025'),('F005',9,(155,58,451,252),'图S1：MQDT光移预测','S038'),('T001',7,(232,349,382,405),'表SI：五通道模型','S030'),('T002',8,(116,53,498,156),'表SII：拟合μ矩阵参数','S036'),('T003',9,(252,302,358,371),'表SIII：贝尔态保真度计算的布居','S040'),('E001',7,(118,525,560,575),'公式S1：光电离率','S032'),('E002',8,(60,349,560,456),'公式S2：复能量位移','S037'),('E003',8,(104,651,560,696),'公式S3：贝尔态保真度下界','S039'),('E004',9,(196,530,560,561),'公式S4：单原子哈密顿量','S042'),('E005',9,(220,725,560,752),'公式S5：双原子哈密顿量','S045'),('E006',10,(198,103,560,176),'公式S6：探测映射矩阵','S046')]
capindices={'F001':(2,[1]),'F002':(3,[28,29]),'F003':(4,[21]),'F004':(4,[54]),'F005':(9,[13]),'T001':(7,[10]),'T002':(8,[5]),'T003':(9,[15])}
capzh={
'F001':'(a)传统光移局域控制方案：以拉比频率Ω_c、失谐Δ的控制光驱动|g⟩→|e⟩，移动|g⟩，从而使|g⟩→|r⟩失谐。激发态|e⟩线宽为Γ。用于编码量子比特的第二个基态|g′⟩通常也会受到光移。(b)本文方案：控制光调谐至|r⟩通向另一个高激发态|r′⟩的跃迁附近，使基态不发生位移。(c)相关¹⁷⁴Yb能级：|g⟩=¹S₀经由³P₁，以双光子过程耦合至|r⟩=6sns ³S₁，中间态失谐Δ_TP=40 MHz。控制场驱动6sns→6p₁/₂ns跃迁。(d)实验示意，展示(c)中光场的传播方向和偏振；在原子位置，里德堡光和控制光的1/e²半径均约15 μm。(e)增加控制光强抑制|g⟩与|r⟩之间的拉比振荡。由黑至蓝：I_c=0、15、90、600 W/cm²。实线为数值模拟。',
'F002':'(a)6s75s ³S₁态的Δ_LS（红）和Γ_LS（蓝）随控制光相对于Yb⁺ 6s→6p₁/₂跃迁频率f₊的失谐变化。曲线为正文公式拟合。(b)提取的线宽Γ和(c)中心频率偏移Δ₊随n*=n−δ的变化，δ=4.439 [23]。按(n*)⁻³拟合，得到Γ(n*)=2π×2.9×10¹⁴ s⁻¹/(n*)³，|Δ₊(n*)|=2.2×10¹⁴ Hz/(n*)³。',
'F003':'(a)Δ=−5 GHz时，尝试施加|g⟩→|r⟩的π脉冲后，原子仍处于|g⟩的概率随I_c变化。高光强强烈抑制布居转移，98.7(2)%原子保持在|g⟩。(b)在二聚化阵列中，二聚体内部有强里德堡阻塞；π脉冲后最终态相对于|φ⁺⟩（红点：实验下界）和|gg⟩（蓝）的保真度。控制光将最终态从相对于|φ⁺⟩的保真度>0.948(12)，切换到相对于|gg⟩的保真度0.978(3)。曲线使用图2a参数，并加入唯象退相位和探测误差。绿线为精确的理论F_φ⁺，红线为实验可测的下界。',
'F004':'(a)与图2相同的6s75s ³S₁态|Δ_LS|（红）和Γ_LS（蓝），但覆盖更宽失谐；蓝虚线为Γ_LS拟合，紫线为补充材料所述的自电离光谱MQDT模型 [34]。黑线标出6p₁/₂ns态的位置，绿星标出散射率最小处Δ_min=−18.7 GHz。(b)无控制光时的|r⟩拉比振荡（黑，I_c=0），在Δ_min附近加入控制场后受到强烈抑制；颜色对应(a)中的星标，实线模拟与实验符合良好。在Δ=Δ_min处，自电离导致的布居衰减（插图）被抑制至实验分辨率以内。',
'F005':'使用MQDT模型参数和式S2得到、经过缩放的光移曲线，与正文数据比较。MQDT光移模型在卫星谱线附近不预测明显结构；黑线标出n=74。',
'T001':'含单一连续谱的五通道模型。J=0包括6s₁/₂εp₁/₂和6p₁/₂ns₁/₂；J=1还包括6p₁/₂nd₃/₂。',
'T002':'与正文图4拟合对应的μ矩阵元素。原表数值及科学记数法见裁图；μ⁰与μ¹分别对应两个总角动量对称性。',
'T003':'用于式S3保真度计算的双原子基矢布居：取最低三个I_c的平均值，分别列出t_g与2t_g时刻。'
}
assets=[]
for id,pn,box,title,after in specs:
 path=f'assets/{id}.png';d[pn-1].get_pixmap(matrix=pymupdf.Matrix(2.5,2.5),clip=pymupdf.Rect(box)).save(str(P/path))
 cap='';zh='原公式按PDF版式保留，符号与物理意义见相邻正文和旁注。'
 if id in capindices:
  pg,inds=capindices[id];rr=[b for b in raw if b['page']==pg];cap=clean(' '.join(rr[i]['text'] for i in inds));zh=capzh[id]
 assets.append({'id':id,'type':'equation' if id[0]=='E' else 'figure' if id[0]=='F' else 'table','page':pn,'bbox':box,'asset':path,'title':title,'placed_after':after,'original':cap,'translation':zh})
# Source notes embedded in bibliography are substantive, and are translated separately.
body.extend([
{'id':'S049','page':5,'type':'bibliography-note','original':clean(d[4].get_text(clip=pymupdf.Rect(314,564,560,643))),'translation':'[30]这是包括拉曼与瑞利散射在内的总散射率；当Δ小于精细结构分裂Δ_f时，我们将其视为拉曼散射 [37]。结合下文推得的所需Δ值，对于Rb和Cs中约ε≳10⁻⁴的门误差，这一处理是自洽的，因为这些原子的Δ_r/Γ≈10⁶。〔Δ_r按原文保留；勿与里德堡衰变率Γ_r混淆。〕','commentary':'这一注释限定传统方案的散射误差估算。更大失谐下瑞利/拉曼散射的干涉与区分会影响模型，不能无限外推幂律。'},
{'id':'S050','page':6,'type':'bibliography-note','original':clean(d[5].get_text(clip=pymupdf.Rect(54,85,299,127)))+' '+clean(d[5].get_text(clip=pymupdf.Rect(314,54,560,82))),'translation':'[35]在n=50时，通过测量不同原子间距下阻塞拉比振荡的出现，提取得到缩放后的C₆系数C₆n⁻¹¹≈−21（上偏差+9、下偏差−7）原子单位。误差来自成像系统放大倍率的不确定性。','commentary':'这是阻塞强度估计所依赖的相互作用标定；n¹¹近似标度与距离R⁻⁶依赖会放大标定误差。'}])
# Exact bibliography text is retained with bibliographic names/periodicals untranslated.
refs=clean(d[4].get_text(clip=pymupdf.Rect(54,391,300,745)))+'\n'+clean(d[4].get_text(clip=pymupdf.Rect(314,54,560,745)))+'\n'+clean(d[5].get_text(clip=pymupdf.Rect(54,54,300,130)))+'\n'+clean(d[5].get_text(clip=pymupdf.Rect(314,54,560,132)))
supprefs=clean(d[9].get_text(clip=pymupdf.Rect(54,342,560,461)))
(P/'bibliography.txt').write_text(refs+'\n\nSupplementary references\n'+supprefs,encoding='utf8')
# Actual bibliography-note source text uses full original text, avoiding clipping other references.
body[-2]['original']='[30] This is the total scattering rate including both Raman and Rayleigh scattering, but we treat it as Raman scattering when Δ < Δ_f, the fine structure splitting [37]. Given the required value of Δ derived below, this is self-consistent for gate errors ε ≳ 10⁻⁴ in Rb and Cs, given Δ_r/Γ ≈ 10⁶ in these atoms.'
body[-1]['original']='[35] We extract a scaled C6 coefficient of C6 n⁻¹¹ ≈ −21 (+9, −7) (a.u.) at n = 50 by determining the onset of blockaded Rabi oscillations vs. the separation between atoms. The error is due to the uncertainty of our imaging system magnification.'
for i,b in enumerate(body):b.setdefault('reading_order',i+1)
(P/'source_map.json').write_text(json.dumps({'source_file':r'C:/Users/31329/Desktop/2110.06902v1.pdf','version':'arXiv v1, 2021-10-13','blocks':body,'assets':assets},ensure_ascii=False,indent=2),encoding='utf8')
(P/'reader_data.json').write_text(json.dumps({'body':body,'assets':assets,'refs':refs,'supprefs':supprefs},ensure_ascii=False),encoding='utf8')
print('source blocks',len(body),'assets',len(assets))

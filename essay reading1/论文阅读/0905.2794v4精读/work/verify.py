from pathlib import Path
import json,re,runpy,hashlib
import numpy as np
from PIL import Image
R=Path(__file__).resolve().parent.parent
d=json.loads((R/'source_map.json').read_text(encoding='utf-8'))
blocks=d['blocks'];body=[b for b in blocks if b['type']=='body'];vs=[b for b in blocks if b['type'] in ['figure','table']];refs=[b for b in blocks if b['type']=='reference']
checks={}
def check(k,ok):checks[k]=bool(ok);assert ok,k
check('189_body_blocks',len(body)==189)
check('24_figures_9_tables',sum(v['type']=='figure' for v in vs)==24 and sum(v['type']=='table' for v in vs)==9)
check('157_unique_references',len(refs)==157 and len({b['key'] for b in refs})==157)
check('all_ids_unique',len({b['id'] for b in blocks})==len(blocks))
check('all_translated',all(b.get('translation') for b in blocks if b['type'] in ['body','caption','reference']))
check('source_hash_unchanged',hashlib.sha256((R/'original.pdf').read_bytes()).hexdigest()==d['metadata']['source_sha256'])
check('all_41_original_page_images',all((R/f'assets/pages/p{i:02}.jpg').is_file() for i in range(1,42)))
check('all_visual_links_exist',all((R/v['asset']).is_file() for v in vs))
md=(R/'paper.md').read_text(encoding='utf-8')
check('bilingual_markers',md.count('**Original:**')==346 and md.count('**中文:**')==346)
check('all_markdown_assets_exist',all((R/m).is_file() for m in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',md)))
eq={int(n) for b in body for n in re.findall(r'\((\d{1,2})\)',b['original'])}
check('all_94_original_equation_labels',set(range(1,95)).issubset(eq))
source_pages=json.loads((R/'work/body_pages.json').read_text(encoding='utf-8'));source_pages[37]=source_pages[37].split('REFERENCES')[0].strip()
for page in range(1,39):
    bs=[b for b in body if b['page']==page]
    check(f'full_body_source_coverage_p{page:02}',re.sub(r'\s+',' ',' '.join(b['original'] for b in bs)).strip()==re.sub(r'\s+',' ',source_pages[page-1]).strip())
I=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]).astype(complex);H=(X+Z)/np.sqrt(2);P=np.diag([1,1j]);pauli={'I':I,'X':X,'Y':Y,'Z':Z}
def kron(s):
    a=np.array([[1]],complex)
    for ch in s:a=np.kron(a,pauli[ch] if isinstance(ch,str) else ch)
    return a
def state(strings):
    a=np.zeros(2**len(strings[0]),complex)
    for s in strings:a[int(s,2)]=1/np.sqrt(len(strings))
    return a
K=['IIIXXXX','XIXIXIX','IXXIIXX','IIIZZZZ','ZIZIZIZ','IZZIIZZ']
zero=state(['0000000','1010101','0110011','1100110','0001111','1011010','0111100','1101001']);one=kron('XXXXXXX')@zero
check('Steane_codewords_normalized_orthogonal',np.allclose(np.vdot(zero,zero),1) and np.allclose(np.vdot(zero,one),0))
check('all_6_Steane_stabilizers',all(np.allclose(kron(k)@z,z) for k in K for z in [zero,one]))
check('logical_X_swaps_codewords',np.allclose(kron('XXXXXXX')@one,zero))
check('logical_Z_sign',np.allclose(kron('ZZZZZZZ')@zero,zero) and np.allclose(kron('ZZZZZZZ')@one,-one))
check('transversal_H_is_logical_H',np.allclose(kron([H]*7)@zero,(zero+one)/np.sqrt(2)) and np.allclose(kron([H]*7)@one,(zero-one)/np.sqrt(2)))
check('physical_P7_is_logical_P_dagger',np.allclose(kron([P]*7)@zero,zero) and np.allclose(kron([P]*7)@one,-1j*one))
C=np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]],complex)
check('all_6_CNOT_propagation_rules',all(np.allclose(C@kron(a)@C.conj().T,kron(b)) for a,b in [('XI','XX'),('YI','YX'),('ZI','ZI'),('IX','IX'),('IY','ZY'),('IZ','ZZ')]))
K5=['XZZXI','IXZZX','XIXZZ','ZXIXZ'];z5=np.zeros(32,complex);z5[0]=1
for k in K5:z5=(np.eye(32)+kron(k))@z5
z5=z5/np.linalg.norm(z5)
printed={'00000':1,'01010':1,'10100':1,'11110':-1,'01001':1,'00011':-1,'11101':-1,'10111':-1,'10010':1,'11000':-1,'00110':-1,'01100':-1,'11011':-1,'10001':-1,'01111':-1,'00101':1}
z5printed=np.zeros(32,complex)
for s,v in printed.items():z5printed[int(s,2)]=v/4
check('Eq56_matches_stabilizer_projection',np.allclose(z5,z5printed))
q=1e-3;c=np.cos(q);s=np.sin(q);f0=c**6/(c**6+s**6);f1=c**4*s**2/(c**4*s**2+c**2*s**4);avg=(c**6+s**6)*f0+3*(c**4*s**2+c**2*s**4)*f1
check('conditional_fidelity_weighting',np.isclose(1-avg,3*c*c*s**4+s**6,atol=1e-15))
pp=.0001;cc=100;pcur=pp
for g in range(1,5):pcur=cc*pcur*pcur;check(f'threshold_recursion_level_{g}',np.isclose(pcur,(cc*pp)**(2**g)/cc,rtol=1e-12,atol=0))
# Verify the explicit syndrome typo claim in Eq29 against the parity checks.
def syn(error):return tuple(sum(a!='I' and b!='I' and a!=b for a,b in zip(error,k))%2 for k in ['ZZI','ZIZ'])
check('Eq29_XXI_should_be_01',syn('XXI')==(0,1))
check('Eq29_XIX_should_be_10',syn('XIX')==(1,0))
errors=json.loads((R/'work/math_validation.json').read_text(encoding='utf-8'))
check('no_KaTeX_errors',not errors['errors'])
report=dict(checks=checks,total_checks=len(checks),all_passed=all(checks.values()),body_blocks=len(body),figures=24,tables=9,references=157,equation_labels=sorted(eq),formulas_rendered=errors['formulasRendered'])
(R/'work/validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(dict(all_passed=report['all_passed'],checks=len(checks),formulas=errors['formulasRendered'],equation_labels=len(set(range(1,95))&eq)),ensure_ascii=False))

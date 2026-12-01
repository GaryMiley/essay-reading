from pathlib import Path
import json,re,sys,hashlib
import numpy as np
import build_reader as b
R=Path(__file__).parent
m=json.loads((R/'source_map.json').read_text(encoding='utf-8'))
md=(R/'paper.md').read_text(encoding='utf-8')
doc=(R/'reader.html').read_text(encoding='utf-8')
body=[x for x in m['blocks'] if x['type']=='body']
for p in range(1,30):
    assembled=' '.join(x['original'] for x in body if x['page']==p)
    assert re.sub(r'\s','',assembled)==re.sub(r'\s','',b.bodies[p]),('Body coverage',p)
assert len(body)==113
assert len([x for x in m['blocks'] if x['type']=='reference'])==82
assert all(x.get('translation') for x in m['blocks'])
assert md.count('**Original:**')==195 and md.count('**中文:**')==195
assert len({x['id'] for x in m['blocks']})==len(m['blocks'])
for path in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',md):assert (R/path).is_file(),path
for x in m['visuals']:
    assert f'id="{x["id"]}"' in md
    assert x['placed_near'] in {v['id'] for v in body}
for x in m['equations']:assert x['asset'] in md and x['asset'] in doc,x['id']
assert len(re.findall(r'<section class="page"',doc))==29
assert hashlib.sha256((R/'source.pdf').read_bytes()).hexdigest()==m['metadata']['source_sha256']

# Check the local algebra underlying the substantive editorial corrections.
I=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex);Z=np.diag([1,-1]);Y=1j*X@Z
def pauli(s):
    a=np.array([[1]],complex)
    for c in s:a=np.kron(a,{'I':I,'X':X,'Y':Y,'Z':Z}[c])
    return a
def commute(a,b):return np.allclose(a@b,b@a)
S=[pauli('XXXX'),pauli('ZZZZ')]
L=[pauli(x) for x in ['XIXI','ZIIZ','IXXI','IZIZ']]
assert commute(*S)
assert all(commute(g,l) for g in S for l in L)
assert all(np.allclose(L[i]@L[i+1],-L[i+1]@L[i]) for i in [0,2])
assert all(commute(L[i],L[j]) for i in [0,1] for j in [2,3])
v=np.zeros(16);v[0]=1
u=(np.eye(16)+S[0])@(np.eye(16)+S[1])@v
assert np.isclose(np.linalg.norm(u),np.sqrt(8))
H0=np.array([[1,1],[1,-1]])
assert np.allclose(H0.conj().T@H0,2*I)
# Coherent postselection can have an input-dependent norm: show the omitted cross term.
a=np.cos(.2);bb=-1j*np.sin(.2);K=a*a*np.eye(2)+bb*bb*X
vp=np.array([1,1])/np.sqrt(2)
exact=np.linalg.norm(K@vp)**2
naive=abs(a)**4+abs(bb)**4
assert not np.isclose(exact,naive)
checks={'body_pages_verified':29,'body_blocks':113,'reference_blocks':82,'numbered_figures':10,'tables':4,'equation_crops':56,'appendix_circuits':5,'all_asset_links_exist':True,'source_pdf_hash_matches':True,'four_qubit_logical_algebra':'verified','equation35_normalization':'verified','hadamard_normalization':'verified','coherent_cross_term_counterexample':{'exact_acceptance':float(exact),'expression_without_cross_term':float(naive)}}
(R/'content_qa.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(checks,ensure_ascii=False))

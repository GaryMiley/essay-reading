from pathlib import Path
import json,re,unicodedata
from pypdf import PdfReader
import pdfplumber,pypdfium2 as pdfium
R=Path(__file__).resolve().parent.parent
# Coordinates in PDF points, top-left origin. Captions are extracted separately.
spec=[
('F001',7,[43,83,286,442],453.5),
('F002',8,[68,363,282,425],436.4),('F003',8,[315,82,550,191],202.9),
('F004',10,[342,238,535,411],421.6),('F005',11,[112,83,490,347],357.8),
('F006',13,[81,82,508,269],280.4),('F007',15,[74,83,277,177],187.9),
('F008',15,[320,239,547,395],405.8),('F009',17,[53,82,543,260],270.4),
('F010',20,[330,198,540,239],250.1),('F011',21,[43,83,550,309],320.0),
('F012',22,[53,83,540,279],290.4),('F013',25,[50,82,548,429],440.5),
('F014',26,[67,230,278,393],403.7),('F015',28,[64,82,534,440],450.5),
('F016',29,[54,83,534,292],302.3),('F017',30,[163,82,452,690],700.7),
('F018',32,[82,83,280,368],378.9),('F019',33,[49,235,280,306],316.6),
('F020',35,[43,82,287,306],316.9),('F021',36,[50,83,547,261],271.4),
('F022',36,[57,334,540,470],480.2),('F023',37,[88,83,274,302],312.6),
('F024',37,[44,397,285,517],527.8),
('T001',8,[310,393,548,466],477.1),('T002',9,[43,83,286,140],147.1),
('T003',9,[43,244,286,301],308.2),('T004',9,[312,298,551,355],364.8),
('T005',12,[75,318,256,382],391.9),('T006',14,[338,243,527,353],363.9),
('T007',14,[346,433,519,478],489.2),('T008',24,[43,82,551,297],307.4),
('T009',26,[43,82,551,160],171.0)]
crop_overrides={
'F002':[90,351,239,428], 'F003':[303,80,562,191],
'F004':[324,198,532,413], 'F005':[90,79,502,346],
'F006':[90,79,502,272], 'F007':[48,79,282,179],
'F008':[310,237,544,399], 'F009':[43,78,551,265],
'F010':[307,195,552,244], 'F012':[49,78,545,281],
'F013':[104,79,489,432], 'F014':[49,221,281,395],
'F015':[43,78,551,443], 'F016':[43,78,551,295],
'F017':[157,78,458,694], 'F018':[62,80,267,371],
'F019':[51,231,268,307], 'F020':[43,78,289,312],
'F021':[43,78,551,266], 'F022':[43,331,551,473],
'F023':[82,78,277,306], 'F024':[42,392,289,521],
'T001':[336,412,519,467], 'T006':[363,266,493,357],
'T007':[388,433,466,479], 'T009':[95,79,499,161]}
spec=[(ident,p,crop_overrides.get(ident,bbox),cap) for ident,p,bbox,cap in spec]
pdf=PdfReader(R/'original.pdf'); pp=pdfplumber.open(R/'original.pdf'); doc=pdfium.PdfDocument(str(R/'original.pdf'))
visuals=[]; masks={}
for ident,p,bbox,cap_top in spec:
    page=pp.pages[p-1]
    # Full-width objects versus single-column objects.
    full=ident in {'F005','F006','F009','F011','F012','F013','F015','F016','F017','F021','F022','T008','T009'}
    left=43 if full or bbox[0]<300 else 306
    right=551 if full or bbox[0]>300 else 289
    chars=sorted([c for c in page.chars if left-1<=c['x0']<=right and c['top']>=cap_top-1 and c['top']<cap_top+125],key=lambda c:(c['top'],c['x0']))
    capchars=[]; last_top=cap_top
    for c in chars:
        if c['top']-last_top>13:break
        if c['size']>=9.5 and c['top']>cap_top+8:break
        capchars.append(c);last_top=c['top']
    bottom=max(c['bottom'] for c in capchars)+1
    # Some paragraph order in PDF streams differs from geometrical order; crop safely.
    capbox=(left,cap_top-1,right,bottom)
    pieces=[]
    def visitor(t,cm,tm,font,size):
        x,y=tm[4],792-tm[5]
        if left-1<=x<=right and cap_top-2<=y<=bottom+2:pieces.append(t)
    pdf.pages[p-1].extract_text(visitor_text=visitor)
    caption=''.join(pieces).strip()
    caption=re.sub(r'^.*?(?=(?:FIG\.|TABLE))','',caption,flags=re.S)
    im=doc[p-1].render(scale=2.5).to_pil()
    im.crop(tuple(round(v*2.5) for v in bbox)).save(R/'assets'/f'{ident}.png')
    # Include caption in excluded region; use column width, not tight image box.
    masks.setdefault(p,[]).append((left-3,bbox[1]-3,right+3,bottom+3))
    visuals.append(dict(id=ident,page=p,bbox=bbox,caption_bbox=list(capbox),caption=caption,asset=f'assets/{ident}.png'))
def clean(t):
    for a,b in {'ﬁ':'fi','ﬂ':'fl','ﬀ':'ff','ﬃ':'ffi','ﬄ':'ffl'}.items():t=t.replace(a,b)
    t=re.sub(r'([A-Za-z])-\s*\n\s*([a-z])',r'\1\2',t)
    return re.sub(r'\s+',' ',t).strip()
pages=[]
for i,pg in enumerate(pdf.pages):
    chunks=[]
    def visitor(t,cm,tm,font,size):
        x,y=tm[4],792-tm[5]
        if i>0 and y<78:return
        if i==0:return
        if any(a<=x<=c and b<=y<=d for a,b,c,d in masks.get(i+1,[])):return
        chunks.append(t)
    pg.extract_text(visitor_text=visitor)
    pages.append(clean(''.join(chunks)))
raw=[clean(p.extract_text()) for p in pdf.pages]
pages[0]=raw[0][raw[0].index('Quantum error correction (QEC)'):raw[0].index('PACS numbers:')]+' I. INTRODUCTION '+raw[0][raw[0].index('The micro-computer revolution'):raw[0].index('arXiv:0905')]
# Read body in the PDF text stream, removing only explicit contiguous visual spans.
# This avoids unreliable text-matrix coordinates inside table cells.
cuts={
7:[('FIG. 1','with systematic errors')],
8:[('FIG. 2','code is able'),('M M Correct','(As illustrated'),('Error Location Final State','For each possible situation')],
9:[('Ancilla Measurement','logical state.'),('Error Location Final State','each case,'),('Ancilla Measurement','case, after correction')],
10:[('FIG. 4','encoded to')],11:[('FIG. 5','will detect')],
12:[('Error Location Final State','of the location')],13:[('FIG. 6','Many extremely')],
14:[('K 1 Z Z','A. State preparation')],
15:[('MH H','|0⟩ state is used'),('M0 H H','As a quick aside')],
17:[('', 'A. Systematic gate errors')],20:[('M X|ψ⟩','A second process')],
21:[('', 'in the following sections')],22:[('', 'be designed such')],
24:[('', 'These gates are useful')],25:[('', 'the stabilizer set')],
26:[('', 'essentially involves')],28:[('', 'qubit state,')],29:[('', 'One such scheme')],
32:[('', 'set. For the')],33:[('(a) (b)', 'qubits, no further')],
35:[('', 'qubit errors act')],36:[('', 'concatenated correction.')],37:[('', 'Refs.')]
}
for i in range(1,41):
    t=re.sub(r'^\d+\s+','',raw[i])
    for first,last in cuts.get(i+1,[]):
        l=t.index(first) if first else 0
        rr=t.index(last,l+len(first)) if first else t.index(last)
        t=t[:l]+t[rr:]
    if i==29:t=''
    pages[i]=t
(R/'work/visuals.json').write_text(json.dumps(visuals,ensure_ascii=False,indent=2),encoding='utf-8')
(R/'work/body_pages.json').write_text(json.dumps(pages,ensure_ascii=False,indent=2),encoding='utf-8')
# Initial full-document inventory before translation; refined to paragraph anchors in build.py.
(R/'work/source_inventory.json').write_text(json.dumps([dict(id=f'P{i+1:02}',page=i+1,original=t,type='page_inventory') for i,t in enumerate(pages)],ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps([dict(id=v['id'],page=v['page'],caption=v['caption'][:90],bottom=v['caption_bbox'][3]) for v in visuals],ensure_ascii=False,indent=2))

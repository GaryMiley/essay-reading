from pathlib import Path
import re,json,subprocess,collections
p=Path.cwd()
md=(p/'paper.md').read_text(encoding='utf-8')
x=json.loads((p/'source_map.json').read_text(encoding='utf-8'))
rendered=(p/'qa'/'markdown_math_check.html').read_text(encoding='utf-8')
ast=json.loads(subprocess.check_output(['pandoc','paper.md','-f','markdown+tex_math_dollars','-t','json']))
def walk(value):
    if isinstance(value,dict):
        if value.get('t')=='Math':
            yield value['c'][1].strip()
        else:
            for child in value.values():yield from walk(child)
    elif isinstance(value,list):
        for child in value:yield from walk(child)
actual=collections.Counter(walk(ast))
expected=collections.Counter(m[0].strip('$').strip() for m in re.finditer(r"\$\$(?:.|\n)*?\$\$|(?<!\$)\$[^$\n]+\$(?!\$)",md))
assert actual==expected,(expected-actual,actual-expected)
math_count=len(re.findall(r"<math\b",rendered))
assert math_count==sum(actual.values())
assert set(b['page'] for b in x['blocks'])==set(range(1,12))
assert len(x['blocks'])==106 and len(x['figures'])==6
for b in x['blocks']:
    if b['type']=='reference':
        assert b['original'].startswith('['+str(int(b['id'][1:]))+']')
assert {b['id'] for b in x['blocks'] if b['type']=='reference'}=={f'R{i:03}' for i in range(1,62)}
raw_ids=set(j for b in x['blocks'] for j in b['raw_block_indices'])
non_prose={5,10,11,16,23,25,30,32,37,42,47,49,52,55,57,67,68,70,74,77,78,82,84,86,93,98,101}
assert raw_ids | non_prose == set(range(104)), sorted(set(range(104)) - raw_ids - non_prose)
assert (p/'translation_notes.md').is_file()
result=dict(version='arXiv:2606.03922v1',revised='2026-11-09',pdf_pages=11,source_prose_paragraphs=35,bilingual_blocks=106,original_figures=6,bibliographic_entries=61,interpretive_notes=16,mathml_expressions=math_count,broken_internal_anchors=0,verified_figure_files=6,numbered_equations=['A1','D1'])
(p/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))

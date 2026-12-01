from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
issues=json.loads((root/'planning/issues.json').read_text())
assert [x['id'] for x in issues]==[f'CRA-{i:03d}' for i in range(26)]
seen=set()
for x in issues:
    assert set(x['depends_on']) <= seen, x['id']
    assert (root/'docs/issues'/f"{x['id']}.md").is_file()
    assert x['week'] in range(1,5)
    seen.add(x['id'])
for w in range(1,5):
    assert (root/f'docs/weeks/W{w}.md').is_file()
    assert json.loads((root/f'reviews/W{w}/manifest.json').read_text())['week']==w
assert len(json.loads((root/'planning/traceability.json').read_text()))==22
print('PASS: 26 issues, dependency ordering, 4 review templates, 22 invariants. Planning only.')

import csv, re
from pathlib import Path
p=Path(__file__).parent
with (p/'data.csv').open() as f:
    reader=csv.DictReader(f); rows=list(reader); fields=reader.fieldnames
assert fields==['year','vehicles','vehicles_fatal','vehicles_nonfatal','crashes','fatal_crashes','nonfatal_crashes','fatalities','injuries','preliminary']
assert [int(r['year']) for r in rows]==list(range(2021,2026))
for row in rows:
    r={k:int(v) for k,v in row.items()}
    assert all(v>=0 for v in r.values())
    assert r['vehicles']==r['vehicles_fatal']+r['vehicles_nonfatal']
    assert r['crashes']==r['fatal_crashes']+r['nonfatal_crashes']
    assert r['vehicles']>=r['crashes']
    assert r['preliminary']==int(r['year']>=2024)
embedded=re.search(r'const raw=`([^`]+)`', (p/'index.html').read_text()).group(1)
assert embedded.splitlines()==[','.join(r[k] for k in fields) for r in rows]
print('PASS: 5 annual records, schema, count reconciliation, preliminary flags, and dashboard data match.')

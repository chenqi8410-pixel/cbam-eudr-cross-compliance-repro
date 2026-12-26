"""Paper C: recompute data-object counts and shares from the deposited field mapping.
Input: data/field_mapping.csv (regime, section_or_id, field, requirement, data_object).
The mapping was coded by the author from the CBAM supplier data-request kit (37 fields)
and the EUDR field specification (77 fields). Engine source code is not included."""
import csv, collections, pathlib
H = pathlib.Path(__file__).parent
OBJ = {'D1':'Party identity and contact','D2':'Site / location','D3':'Product classification and description',
 'D4':'Quantity and units','D5':'Time reference (period)','D6':'Upstream chain linkage',
 'D7':'Substantive compliance evidence','D8':'Assurance and registry status','D9':'Role, mandate and declaration'}
rows = list(csv.DictReader(open(H/'data/field_mapping.csv', encoding='utf-8-sig')))
cnt = collections.Counter((r['regime'], r['data_object']) for r in rows)
tot = collections.Counter(r['regime'] for r in rows)
print('totals', dict(tot))
out = []
for k, v in OBJ.items():
    c, e = cnt[('CBAM', k)], cnt[('EUDR', k)]
    out.append([k, v, c, round(100*c/tot['CBAM'], 1), e, round(100*e/tot['EUDR'], 1)])
    print(f'{k} {v:<40} CBAM {c:>2} ({100*c/tot["CBAM"]:4.1f}%)  EUDR {e:>2} ({100*e/tot["EUDR"]:4.1f}%)')
back = ['D1', 'D2', 'D3', 'D4', 'D5']
for reg in ('CBAM', 'EUDR'):
    b = sum(cnt[(reg, o)] for o in back)
    print(f'{reg}: backbone D1-D5 = {b}/{tot[reg]} ({100*b/tot[reg]:.1f}%)')
dep = list(csv.DictReader(open(H/'data/object_counts.csv', encoding='utf-8')))
same = all(int(d['CBAM_n']) == o[2] and int(d['EUDR_n']) == o[4] for d, o in zip(dep, out))
print('matches deposited object_counts.csv:', same)

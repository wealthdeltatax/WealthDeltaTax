"""227c block 1: adult-population table from the held GB principal workbook (098r)."""
import openpyxl, re
P='data/uk-wealth-tables/098r/gb1/gb_ppp_machine_readable.xlsx'
rows=list(openpyxl.load_workbook(P,read_only=True)['Population'].iter_rows(values_only=True))
hdr=[str(x) for x in rows[0]]
def lo(a):
    return int(re.match(r'\d+',str(a)).group())
YEARS=['2024','2049','2074','2124']
out={}
for y in YEARS:
    j=hdr.index(y)
    pop={}
    for r in rows[1:]:
        pop[lo(r[1])]=pop.get(lo(r[1]),0)+r[j]
    t=lambda a:sum(v for k,v in pop.items() if k>=a)
    out[y]=(sum(pop.values()),t(16),t(18),t(65),t(80))
print('year total a16 a18 a65 a80 s65/16 s80/16 s65/18 s80/18')
for y,(T,a16,a18,a65,a80) in out.items():
    print(y,T,a16,a18,a65,a80,f'{a65/a16:.3f} {a80/a16:.3f} {a65/a18:.3f} {a80/a18:.3f}')

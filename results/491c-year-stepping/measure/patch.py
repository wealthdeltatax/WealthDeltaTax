import re
p='/tmp/proto/model/model_v3/core/revenue.py'; s=open(p).read()
a=s.index('    for i in range(0 if batch else V):\n'); b=s.index('    if batch:\n        _walk_batched(')
head, body = s[a:b].split('\n',1)
lines=body.rstrip('\n').split('\n')
# drop the declaration-only rebinding (not used by the cells measured)
k=next(n for n,l in enumerate(lines) if l.strip()=='if bl:' and 'agg = lambda' in lines[n+1]); del lines[k:k+3]
body='\n'.join(lines)
body=body.replace('            prev = pay','            prev = pay\n            yield')
assert body.count('yield')==1
new=("    def _phase(i, hook):\n"+body+"\n"
     "    hooks = [hook if make is None else make() for _ in range(0 if batch else V)]\n"
     "    gens = [_phase(i, h) for i, h in enumerate(hooks)]\n"
     "    for _ in range(T if gens else 0):\n        for q in gens:\n            next(q)\n"
     "    for q in gens:\n        next(q, None)\n"
     "    if hooks:\n        hook = hooks[-1]\n")
s=s[:a]+new+s[b:]
s=s.replace("window=None, **book_kw):\n    \"\"\"The kernel over every path","window=None, make=None, **book_kw):\n    \"\"\"The kernel over every path")
open(p,'w').write(s)
p='/tmp/proto/model/model_v3/runner/runner.py'; s=open(p).read()
s=s.replace("rv.run_lines(b, rate, gh, gdp_g, c, hook=make(), tap=tap","rv.run_lines(b, rate, gh, gdp_g, c, hook=make(), make=make, tap=tap"); open(p,'w').write(s)

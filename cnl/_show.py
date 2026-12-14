import sys
from cnl import clusters
from joint import CLUSTERS
c = clusters.all_claims()
atoms = {a.id: a for k in CLUSTERS for a in k.AXIOMS}
for i in sys.argv[1:]:
    a = atoms[i]
    print(f"{i} [{c.get(i, ('?',))[0]}]\n  atom: {getattr(a,'formula',a)}\n  text: {getattr(a,'text','')}\n  EN:   {c.get(i, (None,'-'))[1]}")

import sys,json
import ner_intact_annotations as n
start,end=map(int,sys.argv[1:3]);only_multi='--multi'in sys.argv
for i in range(start,end+1):
 key=f'C{i:03d}';g=n.BASE_GROUPS[key]
 if only_multi and len(g['units'])==1:continue
 print('\n'+key+' '+','.join(g['signature']))
 for u in g['units']:
  r=n.UNITS[u]['generated'];print(u)
  for f in ('description','calculation_method','math_expression','formulation'):
   if r.get(f):print(str(r[f]))

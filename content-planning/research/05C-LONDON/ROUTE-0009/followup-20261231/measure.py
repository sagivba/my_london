import xml.etree.ElementTree as E,math,heapq
from collections import defaultdict
r=E.parse('OSM-SNAPSHOT.xml').getroot()
def tags(x):return {t.get('k'):t.get('v') for t in x.findall('tag')}
ns={n.get('id'):(float(n.get('lat')),float(n.get('lon')),tags(n)) for n in r.findall('node')}
G=defaultdict(list); ways={}
def dist(a,b):
 p,q=map(math.radians,(a[0],b[0])); dp=q-p; dl=math.radians(b[1]-a[1]);return 6371008.8*2*math.asin(math.sqrt(math.sin(dp/2)**2+math.cos(p)*math.cos(q)*math.sin(dl/2)**2))
def restricted(t):return t.get('foot') in ('no','private','customers','permit') or (t.get('access') in ('no','private','customers','permit') and t.get('foot') not in ('yes','designated','permissive')) or t.get('indoor')=='yes' or t.get('layer','0').startswith('-') or t.get('tunnel') not in (None,'no','building_passage') or t.get('barrier') in ('gate','lift_gate','locked_gate','fence','wall','turnstile')
allowed={'footway','pedestrian','path','living_street','residential','unclassified','service','tertiary','secondary','primary','steps','cycleway'}
allowed_nodes={'10078452544','10079948982','8973057491','10307215439'}
for w in r.findall('way'):
 t=tags(w); wid=w.get('id')
 if t.get('highway') not in allowed or t.get('area')=='yes' or restricted(t) or (t.get('highway') in {'primary','secondary','tertiary','residential','unclassified','living_street'} and t.get('sidewalk') in (None,'no','none') and t.get('foot') not in ('yes','designated')):continue
 if t.get('highway')=='cycleway' and t.get('foot') not in ('yes','designated','permissive'):continue
 if t.get('highway')=='service' and t.get('service') in ('driveway','parking_aisle') and t.get('foot') not in ('yes','designated','permissive'):continue
 ids=[n.get('ref') for n in w.findall('nd')]; ways[wid]=t
 for a,b in zip(ids,ids[1:]):
  if a not in ns or b not in ns or (restricted(ns[a][2]) and a not in allowed_nodes) or (restricted(ns[b][2]) and b not in allowed_nodes):continue
  d=dist(ns[a],ns[b]);G[a].append((b,d,wid));G[b].append((a,d,wid))
def shortest(start,end):
 d={start:0}; prev={}; h=[(0,start)]
 while h:
  v,a=heapq.heappop(h)
  if v!=d[a]:continue
  if a==end:break
  for b,c,w in G[a]:
   if v+c<d.get(b,float('inf')):d[b]=v+c;prev[b]=(a,w);heapq.heappush(h,(v+c,b))
 if end not in d:return None
 arr=[end]; ws=[]
 while arr[-1]!=start:
  a,w=prev[arr[-1]];arr.append(a);ws.append(w)
 arr.reverse();ws.reverse(); return dict(distance_m=d[end],nodes=arr,points=[list(ns[n][:2]) for n in arr],way_sequence=ws,ways={w:ways[w] for w in set(ws)},barriers={n:ns[n][2] for n in arr if 'barrier' in ns[n][2] or 'crossing' in ns[n][2]})


import json
result={}
pairs=[('1727068707','9735983106'),('9735983106','9735983041'),('9735983041','10028392696'),('9735983041','2541359479'),('10028392696','10307215439'),('10028392696','2541409567'),('2541409567','10078452544'),('10078452544','496131625'),('496131625','10078452544'),('10078452544','2541409567'),('2541409567','9735983043'),('9735983043','9735983106'),('9735983106','1727068707')]
for a,b in pairs:
 x=shortest(a,b);result[a+'-'+b]=x
 print(a,b,round(x['distance_m'],2) if x else None,[(w,x['ways'][w].get('name',x['ways'][w].get('is_sidepath:of:name','')),x['ways'][w].get('footway',x['ways'][w]['highway'])) for w in dict.fromkeys(x['way_sequence'])] if x else None)
 if x:print('gates/crossings',x['barriers'])
open('GRAPH-RESULTS.json','w').write(json.dumps(result,indent=2))

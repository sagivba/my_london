"""Reuse stored walking paths; compute only changed same-endpoint baselines and bus access."""
import json, math
from pathlib import Path
exec(Path('measure.py').read_text().split('import json\nresult=')[0])
raw=json.loads(Path('GRAPH-RESULTS.json').read_text())
def path(a,b):
    if a+'-'+b in raw: return raw[a+'-'+b]
    v=raw[b+'-'+a]
    return {**v,'nodes':v['nodes'][::-1],'points':v['points'][::-1],'way_sequence':v['way_sequence'][::-1]}
def combine(seq):
    chunks=[path(a,b) for a,b in zip(seq,seq[1:])]
    points=chunks[0]['points']+sum([x['points'][1:] for x in chunks[1:]],[])
    return {'distance_m':sum(x['distance_m'] for x in chunks), 'estimated_duration_s':sum(x['distance_m'] for x in chunks)/1.25,'points':points,'node_sequence':sum([x['nodes'][:-1] for x in chunks],[])+[seq[-1]],'source_segments':[a+'-'+b for a,b in zip(seq,seq[1:])]}
cs,nmm,qh,gate,park='1727068707','2541359479','10307215439','10078452544','496131625'
nel,nm,qu,kw,rr='9735983106','9735983041','10028392696','2541409567','9735983043'
groups=[[cs,nel,nm,nmm],[nmm,nm,qu,qh],[qh,qu,kw,gate],[gate,park],[park,gate],[gate,kw,rr,nel,cs]]
legs={}
for seq in groups:
    v=combine(seq)
    baseline=shortest(seq[0],seq[-1])
    assert baseline and baseline['distance_m'] <= v['distance_m']+1e-6
    v['baseline']=baseline
    legs[seq[0]+'-'+seq[-1]]=v
early=combine([qh,qu,nm,nel,cs])
# Each stop is on the sidewalk identified by its NaPTAN ID; projection <1m.
# Connect the actual platform to the nearest mapped sidewalk, not the carriageway.
bus={}
for n,a,b,w in [('469770549','10031250045','10079948975','1157485342'),('469767944','10079942596','9735983050','1059692174'),('469767945','2813959164','9735983043','1059692173'),('469770533','9735982986','9735982987','1157485337')]:
    lat,lon,_=ns[n];x,y,_=ns[a];X,Y,_=ns[b];cscl=math.cos(math.radians(lat));dx=X-x;dy=(Y-y)*cscl
    t=max(0,min(1,((lat-x)*dx+(lon-y)*cscl*dy)/(dx*dx+dy*dy)))
    point=(x+t*(X-x),y+t*(Y-y),{})
    off=dist(ns[n],point);assert off<1
    proj='p'+n;ns[proj]=point
    for u,v in [(n,proj),(proj,a),(proj,b)]:
        d=dist(ns[u],ns[v]);G[u].append((v,d,w));G[v].append((u,d,w))
    bus[n]={'stop':ns[n][:2],'projection':point[:2],'offset_m':off,'sidewalk_way':w}
# Retain earlier timetable; only changed walking connectors computed.
for a,b in [(cs,'469770549'),('469767944',nmm),(gate,'469767945'),('469770533',cs),(qh,'469767945'),('469770533',gate)]:
    bus[a+'-'+b]=shortest(a,b)
    print(a,b,round(bus[a+'-'+b]['distance_m'],2))
result={'checked_at':'2026-12-31','source':'GRAPH-RESULTS.json; OSM-SNAPSHOT.xml','method':'Saved OSM walking polyline sums; shortest matching-endpoint graph baseline (includes candidate indoor-compound shortcuts only as lower-bound comparison, not recommended). Times estimated at 1.25 m/s, excludes visits, crossings and queues.','legs':legs,'early_return':early,'bus':bus}
Path('FINAL-MEASUREMENTS.json').write_text(json.dumps(result,indent=2)+'\n')
print([(k,round(v['distance_m'],2),round(v['baseline']['distance_m'],2)) for k,v in legs.items()])
print('full',sum(v['distance_m'] for v in legs.values()),'early return',early['distance_m'])

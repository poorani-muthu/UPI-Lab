"""Run with Python 3.11 or newer. No pip installs."""
import csv,sqlite3,json,math
from pathlib import Path
P=Path(__file__).resolve().parent
out=P/'outputs'
out.mkdir(exist_ok=True)
def read(n):
 with (P/'data'/(n+'.csv')).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def num(x):
 if x in ('–','-'):return None
 return float(x.rstrip('%').replace(',',''))/(100 if x.endswith('%') else 1)
db=sqlite3.connect(':memory:')
db.row_factory=sqlite3.Row
def rows(sql):return [dict(x) for x in db.execute(sql)]
def check(test,label):
 if not test:raise ValueError(label)
 print('PASS',label)
db.executescript("""CREATE TABLE raw(Period TEXT,Pos INTEGER,Member TEXT,Volume REAL,Approved REAL,BD REAL,TD REAL,Reversals REAL,Success REAL,PRIMARY KEY(Period,Member),UNIQUE(Period,Pos));
CREATE TABLE network(Period TEXT PRIMARY KEY,Banks INTEGER,Volume REAL,Crore REAL);""")
for r in read('members'):
 db.execute('INSERT INTO raw VALUES(?,?,?,?,?,?,?,?,?)',(r['Period'],int(r['Pos']),r['Member'],*[num(r[k]) for k in ('Volume','Approved','BD','TD','Reversals','Success')]))
for r in read('network'):
 db.execute('INSERT INTO network VALUES(?,?,?,?)',(r['Period'],int(r['Banks']),num(r['Volume']),num(r['Crore'])))
for f in sorted((P/'sql').glob('*.sql')):db.executescript(f.read_text(encoding='utf8'))
data={}
for n in ['metrics','national','totals','shortlist','scenarios']:
 data[n]=rows('select * from '+n)
t=data['totals']
check([(x['Period'],x['Members']) for x in t]==[('2025-'+m,50) for m in ('03','05','08')],'Three top-50 tables')
check(all(1<=r['Pos']<=50 and r['Volume']>0 and all(0<=r[k]<=1 for k in ['BD','TD','Approved','Success']) for r in data['metrics']),'Volumes and rates')
check(all(abs(r['Approved']+r['TD']+r['BD']-1)<.000151 for r in data['metrics']),'Rounded rates sum to 100 percent')
check(sum(r['Reversals'] is None for r in data['metrics'])==3,'Missing reversal counts preserved')
check([r['Period'] for r in data['national']]==['2025-0'+str(i) for i in range(1,9)],'Continuous network history')
check(sum(r['PrevTD'] is not None for r in data['metrics'] if r['Period']=='2025-08')==49,'August matched panel')
check(all(math.isclose(r['ExtraM'],r['TechM']*r['Share']) and r['ExtraM']<=r['TechM'] for r in data['scenarios']),'Scenario limits')
print('August technical declines (m)',round(t[-1]['TDM'],2))
for n,rr in data.items():
 with (out/(n+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rr[0]);w.writeheader();w.writerows(rr)
with sqlite3.connect(out/'upi.sqlite') as dest:db.backup(dest)
a=t[-1]
check(math.isclose(a['TDM'],112.820682) and math.isclose(a['UnconfirmedM'],12.157696),'August estimates')
check(a['Reviews']==7 and a['Flags']==20,'Review and watchlist counts')
check(math.isclose(data['national'][-1]['Volume'],20008.31),'Network cross-check')
# Update the embedded Power Query rows without modifying any visuals or measures.
# Power BI must be closed first. Keep the original model for reproducible reruns.
bim=P/'powerbi/UPILab.SemanticModel/model.bim'
model=json.loads(bim.read_text(encoding='utf-8-sig'))
for table in model['model']['tables']:
 name=table['name']
 rr=data[{'Remit':'metrics','MacroUPI':'national'}[name]]
 cols=[c['sourceColumn'] for c in table['columns']]
 expr=table['partitions'][0]['source']['expression']
 check(isinstance(expr,list) and expr[1].strip().startswith('#table(') and expr[-4].strip()=='}),','Embedded table '+name)
 def literal(x):
  if isinstance(x,str):
   if '#(' in x or '\n' in x:raise ValueError(x)
   return '"'+x.replace('"','""')+'"'
  return json.dumps(round(x,10) if isinstance(x,float) else x,allow_nan=False)
 expr[2:-4]=['        {'+', '.join(literal(r[c]) for c in cols)+'}'+(',' if i+1<len(rr) else '') for i,r in enumerate(rr)]
temp=bim.with_suffix('.tmp')
temp.write_text(json.dumps(model,indent=2,ensure_ascii=False),encoding='utf8')
temp.replace(bim)
html=(P/'web.template').read_text(encoding='utf8')
(P/'docs/index.html').write_text(html.replace('DATAHERE',json.dumps({k:data[k] for k in ['national','metrics']},ensure_ascii=False).replace('<','\\u003c')),encoding='utf8')
print('Open docs/index.html or powerbi/UPILab.pbip')

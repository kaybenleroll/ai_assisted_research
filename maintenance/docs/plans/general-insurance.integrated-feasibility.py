from datetime import date
from fractions import Fraction as F
from copy import deepcopy
D=date.fromisoformat
# £000; estimate entries replace, rather than add to, prior outstanding estimates.
claims=[
 dict(id='A1',occ='2022-03-01',report='2022-03-05',payments=[('2022-06-01',300),('2023-06-01',80),('2024-06-01',80)],estimates=[('2022-12-01',80),('2023-12-01',40),('2024-12-01',0)]),
 dict(id='A2',occ='2022-05-01',report='2022-05-05',payments=[('2022-06-01',100),('2023-06-01',20),('2024-06-01',20)],estimates=[('2022-12-01',20),('2023-12-01',10),('2024-12-01',0)]),
 dict(id='B1',occ='2023-03-01',report='2023-03-05',payments=[('2023-06-01',200),('2024-06-01',80)],estimates=[('2023-12-01',80),('2024-12-01',30)]),
 dict(id='B2',occ='2023-05-01',report='2023-05-05',payments=[('2023-06-01',100),('2024-06-01',20)],estimates=[('2023-12-01',20),('2024-12-01',10)]),
 dict(id='C1',occ='2024-03-01',report='2024-03-05',payments=[('2024-06-01',400)],estimates=[('2024-12-01',100)]),
 # Known retrospectively: at 2024 valuation this claim has not been reported.
 dict(id='C2',occ='2024-12-20',report='2025-01-10',payments=[('2025-02-01',10)],estimates=[('2025-01-10',30)])]
# 100 identical mechanical splits, with stipulated event allocation (£000).
original=next(c for c in claims if c['id']=='C1')
claims=[c for c in claims if c['id']!='C1']
for i in range(1,101):
 c=deepcopy(original)
 c.update(id=f'C1-{i:03}', payments=[('2024-06-01',4)], estimates=[('2024-12-01',1)], event={'paid':1,'case':1,'ultimate':3})
 claims.append(c)
for c in claims: c.setdefault('event', {'paid':0,'case':0,'ultimate':0})
# Independently hand-added cohort totals, not calculated from the program.
expected={2022:([400,500,600],[500,550,600]),2023:([300,400],[400,440]),2024:([400],[500])}
def triangles(data):
 assert len({c['id'] for c in data})==len(data)
 for c in data:
  assert D(c['occ'])<=D(c['report'])
  for field in ('payments','estimates'):
   rows=c[field]; dates=[D(d) for d,_ in rows]
   assert dates==sorted(set(dates)) and all(d>=D(c['report']) for d in dates)
   assert all(isinstance(x,int) and x>=0 for _,x in rows)
 result={}
 for ay in expected:
  ps=[]; ins=[]
  for y in range(ay,2025):
   v=D(f'{y}-12-31'); paid=case=0
   for c in data:
    if D(c['occ']).year!=ay or D(c['report'])>v: continue
    paid+=sum(x for d,x in c['payments'] if D(d)<=v)
    case+=next((x for d,x in reversed(c['estimates']) if D(d)<=v),0)
   ps.append(paid); ins.append(paid+case)
  result[ay]=(ps,ins)
 return result

# Two homogeneous policy records, each with a full year earned in 2025.
policies=[dict(count=500,start=date(2025,1,1),end=date(2026,1,1)),dict(count=500,start=date(2025,1,1),end=date(2026,1,1))]
def calculate(records, years, policies):
 rows=triangles(records)
 paid={y:[F(x) for x in r[0]] for y,r in rows.items()}
 inc={y:[F(x) for x in r[1]] for y,r in rows.items()}
 def link(j):
  eligible=[r for r in inc.values() if len(r)>j+1]
  return sum(r[j+1] for r in eligible)/sum(r[j] for r in eligible)
 cdf=link(0)*link(1)
 ultimate=inc[2024][-1]*cdf
 # Sum stipulated per-claim event allocations for reported 2024 claims.
 selected=[c for c in records if D(c['occ']).year==2024 and D(c['report'])<=D('2024-12-31')]
 for c in selected:
  e=c['event']; cp=sum(F(x) for d,x in c['payments'] if d<='2024-12-31')
  cc=next((F(x) for d,x in reversed(c['estimates']) if d<='2024-12-31'),F(0))
  assert 0<=e['paid']<=cp and 0<=e['case']<=cc
  assert e['ultimate']>=e['paid']+e['case']
 event_paid,event_case,event_ultimate=(sum(F(c['event'][k]) for c in selected) for k in ('paid','case','ultimate'))
 assert event_ultimate<=ultimate
 ordinary=(ultimate-event_ultimate)*F(105,100)
 gross=[sum(map(F,y)) for y in years]
 ceded=[sum(min(max(F(x)-100,0),150) for x in y) for y in years]
 net=[g-c for g,c in zip(gross,ceded)]
 mean=lambda x:sum(x)/len(x)
 assert all(p['count']>0 and date(2025,1,1)<=p['start']<p['end']<=date(2026,1,1) for p in policies)
 exposure=sum(F(p['count']*(p['end']-p['start']).days,365) for p in policies)
 assert exposure>0
 gp=(ordinary+mean(gross))*1000/exposure/F(7,10)
 np=(ordinary+mean(net)+110)*1000/exposure/F(7,10)
 return dict(cdf=cdf, event_paid=F(event_paid), event_case=F(event_case), event_ultimate=F(event_ultimate), exposure=exposure, ultimate=ultimate,ibnr=ultimate-inc[2024][-1],unpaid=ultimate-paid[2024][-1], ordinary=ordinary,cat=mean(gross),ceded=mean(ceded),gross=gp,net=np,stress=max(net),increment=max(net)-mean(net))
# A single aggregate insured-value proxy (£000) for the same book, not a policy count.
# Intensity times susceptibility is a stipulated toy damage ratio, with no policy limits.
# Full repairs/reinstatement are assumed between events, including in the same year.
def hazard(value):
 assert value>=0
 rows=[(1,F(1,2),F(1,5)),(2,F(1,2),F(3,5)),(3,F(1,2),F(2,5)),(3,F(1,2),F(2,5)),(4,F(1,2),F(1,2))]
 result=[[] for _ in range(5)]
 for year,intensity,susceptibility in rows:
  assert 0<=intensity<=1 and 0<=susceptibility<=1
  result[year].append(value*intensity*susceptibility)
 return result
years=hazard(F(1000))
assert years==[[],[100],[300],[200,200],[250]]
a=calculate(claims,years,policies)
assert tuple(a[k] for k in ('exposure','ultimate','ibnr','unpaid','ordinary','cat','ceded','gross','net','stress','increment'))==(1000,600,100,200,315,210,100,750,F(5350,7),200,90)
changed=deepcopy(claims); changed[5]['payments'][0]=('2024-06-01',14)
b=calculate(changed,years,policies)
assert b['ultimate']-a['ultimate']==12 and b['gross']-a['gross']==18 and b['net']-a['net']==18
y2=deepcopy(years); y2[2]=[350]; c=calculate(claims,y2,policies)
assert c['cat']-a['cat']==10 and c['ceded']==a['ceded'] and c['gross']-a['gross']==F(100,7) and c['net']-a['net']==F(100,7)
print('baseline:',a)
print('claim +10: ultimate +12, gross and net price +18; event +50: cat +10, ceded unchanged, prices +100/7')
print('Increment assumes the expected net catastrophe loss is already funded; illustrative only, not a capital measure.')

from fractions import Fraction as F
# The connected fixture and calculations are embedded above.
ultimate=a['ultimate']; gross_unpaid=a['unpaid']
# 2024-12-31 projected recoverable asset assumes recognition and full collectability; no recovery collected yet.
event_paid=a['event_paid']; event_case=a['event_case']; event_ultimate=a['event_ultimate']; attach=F(100); limit=F(150)
assert event_paid+event_case==200 and event_ultimate-event_paid-event_case==100
recovery=lambda loss:min(max(loss-attach,0),limit)
ultimate_recovery=recovery(event_ultimate); collected=F(0); recovery_receivable=ultimate_recovery-collected
assert gross_unpaid==200 and ultimate_recovery==150 and recovery_receivable==150
net_unpaid=gross_unpaid-recovery_receivable
assert net_unpaid==50
# Independent expected ultimate £650k, BF reported fraction implied by 1.2 CDF.
prior=F(650); latest=ultimate-a['ibnr']; bf=latest+prior*(1-F(1,1)/a['cdf']); bf_unpaid=bf-(latest-(gross_unpaid-a['ibnr']))
assert bf==F(1825,3) and bf_unpaid==F(625,3)
# All claims and recoveries settle in 2025, with no closing reserves.
# Indicated net premium is £ per policy-year; cash amounts are £000.
def cash_scenario(result):
 cash=F(1000); other=F(300)
 receivable=recovery(result['event_ultimate'])
 opening=cash+receivable-result['unpaid']-other
 premium=result['net']*result['exposure']/1000
 expenses=premium*F(1,4)
 cost=result['ordinary']+result['cat']-result['ceded']+110
 base=cash-result['unpaid']+receivable+premium-expenses-cost
 stress=base-result['increment']
 return dict(opening=opening,premium=premium,cost=cost,base=base,stress=stress,closing=stress-other)
scenario=cash_scenario(a)
assert (scenario['opening'],scenario['cost'],scenario['base'],scenario['stress'],scenario['closing'])==(650,535,F(13835,14),F(12575,14),F(8375,14))
print(net_unpaid,bf,bf_unpaid,scenario)
# With fixed aggregate costs, halving exposure doubles the indication per policy;
# total premium and cash remain unchanged under these explicit assumptions.
half=deepcopy(policies)
for p in half: p['count'] //= 2
h=calculate(claims,years,half); hs=cash_scenario(h)
assert h['exposure']==500 and h['net']==2*a['net']
assert hs==scenario
print('half exposure doubles per-policy rate and preserves aggregate cash')

# Changes in the upstream factor and event allocation propagate downstream.
changed_cdf=deepcopy(claims)
changed_cdf[2]['payments'][1]=('2024-06-01',90)
x=calculate(changed_cdf,years,policies)
assert x['cdf']!=a['cdf']
assert latest+prior*(1-1/x['cdf'])!=bf
changed_event=deepcopy(claims)
for c in changed_event:
 if c['id'].startswith('C1-'): c['event']['ultimate']=F(12,5)
x=calculate(changed_event,years,policies)
assert recovery(x['event_ultimate'])==140 and recovery(x['event_ultimate'])!=ultimate_recovery
assert cash_scenario(x)['closing']!=scenario['closing']
print('event ultimate perturbation changes closing cash surplus:',cash_scenario(x)['closing'])
print('CDF and event allocation downstream sensitivities passed')

assert triangles(claims)==expected
assert len([c for c in claims if D(c['occ']).year==2024 and D(c['report'])<=D('2024-12-31')])==100
assert len([c for c in claims if D(c['occ']).year==2024])==101
assert (a['event_paid'],a['event_case'],a['event_ultimate'])==(100,100,300)
bad=deepcopy(claims); bad[5]['event']['paid']=5
try: calculate(bad,years,policies)
except AssertionError: print('overallocated event paid rejected')
else: raise AssertionError('invalid allocation accepted')
bad=deepcopy(claims); bad[5]['payments'][0]=('2024-03-02',4)
try: calculate(bad,years,policies)
except AssertionError: print('pre-report payment rejected')
else: raise AssertionError('invalid payment accepted')
print('100 reported; 101 retrospectively known; triangle targets and event allocation passed')

# Exposure-value sensitivity; policy-year exposure remains unchanged.
higher=calculate(claims,hazard(F(1100)),policies)
assert (higher['cat'],higher['gross'],higher['net'],higher['increment'])==(231,780,780,79)
assert higher['ultimate']==a['ultimate'] and higher['exposure']==a['exposure']
print('insured value +10%: gross/net indications 780/780, stress increment 79 (£000)')

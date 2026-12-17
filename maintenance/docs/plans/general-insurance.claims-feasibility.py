from datetime import date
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
actual=triangles(claims)
assert actual==expected
for ay,(paid,incurred) in actual.items(): print(ay,'paid',paid,'incurred',incurred)
# Test that an invalid pre-report payment fails validation.
bad=deepcopy(claims); bad[0]['payments'][0]=('2022-03-02',300)
try: triangles(bad)
except AssertionError: print('pre-report payment rejected')
else: raise AssertionError('invalid date accepted')
# Test that a changed observation fails the independent expected totals.
bad=deepcopy(claims); bad[0]['payments'][0]=('2022-06-01',301)
assert triangles(bad)!=expected
print('altered amount detected; C2 remains unreported at 2024-12-31')

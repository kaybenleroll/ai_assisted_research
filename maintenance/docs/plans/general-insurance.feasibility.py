from fractions import Fraction as F
inc=[[500,550,600],[400,440],[500]]
paid=[[400,500,600],[300,400],[400]]
def factors(t):
 return [sum(F(r[j+1]) for r in t if len(r)>j+1)/sum(F(r[j]) for r in t if len(r)>j+1) for j in range(2)]
i,p=factors(inc),factors(paid)
ult=[r[-1]*__import__('functools').reduce(lambda a,b:a*b,i[len(r)-1:],F(1)) for r in inc]
bf=F(500)+F(650)*(1-1/(i[0]*i[1]))
years=[[],[100],[300],[200,200],[250]]
oep=sum(max(y,default=0)>250 for y in years)/len(years)
aep=sum(sum(y)>250 for y in years)/len(years)
oep_inclusive=sum(max(y,default=0)>=250 for y in years)/len(years)
aep_inclusive=sum(sum(y)>=250 for y in years)/len(years)
recovery=lambda loss:min(max(loss-100,0),150)
assert i==[F(11,10),F(12,11)] and ult==[600,480,600]
assert p==[F(9,7),F(6,5)] and 400*p[0]*p[1]==F(4320,7)
assert bf==F(1825,3) and (oep,aep)==(.2,.4)
assert (oep_inclusive,aep_inclusive)==(.4,.6)
gross=sum(years[3]); ceded=sum(recovery(x) for x in years[3]); net=gross-ceded
assert (gross,ceded,net)==(400,200,200) and gross==ceded+net
assert [recovery(x) for x in [50,100,200,250,300]]==[0,0,100,150,150]
print('incurred factors',*[str(x) for x in i], 'ultimates',*[str(x) for x in ult])
print('paid factors',*[str(x) for x in p], 'latest ultimate',400*p[0]*p[1])
print('BF latest',bf,'OEP',oep,'AEP',aep,'inclusive OEP/AEP',oep_inclusive,aep_inclusive,'two-event gross/ceded/net',gross,ceded,net,'recoveries',[recovery(x) for x in [50,100,200,250,300]])

# £000, except exposure and output £/policy-year. Prospective model is synthetic.
def bridge(event_years, exposure=1000, historical_ultimate=600, historical_cat=300, trend=0.05, retention=100, limit=150, treaty_premium=110, expense=.25, margin=.05):
    if exposure <= 0 or 1-(expense+margin) <= 1e-12 or not event_years: raise ValueError('invalid denominator')
    if not 0 <= historical_cat <= historical_ultimate or min(retention,limit,treaty_premium)<0: raise ValueError('invalid input')
    if any(x<0 for year in event_years for x in year): raise ValueError('invalid loss')
    ordinary=(historical_ultimate-historical_cat)*(1+trend)
    cat=sum(sum(year) for year in event_years)/len(event_years)
    ceded=sum(sum(min(max(x-retention,0),limit) for x in year) for year in event_years)/len(event_years)
    unit=1000/exposure; load=1-expense-margin
    return ordinary,cat,ceded,(ordinary+cat)*unit/load,(ordinary+cat-ceded+treaty_premium)*unit/load
assert (100+100, 300-100-100, 500-200, 600-300)==(200,100,300,300)
Y=[[],[100],[300],[200,200],[250]]
a=bridge(Y)
assert all(abs(x-y)<1e-9 for x,y in zip(a,(315,210,100,750,5350/7)))
b=bridge([[],[100],[350],[200,200],[250]])
assert abs(b[1]-220)<1e-9 and b[2]==100 and abs(b[3]-a[3]-100/7)<1e-9
assert abs(b[4]-a[4]-100/7)<1e-9
d=bridge(Y,historical_cat=310)
assert abs(d[0]-304.5)<1e-9 and abs(d[3]-a[3]+15)<1e-9 and abs(d[4]-a[4]+15)<1e-9
c=bridge(Y,treaty_premium=0)
assert abs(c[4]-a[4]+1100/7)<1e-9
assert abs((a[1]-a[2])-110)<1e-9
print('ordinary, cat, ceded (£000):',a[:3], 'gross/net premium £:',a[3:])
print('event and treaty perturbations passed')

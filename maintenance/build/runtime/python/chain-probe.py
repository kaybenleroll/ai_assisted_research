import pandas as pd
import chainladder as cl
rows = [(2020,12,100),(2020,24,150),(2020,36,180),(2020,48,198),
        (2021,12,120),(2021,24,168),(2021,36,193.2),(2022,12,80),
        (2022,24,120),(2023,12,110)]
df = pd.DataFrame(rows,columns=['origin','age','cumulative'])
df['valuation'] = pd.to_datetime((df['origin'] + df['age']//12-1).astype(str)+'-12-31')
df['origin'] = pd.to_datetime(df['origin'].astype(str)+'-01-01')
t = cl.Triangle(df,origin='origin',development='valuation',columns='cumulative',cumulative=True)
print(t)
m = cl.MackChainladder().fit(t)
print('ultimate',m.ultimate_)
print('mack std err',m.total_mack_std_err_)
b = cl.BootstrapODPSample(n_sims=100,random_state=42).fit(t)
print('bootstrap shape',b.resampled_triangles_.shape)
import numpy as np
assert np.allclose(m.ultimate_.values.flatten(), [198, 212.52, 154.9132075, 207.3255094])
assert abs(float(m.total_mack_std_err_.values.flatten()[0]) - 20.9556667) < 1e-5
assert b.resampled_triangles_.shape[0] == 100
print('Mack and bootstrap resampling probe passed; ODP process simulation is not tested.')

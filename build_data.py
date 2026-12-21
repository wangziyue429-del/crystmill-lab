"""Export only selected aggregate results; arg = project scratch folder."""
import csv,json,sys,math
from pathlib import Path
root=Path(sys.argv[1]); out=Path(__file__).parent
def rows(path):
    with (root/path).open(encoding='utf-8-sig') as f: return list(csv.DictReader(f))
def num(x):
    v=float(x); return v if math.isfinite(v) else None
def select(row,keys):return {k:num(row[k]) for k in keys}
a='ablation_work/wetmill_ablation/results/'; s='schedule_work/new/wetmill_strategies/results/'; b='schedule_work/original/wetmill_pbm/results/'
keys=['D10_um','D50_um','D90_um','mean_L1_um','mean_L2_um','AR','milling_on_h','milling_energy_J','max_abs_mass_error','solid_total_kg']
data={'ablation':[{'id':r['strategy'],**select(r,keys+['max_delta_T_K','undersat_w_h','dissolved_w_kg'])} for r in rows(a+'summary.csv')], 'strategies':[{'id':r['strategy'],**select(r,keys)} for r in rows(s+'summary.csv')], 'history':{}, 'baseline':[]}
for r in data['ablation']:
    data['history'][r['id']]=[select(x,['t_h','Tc_C','Tw_C','sigma_c','sigma_w','D90_um','AR','N_rps']) for x in rows(a+r['id']+'_history.csv')]
for f,paper in [('crystallizer_only',[1061,280,3.79,1.91e9]),('external_wet_mill',[613,274,2.24,3.4e9])]:
    r=rows(b+f+'.csv')[-1];data['baseline'].append({'id':f,'model':select(r,['L1_c','L2_c','AR_c','mu00_c','mass_err']), 'paper':dict(zip(['L1_c','L2_c','AR_c','mu00_c'],paper))})
(out/'data.js').write_text('window.LAB_DATA = '+json.dumps(data,ensure_ascii=False,separators=(',',':'),allow_nan=False)+';\n',encoding='utf-8')
print('Exported',len(data['ablation']),'ablation cases,',len(data['strategies']),'strategies,',sum(map(len,data['history'].values())),'history rows')

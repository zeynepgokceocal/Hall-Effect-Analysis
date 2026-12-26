"""Run from the repository root with python run_analysis.py."""
import csv
from pathlib import Path
import matplotlib.pyplot as plt
from openpyxl import load_workbook
from hall_analysis import analyze, CURRENT

book = load_workbook('DENEY 3 DATA.xlsx', data_only=True)
rows = []
for _, temp, current, *v in book['Veri Seti 6'].iter_rows(min_row=2, values_only=True):
    assert current == CURRENT and len(v) == 8
    # Subtract reversed-current readings, then subtract reversed-field pairs.
    ac, bd, rev_ac, rev_bd = [(v[i]-v[i+1])/2 for i in range(0,8,2)]
    h_ac, h_bd = (ac-rev_ac)/2, (bd-rev_bd)/2
    assert h_ac*h_bd < 0, 'Check transverse contact orientation'
    hall = abs(h_bd-h_ac)/2
    rh, density = analyze(hall).values()
    rows.append([temp, h_ac, h_bd, hall, rh, density])
rows.sort()
with open('results.csv','w',newline='') as out:
    writer = csv.writer(out)
    writer.writerow(['T_K','AC_mV','BD_mV','abs_VH_mV','abs_RH_m3_C','nH_cm-3'])
    for row in rows:
        writer.writerow([f'{x:.10g}' for x in row])

fig, axes = plt.subplots(1,2,figsize=(9,4),layout='constrained')
for ax, idx, scale, label in zip(axes,[3,5],[1,1e19],['Hall voltage magnitude (mV)','Hall density (10¹⁹ cm⁻³)']):
    bars = ax.bar([f'{r[0]} K' for r in rows],[r[idx]/scale for r in rows],
                  width=.55,color=['#126667','#3152a0'])
    ax.bar_label(bars, fmt='%.4f',padding=5)
    ax.set_ylim(0,ax.get_ylim()[1]*1.16)
    ax.set_title(label,loc='left',pad=12)
    ax.spines[['top','right','left']].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis='y',alpha=.2)
fig.suptitle('GaN   /   5 mA   ·   0.556 T   ·   500 nm',fontsize=15)
fig.savefig('hall.png',dpi=180)

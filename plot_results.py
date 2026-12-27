# Rebuild the chart from recorded numerical results.
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

base=Path(__file__).parent
d=json.loads((base/'results/demo.json').read_text())
bg='#101722'; fg='#e6edf3'; blue='#76a9ff'; teal='#50d8b2'; gray='#8392a7'
fig,ax=plt.subplots(figsize=(8.0,4.1),dpi=125)
fig.patch.set_facecolor(bg); ax.set_facecolor(bg)
ax.tick_params(colors=fg,labelsize=9)
ax.xaxis.label.set_color(fg); ax.yaxis.label.set_color(fg)
for spine in ax.spines.values(): spine.set_color('#354155')
ax.grid(axis='y',color='#354155',alpha=.5); ax.set_axisbelow(True)

s=json.loads((base/'results/treasury_study.json').read_text()); obs=s['observations']; t=s['maturity_years']
for ix,c in [(0,blue),(-1,teal)]:
    a=obs[ix]; ax.plot(t,a['observed_pct'],marker='o',ms=3,color=c,label=a['date'])
    ax.plot(t,a['fitted_pct'],linestyle='--',color=c,alpha=.7)
ax.set_xlabel('Maturity (years)'); ax.set_ylabel('Par yield (%)'); ax.legend(frameon=False,labelcolor=fg)

ax.set_title('U.S. Treasury par curves · December 2024',loc='left',color=fg,pad=13,fontsize=14,fontweight='bold')
fig.text(.11,.025,'Source: U.S. Department of the Treasury • selected historical snapshots',color='#a7b6c8',fontsize=9)
fig.tight_layout(rect=(0,.05,1,1))
fig.savefig(base/'results/figure.png',facecolor=bg)
plt.close(fig)

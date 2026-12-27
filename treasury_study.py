"""Descriptive Nelson-Siegel fit to reported par yields, not a zero curve."""
import csv
import json
from pathlib import Path
import numpy as np
from bonds import fit_curve,nelson_siegel
def run():
    path=Path(__file__).parent/"data/treasury_par_yields.csv"
    t=np.array([1/12,2/12,3/12,4/12,.5,1,2,3,5,7,10,20,30])
    results=[]
    with path.open() as f:
        for row in csv.DictReader(f):
            y=np.array([float(v)/100 for k,v in row.items() if k!="date"])
            fit=fit_curve(t,y)
            results.append({"date":row["date"],"10y_minus_2y_bps":float((y[10]-y[6])*10000),
                            "rmse_bps":fit["rmse"]*10000,"parameters":fit["parameters"],
                            "observed_pct":(100*y).tolist(),"fitted_pct":(100*nelson_siegel(t,*fit["parameters"])).tolist()})
    return {"source":"U.S. Treasury, daily par yield curve rates, Dec 2024","maturity_years":t.tolist(),
            "interpretation":"Descriptive par-yield fit; no arbitrage-free zero curve inferred","observations":results}
if __name__=="__main__":
    print(json.dumps(run(),indent=2,allow_nan=False))

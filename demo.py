import numpy as np
from bonds import *
def run():
    maturities=np.array([.25,.5,1,2,3,5,7,10,20,30])
    yields=nelson_siegel(maturities,.041,-.014,.012,2.2)
    return {"data":"hypothetical curve, not Treasury observations",
            "bond":sensitivities(100,.04,10,.045),
            "yield_price":[{"yield":y,"price":price(100,.04,10,y)} for y in [.02,.03,.04,.05,.06,.07]],
            "bootstrapped_spot":bootstrap_par([.03,.035,.038,.04,.042]).tolist(),
            "curve":{"maturity":maturities.tolist(),"input":yields.tolist(),"fit":fit_curve(maturities,yields)}}

if __name__ == "__main__":
    import json
    print(json.dumps(run(),indent=2,allow_nan=False))

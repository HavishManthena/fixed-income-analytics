"""Regular fixed-coupon bonds; annual quoted yields compounded by frequency."""
import numpy as np
from scipy.optimize import brentq,least_squares

def cashflows(face,coupon,years,frequency=2):
    n=int(round(years*frequency))
    if face<=0 or coupon<0 or frequency<1 or n<1 or not np.isclose(n,years*frequency):
        raise ValueError("regular positive maturity bond required")
    times=np.arange(1,n+1)/frequency
    cf=np.full(n,face*coupon/frequency); cf[-1]+=face
    return times,cf

def price(face,coupon,years,yield_rate,frequency=2):
    t,cf=cashflows(face,coupon,years,frequency)
    if yield_rate<=-frequency: raise ValueError("invalid yield")
    return float(cf@(1+yield_rate/frequency)**(-t*frequency))

def ytm(market_price,face,coupon,years,frequency=2):
    if market_price<=0: raise ValueError("positive price required")
    return float(brentq(lambda y:price(face,coupon,years,y,frequency)-market_price,-frequency+.0001,100.))

def sensitivities(face,coupon,years,yield_rate,frequency=2):
    t,cf=cashflows(face,coupon,years,frequency); base=1+yield_rate/frequency
    if base<=0: raise ValueError("invalid yield")
    pv=cf*base**(-t*frequency); p=pv.sum()
    mac=t@pv/p; mod=mac/base
    conv=(t*(t+1/frequency))@pv/(p*base**2)
    return {"price":float(p),"macaulay_years":float(mac),"modified_years":float(mod),"convexity":float(conv),"dv01":float(p*mod*.0001)}

def spot_price(times,flows,spot_rates):
    t,cf,z=map(lambda a:np.asarray(a,float),(times,flows,spot_rates))
    if t.ndim!=1 or cf.shape!=t.shape or z.shape!=t.shape or (t<=0).any() or not np.isfinite([t,cf,z]).all(): raise ValueError("invalid cash flow curve")
    return float(cf@np.exp(-t*z))

def bootstrap_par(par_rates):
    """Annual par-coupon rates at consecutive integer maturities."""
    r=np.asarray(par_rates,float)
    if r.ndim!=1 or not len(r) or not np.isfinite(r).all() or (r<=-1).any(): raise ValueError("invalid par rates")
    dfs=[]
    for y in r:
        df=(1-y*sum(dfs))/(1+y)
        if df<=0: raise ValueError("nonpositive discount factor")
        dfs.append(df)
    d=np.asarray(dfs)
    return -np.log(d)/np.arange(1,len(d)+1)

def nelson_siegel(t,b0,b1,b2,tau):
    t=np.asarray(t,float)
    if tau<=0 or (t<=0).any(): raise ValueError("positive maturity and tau")
    x=t/tau; a=-np.expm1(-x)/x
    return b0+b1*a+b2*(a-np.exp(-x))

def fit_curve(t,y):
    t=np.asarray(t,float); y=np.asarray(y,float)
    if t.ndim!=1 or y.shape!=t.shape or len(t)<4 or (t<=0).any() or not np.isfinite([t,y]).all(): raise ValueError("invalid curve")
    fits=[least_squares(lambda p:nelson_siegel(t,*p)-y,[y[-1],y[0]-y[-1],0,guess],bounds=([-1,-2,-2,.05],[1,2,2,30])) for guess in [.5,2,5]]
    res=min(fits,key=lambda a:a.cost)
    if not res.success: raise RuntimeError(res.message)
    return {"parameters":res.x.tolist(),"rmse":float(np.sqrt(np.mean(res.fun**2)))}

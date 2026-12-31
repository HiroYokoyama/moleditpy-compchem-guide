"""Isotope effect of CH4 + OH against CD4 + OH from the Hessians. Run in this folder."""
import numpy as np
import thermo as t
f="oh_ts.hess"
el,m,X,H=t.read(f); e2,m2,X2,H2=t.read("ch4.hess")
D=2.014
def fr(m,X,H): return t.freqs(m,X,H)[0]
def lnQ(m,X,H,T,ts=False):
    w=fr(m,X,H); im=abs(w[0]) if ts else 0
    if ts: w=w[1:]
    x=t.h*t.c*w/(t.kB*T); I=t.moments(m,X)
    return 1.5*np.log(m.sum())+.5*np.log(np.prod(I/1e-46)), -x.sum()/2, -np.log1p(-np.exp(-x)).sum(), im
md=m.copy(); 
for i in range(len(el)):
    if el[i]=="H" and np.linalg.norm(X[i]-X[0])*t.bohr*1e10<1.5: md[i]=D
m2d=np.array([D if e=="H" else q for e,q in zip(e2,m2)])
print(md, fr(m,X,H).round(0), fr(md,X,H).round(0))
def wig(v,T): u=t.h*t.c*v/(t.kB*T); return 1+u*u/24
for T in(298.15,400,500):
    a=lnQ(m,X,H,T,True); b=lnQ(md,X,H,T,True); c=lnQ(m2,X2,H2,T); d=lnQ(m2d,X2,H2,T)
    p=[(a[i]-b[i])-(c[i]-d[i]) for i in range(3)]
    print(T,"MMI %.3f ZPE %.3f EXC %.3f"%tuple(np.exp(p)),"KIE %.2f"%np.exp(sum(p)),"kappa %.2f %.2f"%(wig(a[3],T),wig(b[3],T)),"with W %.2f"%(np.exp(sum(p))*wig(a[3],T)/wig(b[3],T)))

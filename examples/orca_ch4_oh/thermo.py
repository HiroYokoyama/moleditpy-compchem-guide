"""Gibbs energies and isotope effects from ORCA .hess files (rigid rotor, harmonic oscillator or quasi-RRHO)."""
import re
import numpy as np
h,kB,NA,c,R=6.62607015e-34,1.380649e-23,6.02214076e23,2.99792458e10,8.31446261815324
amu,bohr,Eh=1.66053906660e-27,5.29177210903e-11,4.3597447222071e-18
KCAL=4184.0
def read(f):
    t=open(f).read()
    a=t.split("$atoms\n")[1].split("\n"); n=int(a[0]); A=[l.split() for l in a[1:n+1]]
    el=[x[0] for x in A]; m=np.array([float(x[1]) for x in A]); X=np.array([[float(y) for y in x[2:5]] for x in A])
    b=t.split("$hessian\n")[1].split("\n"); N=int(b[0]); H=np.zeros((N,N)); i=1; k=0
    while k<N:
        cols=[int(x) for x in b[i].split()]
        for r in range(N): H[r,cols]=[float(x) for x in b[i+1+r].split()[1:]]
        k+=len(cols); i+=N+1
    return el,m,X,(H+H.T)/2
def freqs(m,X,H):
    n=len(m); s=np.sqrt(np.repeat(m,3)); X=X-(m[:,None]*X).sum(0)/m.sum()
    T=[]
    for a in range(3):
        v=np.zeros((n,3)); v[:,a]=1; T.append(v.ravel()*s)
        e=np.zeros(3); e[a]=1; T.append(np.cross(e,X).ravel()*s)
    u,w,_=np.linalg.svd(np.array(T).T,full_matrices=False); u=u[:,w>1e-4*w[0]]
    P=np.eye(3*n)-u@u.T
    ev=np.linalg.eigvalsh(P@(H/np.outer(s,s))@P)
    ev=np.delete(ev,np.argsort(abs(ev))[:u.shape[1]])
    f=np.sign(ev)*np.sqrt(abs(ev)*Eh/bohr**2/amu)/(2*np.pi*c); return np.sort(f),3*n-u.shape[1]
def moments(m,X):
    X=X-(m[:,None]*X).sum(0)/m.sum(); I=np.zeros((3,3))
    for q,x in zip(m,X): I+=q*(x@x*np.eye(3)-np.outer(x,x))
    return np.linalg.eigvalsh(I)*amu*bohr**2
def thermo(m,X,H,T=298.15,sigma=1,g=1,p=101325.0,w0=None,Bav=1e-44):
    f,_=freqs(m,X,H); f=f[f>0]; M=m.sum()*amu
    qt=(2*np.pi*M*kB*T/h**2)**1.5*kB*T/p; St=R*(np.log(qt)+2.5)
    I=moments(m,X)
    if len(m)==1: Sr=Er=0.0
    elif I[0]<1e-3*I[1]: q=8*np.pi**2*I[1]*kB*T/(sigma*h*h); Sr=R*(np.log(q)+1); Er=R*T
    else: q=np.sqrt(np.pi*np.prod(8*np.pi**2*I*kB*T/h**2))/sigma; Sr=R*(np.log(q)+1.5); Er=1.5*R*T
    x=h*c*f/(kB*T); Sv=R*(x/np.expm1(x)-np.log1p(-np.exp(-x))); Ev=R*T*(x/2+x/np.expm1(x)); 
    if w0:
        mu=h/(8*np.pi**2*c*f); mu=mu*Bav/(mu+Bav); Sf=R*(0.5+0.5*np.log(8*np.pi**3*mu*kB*T/h**2)); w=1/(1+(w0/f)**4); Sv=w*Sv+(1-w)*Sf
    ZPE=0.5*h*c*f.sum()*NA; Hc=Ev.sum()+Er+1.5*R*T+R*T; S=St+Sr+Sv.sum()+R*np.log(g)
    return dict(ZPE=ZPE/KCAL,H=Hc/KCAL,S=S/4.184,Sv=Sv.sum()/4.184,G=(Hc-T*S)/KCAL,f=f)

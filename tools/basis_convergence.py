# Full CI energies of He and H- in one-center Gaussian basis sets, for the tables in
# docs/ELECTRONIC_STRUCTURE.md. The basis sets come from basissetexchange.org.
# Exact energies in hartree: He -2.903724, He at the HF limit -2.861680, H- -0.527751.
import json,numpy as np,urllib.request as Q
from math import gamma
from scipy.linalg import eigh
from concurrent.futures import ThreadPoolExecutor as T
def basis(a):
    n,z=a; u=f"https://www.basissetexchange.org/api/basis/{n}/format/json/?elements={z}"
    d=json.loads(Q.urlopen(Q.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=30).read())["elements"][str(z)]["electron_shells"]
    return a,[(s["angular_momentum"][0],np.array(s["exponents"],float),np.array(c,float)) for s in d for c in s["coefficients"]]
x=np.linspace(-14,5.2,6000);r=np.exp(x);w=r*(x[1]-x[0])
def p3(l,k,m): # (l k m;000)^2
    t,g=np.polynomial.legendre.leggauss(20);P=lambda n:np.polynomial.legendre.legval(t,[0]*n+[1]);return .5*(g*P(l)*P(k)*P(m)).sum()
def run(B,Z):
    L={}
    for l,e,c in B:
        N=np.sqrt(2*(2*e)**(l+1.5)/gamma(l+1.5)); L.setdefault(l,[]).append((e,c*N))
    F={};H={}
    for l,fs in L.items():
        u=np.array([sum(c*np.exp(-e*r*r) for e,c in zip(*f))*r**(l+1) for f in fs])
        du=np.array([sum(c*((l+1)-2*e*r*r) *np.exp(-e*r*r) for e,c in zip(*f))*r**l for f in fs])
        S=(u*w)@u.T; h=.5*(du*w)@du.T+(u*w*(l*(l+1)/2/r**2-Z/r))@u.T
        s,V=np.linalg.eigh(S);X=V/np.sqrt(s);F[l]=X.T@u;H[l]=X.T@h@X
    eh=np.linalg.eigvalsh(H[0])[0]
    def Rk(a,b,k): # (a(1)a'(1)|k|b(2)b'(2)) tensors
        na,nb,ma,mb=F[a],F[b],0,0
        rho=np.einsum("ix,jx->ijx",na,nb).reshape(-1,len(r))
        lo=np.cumsum(rho*w*r**k,1)-.5*rho*w*r**k;hi=rho*w/r**(k+1);hi=np.cumsum(hi[:,::-1],1)[:,::-1]-.5*hi
        v=lo/r**(k+1)+hi*r**k;return ((rho*w)@v.T).reshape(len(na),len(nb),len(na),len(nb))
    ls=sorted(F);off={};n=0
    for l in ls: off[l]=n;n+=len(F[l])**2
    M=np.zeros((n,n))
    for a in ls:
        na=len(F[a]);I=np.eye(na);M[off[a]:off[a]+na*na,off[a]:off[a]+na*na]+=np.kron(H[a],I)+np.kron(I,H[a])
        for b in ls:
            nb=len(F[b]);G=np.zeros((na,na,nb,nb))
            for k in range(abs(a-b),a+b+1,2): G+=np.sqrt((2*a+1)*(2*b+1))*p3(a,k,b)*Rk(a,b,k).transpose(0,2,1,3)
            M[off[a]:off[a]+na*na,off[b]:off[b]+nb*nb]+=G.reshape(na*na,nb*nb)
    g=Rk(0,0,0);h=H[0];c=np.linalg.eigh(h)[1][:,0];E=0
    for _ in range(400):
        D=np.outer(c,c);f=h+np.einsum("ijkl,kl->ij",g,D);e=c@h@c+c@f@c
        n_=np.linalg.eigh(f)[1][:,0];n_*=np.sign(n_@c);c2=.6*c+.4*n_;c=c2/np.linalg.norm(c2)
    return e,np.linalg.eigvalsh(M)[0],eh
J=[(p+f"cc-pV{X}Z",z) for X in "DTQ5" for z in(1,2) for p in(("","aug-") if z==1 else ("",))]
with T(4) as t: D=dict(t.map(basis,J))
ex=-2.903724-(-2.861680);C={}
for X,n in zip("DTQ5",(2,3,4,5)):
    hf,ci,_=run(D[f"cc-pV{X}Z",2],2);C[n]=ci-hf;print("He",X,f"HF {hf:.6f} err {1e3*(hf+2.861680):.3f} mEh corr {ci-hf:.6f} {100*(ci-hf)/ex:.1f}% missing {(ci-hf-ex)*627.5095:.2f} kcal FCI {ci:.6f}")
for a,b in((2,3),(3,4),(4,5)):
    e=(b**3*C[b]-a**3*C[a])/(b**3-a**3);print("CBS",a,b,f"{e:.6f} {100*e/ex:.1f}% diff {(e-ex)*627.5095:.2f}")
for X in "DTQ5":
    for p in("","aug-"):
        hf,ci,h1=run(D[f"{p}cc-pV{X}Z",1],1);print("H-",p+X,f"FCI {ci:.5f} H {h1:.6f} EA {(h1-ci)*27.21138:.3f} eV")

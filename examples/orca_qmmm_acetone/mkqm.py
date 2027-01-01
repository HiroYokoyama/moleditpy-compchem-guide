import math,sys
L=open('acetone.xyz').read().split('\n'); n=int(L[0]); A=[(a[0],*map(float,a[1:4])) for a in (l.split() for l in L[2:2+n])]
iO=[i for i,a in enumerate(A) if a[0]=='O'][0]; heavy=range(n)
g=open('snap.gro').read().split('\n'); p=0; k=0; jobs=[]
def sub(a,b): return [x-y for x,y in zip(a,b)]
while p<len(g) and g[p].strip():
    N=int(g[p+1]); at=[[float(l[20+8*i:28+8*i])*10 for i in range(3)] for l in g[p+2:p+2+N]]; box=float(g[p+2+N].split()[0])*10; p+=N+3; k+=1
    if k>50: break
    # the restrained solute only translates: shift the DFT geometry onto it
    s=at[:n]; ref=s[0]; s=[[x-box*round((x-r)/box) for x,r in zip(q,ref)] for q in s]
    cs=[sum(q[i] for q in s)/n for i in range(3)]; ca=[sum(a[i+1] for a in A)/n for i in range(3)]
    fit=[[a[i+1]-ca[i] for i in range(3)] for a in A]
    rms=math.sqrt(sum(sum((u-v)**2 for u,v in zip(f,sub(q,cs))) for f,q in zip(fit,s))/n)
    W=[]
    for i in range(n,N,3):
        o=sub(at[i],cs); sh=[box*round(x/box) for x in o]
        w=[sub(sub(at[i+j],cs),sh) for j in range(3)]
        # keep each water whole
        w=[w[0]]+[[x-box*round((x-r)/box) for x,r in zip(h,w[0])] for h in w[1:]]; W.append((math.dist(w[0],fit[iO]),w))
    W.sort(key=lambda t:t[0]); print(k,N,round(rms,3),[round(t[0],2) for t in W[:6]])
    for nq,mm in ((0,1),(2,1),(5,1),(10,1),(5,0)):
        if nq==10 and k%2: continue
        nm=f's{k:02d}_q{nq}'+('' if mm else 'n')
        q=''.join('%s %.5f %.5f %.5f\n'%(A[i][0],*fit[i]) for i in range(n))+''.join('%s %.5f %.5f %.5f newgto "def2-SVP" end\n'%(e,*x) for t in W[:nq] for e,x in zip('OHH',t[1]))
        pc=[(c,x) for t in W[nq:] if max(map(abs,t[1][0]))<16 for c,x in zip((-.834,.417,.417),t[1])]
        open(nm+'.pc','w').write(f'{len(pc)}\n'+''.join('%.3f %.5f %.5f %.5f\n'%(c,*x) for c,x in pc))
        open(nm+'.inp','w').write('! wB97X-D3 ma-def2-TZVP def2/J RIJCOSX TightSCF\n%maxcore 2500\n'+(f'%pointcharges "{nm}.pc"\n' if mm else '')+'%tddft\n nroots 3\n tda false\nend\n* xyz 0 1\n'+q+'*\n'); jobs.append((nq,nm))
jobs.sort(); 
ref=''.join('%s %.5f %.5f %.5f\n'%(A[i][0],*fit[i]) for i in range(n))
for nm,x in (('gas',''),('cpcm','CPCM(water)'),('smd','')):
    open(nm+'.inp','w').write(f'! wB97X-D3 ma-def2-TZVP def2/J RIJCOSX TightSCF {x}\n%maxcore 2500\n'+('%cpcm smd true\n smdsolvent "water"\nend\n' if nm=='smd' else '')+'%tddft\n nroots 3\n tda false\nend\n* xyz 0 1\n'+ref+'*\n')
open('list','w').write('gas\ncpcm\nsmd\n'+''.join(j[1]+'\n' for j in jobs))

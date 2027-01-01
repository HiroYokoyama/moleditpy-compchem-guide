import sys,math
# DFT geometry -> gro (nm)
L=open('acetone.xyz').read().split('\n'); n=int(L[0]); A=[(a[0],*map(float,a[1:4])) for a in (l.split() for l in L[2:2+n])]
c=[sum(a[i] for a in A)/n for i in (1,2,3)]
with open('ac.gro','w') as f:
    f.write('acetone\n%5d\n'%n)
    for i,a in enumerate(A): f.write('%5d%-5s%5s%5d%8.3f%8.3f%8.3f\n'%(1,'ACN',a[0]+str(i+1),i+1,*[(a[k+1]-c[k])/10+1.75 for k in range(3)]))
    f.write('   3.5 3.5 3.5\n')
d=lambda a,b: math.dist(a[1:],b[1:]); iO=[i for i,a in enumerate(A) if a[0]=='O'][0]
iC=min((i for i,a in enumerate(A) if a[0]=='C'),key=lambda i:d(A[i],A[iO]))
ty={}
for i,a in enumerate(A): ty[i]=('opls_281',-.47) if i==iO else ('opls_280',.47) if i==iC else ('opls_135',-.18) if a[0]=='C' else ('opls_282',.06)
m={'O':15.9994,'C':12.011,'H':1.008}
with open('topol.top','w') as f:
    f.write('#include "oplsaa.ff/forcefield.itp"\n[ moleculetype ]\nACN 4\n[ atoms ]\n')
    for i,a in enumerate(A): f.write(f'{i+1} {ty[i][0]} 1 ACN {a[0]}{i+1} {i+1} {ty[i][1]} {m[a[0]]}\n')
    f.write('[ bonds ]\n')
    for i in range(n):
        for j in range(i):
            if d(A[i],A[j])<(1.25 if 'H' in (A[i][0],A[j][0]) else 1.7): f.write(f'{j+1} {i+1} 5\n')
    f.write('[ position_restraints ]\n'); [f.write(f'{i+1} 1 100000 100000 100000\n') for i in range(n)]
    f.write('#include "oplsaa.ff/tip3p.itp"\n[ system ]\nacetone in water\n[ molecules ]\nACN 1\n')

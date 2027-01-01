%chk=cyclobutadiene_gimic.chk
%nproc=4
%mem=8gb
#p PBE1PBE/Def2TZVP scf=tight int=(ultrafine,NoBasisTransform) nosymm nmr=giao iop(10/33=2)

cyclobutadiene

0 1
C 0.783146 0.664093 0.000001
C -0.783146 0.664093 -0.000001
C 0.783146 -0.664093 -0.000001
C -0.783146 -0.664093 0.000001
H 1.546856 1.429127 0.000003
H -1.546854 1.429127 -0.000002
H 1.546855 -1.429127 -0.000001
H -1.546855 -1.429128 0.000002


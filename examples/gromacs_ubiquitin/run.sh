# Ubiquitin (PDB 1UBQ) in water with 0.15 mol/L NaCl: three independent runs of 50 ns
gmx pdb2gmx -f protein.pdb -ff amber99sb-ildn -water tip3p -ignh -o p.gro
gmx editconf -f p.gro -o box.gro -bt dodecahedron -d 1.2
gmx solvate -cp box.gro -cs spc216.gro -p topol.top -o solv.gro
gmx grompp -f em.mdp -c solv.gro -p topol.top -o ions.tpr -maxwarn 1
echo SOL | gmx genion -s ions.tpr -p topol.top -o start.gro -neutral -conc 0.15
gmx grompp -f em.mdp -c start.gro -p topol.top -o em.tpr
gmx mdrun -deffnm em
gmx select -s em.tpr -select '"core" name CA and resid 1 to 70; "all" name CA' -on ca.ndx
for r in 1 2 3; do
  mkdir -p r$r
  sed "s/^gen-seed .*/gen-seed    = $((100 + r))/" nvt.mdp > r$r/nvt.mdp
  gmx grompp -f r$r/nvt.mdp -c em.gro -r em.gro -p topol.top -o r$r/nvt.tpr
  gmx mdrun -deffnm r$r/nvt
  gmx grompp -f npt.mdp -c r$r/nvt.gro -t r$r/nvt.cpt -r em.gro -p topol.top -o r$r/npt.tpr
  gmx mdrun -deffnm r$r/npt
  gmx grompp -f md.mdp -c r$r/npt.gro -t r$r/npt.cpt -p topol.top -o r$r/md.tpr
  gmx mdrun -deffnm r$r/md
  for g in 0 1; do
    printf "$g\n$g\n" | gmx rms -s em.tpr -f r$r/md.xtc -n ca.ndx -o r$r/rmsd_$g.xvg
    echo $g | gmx rmsf -s r$r/md.tpr -f r$r/md.xtc -n ca.ndx -b 5000 -res -o r$r/rmsf_$g.xvg
  done
done

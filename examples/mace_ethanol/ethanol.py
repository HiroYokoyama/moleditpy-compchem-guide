from ase import units
from ase.build import molecule
from ase.io import Trajectory, read, write
from ase.md.langevin import Langevin
from ase.md.velocitydistribution import MaxwellBoltzmannDistribution
from ase.optimize import BFGS
from ase.vibrations import Vibrations
from mace.calculators import mace_off

atoms = molecule("CH3CH2OH")
atoms.calc = mace_off(model="medium", device="cuda", default_dtype="float64")

BFGS(atoms).run(fmax=0.01)
print("energy", atoms.get_potential_energy())
write("ethanol_opt.xyz", atoms)

vib = Vibrations(atoms, name="vib")
vib.run()
vib.summary()

MaxwellBoltzmannDistribution(atoms, temperature_K=500)
md = Langevin(atoms, 0.5 * units.fs, temperature_K=500, friction=0.01 / units.fs)
md.attach(Trajectory("md.traj", "w", atoms).write, interval=100)
md.run(20000)
write("snapshots.xyz", read("md.traj", "20::20"))

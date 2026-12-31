"""ORCA calculations behind the tables and curves of WAVEFUNCTION and the basis set tables of
ELECTRONIC_STRUCTURE.

    python orca_calculations.py write DIR    # one input per calculation
    python orca_calculations.py read DIR     # DIR/*.out -> DIR/results.json
"""
import json
import re
import sys
from pathlib import Path

R = [0.75, 0.85, 0.917, 1.0, 1.15, 1.3, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0]
HEAD = "! {} VeryTightSCF\n{}\n* xyz {} {}\n{}\n*\n"
MOL = {
    "h2o": "O 0 0 .1173\nH 0 .7572 -.4692\nH 0 -.7572 -.4692",
    "c2h4": "C 0 0 .6695\nC 0 0 -.6695\nH 0 .9289 1.2321\nH 0 -.9289 1.2321\nH 0 .9289 -1.2321\nH 0 -.9289 -1.2321",
    "co": "C 0 0 0\nO 0 0 1.1283",
    "o3": "O 0 0 0\nO 0 1.0885 .6697\nO 0 -1.0885 .6697",
    "c2": "C 0 0 0\nC 0 0 1.2425",
}


def inputs():
    def one(name, keys, xyz, block="", q=0, m=1):
        return name, HEAD.format(keys, block, q, m, xyz)

    for r in R:
        # bond of HF in cc-pVDZ, 1s of F frozen, against full CI
        xyz = f"F 0 0 0\nH 0 0 {r}"
        yield one(f"hf_cc_{r}", "RHF cc-pVDZ CCSD(T)", xyz, "%mdci MaxIter 300 end")
        yield one(f"hf_mp2_{r}", "RHF cc-pVDZ MP2", xyz)
        yield one(f"hf_cisd_{r}", "RHF cc-pVDZ CISD", xyz, "%mdci MaxIter 300 end")
        cas = "%casscf nel 8 norb 5 mult 1 nroots 1 PTMethod SC_NEVPT2 end"
        yield one(f"hf_cas_{r}", "cc-pVDZ", xyz, cas)
        # every configuration of 8 electrons in the 18 orbitals: 9 363 600 determinants
        scf = one("", "RHF cc-pVDZ", xyz, '%base "scf"')[1]
        fci = '%base "fci"\n%moinp "scf.gbw"\n%maxcore 24000\n'
        # near dissociation a 1Pi state is almost degenerate: solve for 3 states, take the lowest
        n = 3 if r >= 3 else 1
        fci += f"%casscf nel 8 norb 18 mult 1 nroots {n} cistep csfci etol 1e-9 end"
        fci = one("", "cc-pVDZ NoIter MORead", xyz, fci)[1]
        yield f"hf_fci_{r}", scf + "\n$new_job\n" + fci
    for r in (0.7414, 3.0):
        # 2 x 2 CI problem of H2 in a minimal basis
        cas = "%casscf nel 2 norb 2 mult 1 nroots 3 end"
        yield one(f"h2_{r}", "STO-3G", f"H 0 0 0\nH 0 0 {r}", cas)
        yield one(f"h2rhf_{r}", "RHF STO-3G", f"H 0 0 0\nH 0 0 {r}")
    for n, xyz in (1, "Ne 0 0 0"), (2, "Ne 0 0 0\nNe 0 0 100"):
        for m in "MP2", "CISD", "CCSD":
            yield one(f"ne{n}_{m.lower()}", f"RHF cc-pVDZ {m}", xyz)
    for n, xyz in MOL.items():
        yield one(f"t1_{n}", "RHF cc-pVTZ CCSD", xyz)
    for x in "DTQ56":
        # for two electrons, CCSD is full CI
        yield one(f"he_{x}", f"RHF cc-pV{x}Z CCSD", "He 0 0 0")
        yield one(f"hemp2_{x}", f"RHF cc-pV{x}Z MP2", "He 0 0 0")
    for x in "DTQ5":
        for p in "", "aug-":
            yield one(f"hm_{p}{x}", f"RHF {p}cc-pV{x}Z CCSD", "H 0 0 0", q=-1)
            yield one(f"h_{p}{x}", f"UHF {p}cc-pV{x}Z", "H 0 0 0", m=2)


def read(folder):
    out = {}
    for f in sorted(folder.glob("*.out")):
        t = f.read_text(errors="replace")

        def last(pattern):
            v = re.findall(pattern + r"\s*\.*\s*:?\s*(-?\d+\.\d+)", t)
            return float(v[-1]) if v else None

        out[f.stem] = {
            "ok": "ORCA TERMINATED NORMALLY" in t,
            "final": last("FINAL SINGLE POINT ENERGY"),
            "scf": last(r"Total Energy\s+:"),
            "ccsd": last(r"E\(CCSD\)"),
            "t1": last("T1 diagnostic"),
            "roots": [float(x) for x in re.findall(r"ROOT\s+\d+:\s+E=\s*(-?\d+\.\d+)", t)],
        }
    (folder / "results.json").write_text(json.dumps(out, indent=1))
    return out


if __name__ == "__main__":
    folder = Path(sys.argv[2])
    if sys.argv[1] == "write":
        for name, text in inputs():
            (folder / f"{name}.inp").write_text(text, newline="\n")
    else:
        for k, v in read(folder).items():
            print(k, v)

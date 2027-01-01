"""Draw the molecular structures of the pages in the 3D view of MoleditPy.

    python tools/draw_structures.py            draw all pictures
    python tools/draw_structures.py complexes  draw one of them

Needs MoleditPy (pip install moleditpy) and a display. The structures are read
from examples/. The settings of MoleditPy are not changed: the program runs with
an empty temporary home folder.
"""

import json
import os
import re
import sys
import tempfile
import time
from pathlib import Path

HOME = Path(tempfile.mkdtemp())
(HOME / ".moleditpy").mkdir()
(HOME / ".moleditpy" / "settings.json").write_text(json.dumps({"background_color": "#FFFFFF", "show_3d_axes": False, "projection_mode": "Orthographic"}))
os.environ["HOME"] = os.environ["USERPROFILE"] = str(HOME)

import matplotlib
import numpy as np
import pyvista as pv
from PIL import Image, ImageChops, ImageDraw, ImageFont
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QSplitter
from rdkit import Chem
from rdkit.Chem import rdDetermineBonds
from rdkit.Geometry import Point3D

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES, OUT = ROOT / "examples", ROOT / "img"
FONT = str(Path(matplotlib.get_data_path()) / "fonts" / "ttf" / "DejaVuSans.ttf")
INK = (15, 23, 42)
RADII = {"H": 0.31, "C": 0.76, "N": 0.71, "O": 0.66, "S": 1.05, "Cl": 1.02, "Si": 1.15, "Fe": 1.5, "Co": 1.5, "Cu": 0.1}
norm = np.linalg.norm
app = window = None


def start():
    global app, window
    app = QApplication(["moleditpy"])
    from moleditpy.ui.main_window import MainWindow

    window = MainWindow()
    window.setGeometry(20, 40, 1500, 820)
    window.show()
    pump(1)
    for s in window.findChildren(QSplitter):
        if s.orientation() == Qt.Orientation.Horizontal:
            s.setSizes([0] + [1500] * (s.count() - 1))
    pump(0.4)


def pump(seconds):
    end = time.time() + seconds
    while time.time() < end:
        app.processEvents()
        time.sleep(0.01)


# ---- reading structures: a list of (element, position in angstrom)
def atoms_from(lines):
    return [(a[0], np.array([float(x) for x in a[1:4]])) for a in (line.split() for line in lines)]


def read_xyz(name, frame=0):
    lines = (EXAMPLES / name).read_text().split("\n")
    n = int(lines[0])
    return atoms_from(lines[frame * (n + 2) + 2 : frame * (n + 2) + 2 + n])


def read_input(name):
    lines = (EXAMPLES / name).read_text().split("\n")
    first = next(i for i, line in enumerate(lines) if line.startswith("* xyz")) + 1
    return atoms_from(lines[first : lines.index("*", first)])


def read_output(name):
    text = (EXAMPLES / name).read_text(encoding="utf-8", errors="replace")
    block = text[text.rindex("CARTESIAN COORDINATES (ANGSTROEM)") :].split("\n")[2:]
    return atoms_from(block[: next(i for i, line in enumerate(block) if not line.strip())]), text


def read_modes(text, n):
    """Wavenumbers and displacements (modes, atoms, xyz) from an ORCA output."""
    part = text[text.rindex("VIBRATIONAL FREQUENCIES") :]
    wavenumbers = [float(x) for x in re.findall(r"^\s+\d+:\s+(-?[\d.]+) cm", part, re.MULTILINE)][: 3 * n]
    table, columns = np.zeros((3 * n, 3 * n)), []
    for line in text[text.rindex("NORMAL MODES") :].split("\n")[4:]:
        f = line.split()
        if f and all(x.isdigit() for x in f):
            columns = [int(x) for x in f]
        elif len(f) > 1 and f[0].isdigit():
            table[int(f[0]), columns] = [float(x) for x in f[1:]]
            if int(f[0]) == columns[-1] == 3 * n - 1:
                break
    return wavenumbers, table.T.reshape(3 * n, n, 3)


def molecule(atoms, partial=()):
    """Single bonds from the distances, without the pairs in `partial`."""
    mol, conf = Chem.RWMol(), Chem.Conformer(len(atoms))
    for i, (element, x) in enumerate(atoms):
        atom = Chem.Atom(element)
        atom.SetNoImplicit(True)
        mol.AddAtom(atom)
        conf.SetAtomPosition(i, Point3D(*map(float, x)))
    for i in range(len(atoms)):
        for j in range(i):
            pair = {atoms[i][0], atoms[j][0]}
            if pair & {"Fe", "Co"} and "H" in pair or {i, j} in [set(p) for p in partial]:
                continue
            if norm(atoms[i][1] - atoms[j][1]) < RADII[atoms[i][0]] + RADII[atoms[j][0]] + 0.1:
                mol.AddBond(i, j, Chem.BondType.SINGLE)
    mol = mol.GetMol()
    mol.UpdatePropertyCache(False)
    Chem.FastFindRings(mol)
    mol.AddConformer(conf)
    return mol


# ---- drawing
def draw(atoms, direction, up, half_height, center=None, partial=(), mol=None, arrows=None, box=(), style="ball_and_stick"):
    """One picture, cropped; `partial` pairs are dashed. Returns (image, pixels per angstrom)."""
    view = window.view_3d_manager
    view.set_3d_style(style)
    view.draw_molecule_3d(mol or molecule(atoms, partial))
    pump(0.3)
    p = view.plotter
    x = np.array([a[1] for a in atoms])
    center = (x.max(0) + x.min(0)) / 2 if center is None else center
    direction = np.array(direction, float) / norm(direction)
    for i, j in partial:
        a, b = atoms[i][1], atoms[j][1]
        for k in range(0, 14, 2):
            p.add_mesh(pv.Cylinder(center=a + (b - a) * (k + 0.5) / 14, direction=b - a, radius=0.055, height=norm(b - a) / 14), color="#808080", name=f"dash{i}_{j}_{k}")
    for i, v in enumerate([] if arrows is None else arrows):
        size = norm(v)
        if size > 0.25:  # in front of the atoms, so that arrows pointing inward stay visible
            p.add_mesh(pv.Arrow(start=atoms[i][1] + 1.2 * direction, direction=v, scale=size, shaft_radius=0.045 / size, tip_radius=0.12 / size, tip_length=min(0.5, 0.3 / size)), color="#E07B1F", name=f"arrow{i}")
    for i, (a, b) in enumerate(box):
        p.add_mesh(pv.Line(a, b), color="#334155", line_width=3, name=f"edge{i}")
    camera = p.camera
    camera.parallel_projection = True
    camera.focal_point, camera.position, camera.up, camera.parallel_scale = center, center + 60 * direction, up, half_height
    p.renderer.ResetCameraClippingRange()
    p.render()
    pump(0.2)
    image = Image.fromarray(p.screenshot(return_img=True, scale=2)).convert("RGB")
    scale = image.height / (2 * half_height)
    return image.crop(ImageChops.difference(image, Image.new("RGB", image.size, "white")).getbbox()), scale


def save(name, rows, scale, width=1480, gap=26, size=28):
    """Put the pictures in rows, all at `scale` pixels per angstrom, with a label under each."""
    font, sheets = ImageFont.truetype(FONT, size), []
    for row in rows:
        pictures = [(im.resize((round(im.width * scale / s), round(im.height * scale / s)), Image.LANCZOS), text) for (im, s), text in row]
        high, cell = max(im.height for im, _ in pictures), width / len(pictures)
        lines = max(text.count("\n") + 1 for _, text in pictures)
        sheet = Image.new("RGB", (width, high + gap * 2 + round(size * 1.35) * lines), "white")
        pen = ImageDraw.Draw(sheet)
        for k, (im, text) in enumerate(pictures):
            if im.width > cell:
                print(name, text, "is wider than its cell")
            sheet.paste(im, (round(cell * (k + 0.5) - im.width / 2), gap // 2 + (high - im.height) // 2))
            pen.multiline_text((cell * (k + 0.5), high + gap), text, font=font, fill=INK, anchor="ma", align="center")
        sheets.append(sheet)
    page = Image.new("RGB", (width, sum(s.height for s in sheets)), "white")
    y = 0
    for s in sheets:
        page.paste(s, (0, y))
        y += s.height
    page.save(OUT / name, optimize=True)
    print(name, page.size)


def flat_view(atoms, tilt):
    """Direction and up vector for looking at a flat molecule."""
    x = np.array([a[1] for a in atoms])
    v = np.linalg.svd(x - x.mean(0))[2]
    return v[2] + tilt * v[1], v[1]


# ---- the pictures
def complexes():
    row = []
    for name, text in (("opt_feaq_hs", "[Fe(H₂O)₆]²⁺"), ("opt_feam_hs", "[Fe(NH₃)₆]²⁺"), ("opt_coam_ls", "[Co(NH₃)₆]³⁺")):
        atoms = sorted(read_xyz(f"orca_metal/{name}.xyz"), key=lambda a: a[0] not in ("Fe", "Co"))
        bonds = [x - atoms[0][1] for e, x in atoms if e in ("N", "O")]
        a = bonds[0] / norm(bonds[0])
        b = min(bonds, key=lambda v: abs(v @ a))
        b = b / norm(b)
        row.append((draw(atoms, b + 0.45 * np.cross(a, b) + 0.28 * a, a, 4.2, atoms[0][1]), text))
    atoms = sorted(read_xyz("orca_metal/opt_fecp0.xyz"), key=lambda a: a[0] != "Fe")
    ring = np.array([x for e, x in atoms if e == "C"]) - atoms[0][1]
    axis = min(np.linalg.svd(ring)[2], key=lambda v: np.ptp(np.abs(ring @ v)))
    side = np.cross(axis, [0.3, 0.5, 0.8])
    row.append((draw(atoms, side / norm(side) + 0.25 * axis, axis, 4.2), "Fe(C₅H₅)₂"))
    save("metal_structures.png", [row], 58)


def sn2():
    def along(atoms, side):
        atoms = sorted(atoms, key=lambda a: a[0] != "C")
        c = atoms[0][1]
        cl = [i for i, a in enumerate(atoms) if a[0] == "Cl"]
        axis = atoms[min(cl, key=lambda i: norm(atoms[i][1] - c))][1] - c
        axis /= norm(axis)
        h = next(x for e, x in atoms if e == "H") - c
        h -= h @ axis * axis
        h /= norm(h)
        return draw(atoms, side * np.cross(axis, h) + 0.25 * h, h, 3.2, c, [(i, 0) for i in cl if norm(atoms[i][1] - c) > 2])

    frames = (EXAMPLES / "orca_sn2" / "sn2_irc_trj.xyz").read_text().count("Coordinates")
    path = [read_xyz("orca_sn2/sn2_irc_trj.xyz", k) for k in range(frames)]
    far = max(path, key=lambda atoms: max(norm(x - y) for e, x in atoms for f, y in atoms if e == "Cl" and f == "C"))
    save("sn2_structures.png", [[(along(far, 1), "complex"), (along(read_xyz("orca_sn2/sn2_ts.xyz"), 1), "transition state"), (along(far, -1), "complex")]], 62)


def hydrogen_transfer():
    atoms, _ = read_output("orca_ch4_oh/oh_ts.out")
    c, o = (next(i for i, a in enumerate(atoms) if a[0] == e) for e in "CO")
    d = lambda i, j: norm(atoms[i][1] - atoms[j][1])
    hydrogens = [i for i, a in enumerate(atoms) if a[0] == "H"]
    moving = min(hydrogens, key=lambda i: d(i, c) + d(i, o))
    hydroxyl = min((i for i in hydrogens if i != moving), key=lambda i: d(i, o))
    print("C-H", round(d(moving, c), 3), "H-O", round(d(moving, o), 3))
    axis = (atoms[o][1] - atoms[c][1]) / d(c, o)
    up = atoms[hydroxyl][1] - atoms[o][1]
    up = up - up @ axis * axis
    up /= norm(up)
    picture = draw(atoms, np.cross(axis, up) + 0.2 * up, up, 3.2, partial=[(moving, c), (moving, o)])
    save("ch4_oh_ts.png", [[(picture, "CH₃ ··· H ··· OH")]], 95, 760)


def clusters():
    row = []
    for name, text, direction, up in (
        ("me_mpQ_3.6_d", "methane dimer", (0.25, 1, 0.12), (1, 0, 0)),
        ("cp_mp2_T_d", "water dimer", (0.12, 0.3, -1), (0, 1, 0)),
        ("tri_012", "water trimer", None, None),
    ):
        atoms = read_input(f"orca_intermolecular/{name}.inp")
        bonds = [(i, j) for i, (e, x) in enumerate(atoms) for j, (f, y) in enumerate(atoms) if e == "H" and f == "O" and 1.5 < norm(x - y) < 2.2]
        if direction is None:
            direction, up = flat_view(atoms, 0.25)
        row.append((draw(atoms, direction, up, 3.4, partial=bonds), text))
    save("cluster_structures.png", [row], 74)


def small_molecules():
    rows = []
    for names in (("formaldehyde", "acetone", "acrolein", "formamide", "pyridine"), ("ethylene", "butadiene", "cyclopentadiene", "benzene", "thiophene")):
        row = []
        for name in names:
            mol = Chem.MolFromXYZFile(str(EXAMPLES / "orca_wavelengths" / "tddft" / f"{name}.xyz"))
            rdDetermineBonds.DetermineBonds(mol, charge=0)
            Chem.Kekulize(mol, clearAromaticFlags=True)
            atoms = [(a.GetSymbol(), np.array(mol.GetConformer().GetAtomPosition(a.GetIdx()))) for a in mol.GetAtoms()]
            row.append((draw(atoms, *flat_view(atoms, 0.35), 3.6, mol=mol), name))
        rows.append(row)
    save("small_molecules.png", rows, 44)


def formaldehyde_modes():
    atoms, text = read_output("orca_spectra/ir/formaldehyde_B3LYP.out")
    wavenumbers, modes = read_modes(text, len(atoms))
    c, o = (next(i for i, a in enumerate(atoms) if a[0] == e) for e in "CO")
    h = [i for i, a in enumerate(atoms) if a[0] == "H"]
    up = (atoms[o][1] - atoms[c][1]) / norm(atoms[o][1] - atoms[c][1])
    across = atoms[h[0]][1] - atoms[h[1]][1]
    across /= norm(across)
    front = np.cross(up, across)
    mol = Chem.RWMol(molecule(atoms))
    mol.GetBondBetweenAtoms(c, o).SetBondType(Chem.BondType.DOUBLE)
    row = []
    for k, text in zip(range(6, 12), ("CH₂ out of plane", "CH₂ rock", "CH₂ scissors", "C=O stretch", "CH symmetric\nstretch", "CH antisymmetric\nstretch")):
        v = modes[k] / norm(modes[k], axis=1).max()
        if sum(v[i] @ (atoms[c][1] - atoms[i][1]) for i in h) > 0:
            v = -v
        direction = front + 1.3 * across + 0.3 * up if k == 6 else front + 0.3 * up
        row.append((draw(atoms, direction, up, 2.6, mol=mol.GetMol(), arrows=v), f"{text}\n{wavenumbers[k]:.0f} cm⁻¹"))
    save("formaldehyde_modes.png", [row[:3], row[3:]], 84, size=26)


def box_edges(a, b, c, origin=0):
    corners = [(i, origin + i[0] * np.array(a) + i[1] * np.array(b) + i[2] * np.array(c)) for i in np.ndindex(2, 2, 2)]
    return [(p, q) for i, p in corners for j, q in corners if i < j and sum(abs(x - y) for x, y in zip(i, j)) == 1]


def crystals():
    face_centered = [(0, 0, 0), (0, 0.5, 0.5), (0.5, 0, 0.5), (0.5, 0.5, 0)]
    diamond = face_centered + [tuple((np.array(p) + 0.25) % 1) for p in face_centered]
    row = []
    for element, a, basis, text in (("Si", 5.47, diamond, "silicon (diamond structure)"), ("Cu", 3.615, face_centered, "copper (fcc)")):
        sites = [np.array(p) + s for p in basis for s in np.ndindex(2, 2, 2)]
        atoms = [(element, p * a) for p in sites if p.max() < 1.001]
        row.append((draw(atoms, (1, 0.42, 0.3), (0, 0, 1), 4.8, box=box_edges(*(np.eye(3) * a))), text))
    save("crystal_cells.png", [row], 60, 1100)


def slab():
    a = 3.615 / 2**0.5
    step = 3.615 / 3**0.5
    a1, a2 = np.array([a, 0, 0]), np.array([a / 2, a * 3**0.5 / 2, 0])
    atoms = [("Cu", (i + layer % 3 / 3) * a1 + (j + layer % 3 / 3) * a2 + np.array([0, 0, layer * step])) for layer in range(5) for i in range(3) for j in range(3)]
    look, up = (0.35, -1, 0), (0, 0, 1)  # from the side, so that heights in the picture are heights in the cell
    picture, scale = draw(atoms, look, up, 14, style="cpk")
    radius = (picture.height / scale - 4 * step) / 2
    high = 4 * step + 2 * radius + 15
    corner = -0.3 * (a1 + a2) - np.array([0, 0, radius])
    middle = corner + (3 * a1 + 3 * a2 + np.array([0, 0, high])) / 2
    picture, scale = draw(atoms, look, up, 14, middle, box=box_edges(3 * a1, 3 * a2, (0, 0, high), corner), style="cpk")
    f = 840 / picture.height
    picture = picture.resize((round(picture.width * f), 840), Image.LANCZOS)
    page, left = Image.new("RGB", (1480, 880), "white"), 400
    page.paste(picture, (left, 20))
    pen, font, x = ImageDraw.Draw(page), ImageFont.truetype(FONT, 30), left + picture.width + 30
    surface = 860 - (4 * step + 2 * radius) * scale * f
    for y0, y1, text in ((21, surface, "vacuum\n(15 Å)"), (surface, 859, "slab\n(5 layers)")):
        pen.line((x, y0, x, y1), fill=INK, width=3)
        for y in (y0, y1):
            pen.line((x - 10, y, x + 10, y), fill=INK, width=3)
        pen.multiline_text((x + 26, (y0 + y1) / 2), text, font=font, fill=INK, anchor="lm")
    page.save(OUT / "slab_model.png", optimize=True)


def ethane():
    """Idealized tetrahedral geometry; only the rotation about the C-C bond differs."""
    row, angle = [], np.radians(70.5)
    for text, twist in (("staggered", 60), ("eclipsed", 0)):
        atoms = [("C", np.array([-0.765, 0, 0])), ("C", np.array([0.765, 0, 0]))]
        for side, first in ((-1, 0), (1, twist)):
            for k in range(3):
                t = np.radians(first + 120 * k)
                atoms.append(("H", np.array([side * (0.765 + 1.09 * np.cos(angle)), 1.09 * np.sin(angle) * np.sin(t), 1.09 * np.sin(angle) * np.cos(t)])))
        row.append((draw(atoms, (-1, -0.75, 0.3), (0, 0, 1), 2.6), text))
    save("ethane_conformers.png", [row], 100, 900)


PICTURES = {f.__name__: f for f in (complexes, sn2, hydrogen_transfer, clusters, small_molecules, formaldehyde_modes, crystals, slab, ethane)}

if __name__ == "__main__":
    start()
    for name in sys.argv[1:] or PICTURES:
        PICTURES[name]()
    window.state_manager.has_unsaved_changes = False
    sys.stdout.flush()
    os._exit(0)

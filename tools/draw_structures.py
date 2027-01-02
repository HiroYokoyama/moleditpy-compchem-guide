"""Draw the molecular structures of the pages in the 3D view of MoleditPy.

    python tools/draw_structures.py            draw all pictures
    python tools/draw_structures.py complexes  draw one of them

Needs MoleditPy (pip install moleditpy) and a display. These pictures are drawn by
plugins: formaldehyde_modes by ORCA Result Analyzer, crystals and silicon by CIF Viewer, slab by
Slab Builder, base_pairs by IGMH Analyzer, qtaim, esp, elf, nics and fukui by the analyzers of the same names. Their
repositories are expected next to this one; only these pictures need them. qtaim, esp, elf and fukui read
result files saved by the plugins from the folder in ANALYZER_RESULTS. The structures are read from examples/. The settings of MoleditPy are not
changed: the program runs with a temporary home folder.
"""

import json
import os
import shutil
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
from PySide6.QtWidgets import QApplication, QMessageBox, QSplitter
from rdkit import Chem
from rdkit.Chem import rdDetermineBonds
from rdkit.Geometry import Point3D

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES, OUT = ROOT / "examples", ROOT / "img"
FONT = str(Path(matplotlib.get_data_path()) / "fonts" / "ttf" / "DejaVuSans.ttf")
INK = (15, 23, 42)
RADII = {"H": 0.31, "C": 0.76, "N": 0.71, "F": 0.57, "O": 0.66, "S": 1.05, "Cl": 1.02, "Si": 1.15, "Fe": 1.5, "Co": 1.5, "Cu": 0.1}
PLUGINS = ("moleditpy_orca_result_analyzer_plugin/orca_result_analyzer", "moleditpy_cif_viewer/cif_viewer", "moleditpy_slab_builder/slab_builder", "moleditpy_igmh_analyzer/igmh_analyzer", *(f"moleditpy_{p}_analyzer/{p}_analyzer" for p in ("qtaim", "fukui", "esp", "elf")), "moleditpy_orca_nics_analyzer/orca_nics_analyzer", "moleditpy_large_system_viewer/large_system_viewer")
norm = np.linalg.norm
app = window = None


def start():
    global app, window
    for path in PLUGINS:
        if (ROOT.parent / path).is_dir():
            shutil.copytree(ROOT.parent / path, HOME / ".moleditpy" / "plugins" / Path(path).name, ignore=shutil.ignore_patterns("settings.json", "__pycache__"))
    viewer = HOME / ".moleditpy" / "plugins" / "large_system_viewer"
    if viewer.is_dir():  # only for qmmm(): thin sticks, and no switch for the small molecules of the other pictures
        (viewer / "settings.json").write_text(json.dumps({"representation": "licorice", "licorice_radius": 0.07, "inherit_host_appearance": False, "bond_color_by_atom": True, "large_action": "switch", "switch_threshold": 300, "auto_open_panel": False, "show_box": False}))
    for name in ("warning", "critical", "information", "question"):
        setattr(QMessageBox, name, staticmethod(lambda *a, **k: QMessageBox.StandardButton.Yes))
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
def draw(atoms, direction, up, half_height, center=None, partial=(), mol=None, style="ball_and_stick"):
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
    return shoot(direction, up, half_height, center)


def shoot(direction, up, half_height, center, crop=True):
    """A picture of what the 3D view shows. Returns (image, pixels per angstrom)."""
    p = window.view_3d_manager.plotter
    camera, direction = p.camera, np.array(direction, float) / norm(direction)
    camera.parallel_projection = True
    camera.focal_point, camera.position, camera.up, camera.parallel_scale = center, center + 60 * direction, up, half_height
    p.renderer.ResetCameraClippingRange()
    p.render()
    pump(0.2)
    image = Image.fromarray(p.screenshot(return_img=True, scale=2)).convert("RGB")
    scale = image.height / (2 * half_height)
    return image.crop(ImageChops.difference(image, Image.new("RGB", image.size, "white")).getbbox()) if crop else image, scale


# ---- plugins
def open_with_plugin(path):
    """Open the file as File > Open does, with the plugin that handles its type."""
    window.state_manager.has_unsaved_changes = False
    window.view_3d_manager.set_3d_style("ball_and_stick")
    window.plugin_manager.file_openers[Path(path).suffix][0]["callback"](str(path))
    pump(1.5)


def widget(name):
    return [w for w in app.allWidgets() if type(w).__name__ == name][-1]


def write_cif(element, a, sites):
    path = HOME / f"{element}.cif"
    cell = "".join(f"_cell_length_{x} {a}\n" for x in "abc") + "".join(f"_cell_angle_{x} 90\n" for x in ("alpha", "beta", "gamma"))
    loop = "loop_\n_atom_site_label\n_atom_site_type_symbol\n" + "".join(f"_atom_site_fract_{x}\n" for x in "xyz")
    path.write_text(f"data_{element}\n_symmetry_space_group_name_H-M 'P 1'\n{cell}{loop}" + "".join(f"{element}{i} {element} {x} {y} {z}\n" for i, (x, y, z) in enumerate(sites, 1)))
    return path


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
    """The arrows are drawn by ORCA Result Analyzer."""
    open_with_plugin(EXAMPLES / "orca_spectra/ir/formaldehyde_B3LYP.out")
    analyzer = widget("OrcaResultAnalyzerDialog")
    analyzer.show_freq()
    dialog, settings = analyzer.freq_dlg, window.init_manager.settings
    before = dict(settings)
    settings.update(ball_stick_atom_scale=0.6, ball_stick_bond_radius=0.03)  # room for the arrows
    dialog.chk_vector.setChecked(True)
    mol = window.current_mol
    x, elements = mol.GetConformer().GetPositions(), [a.GetSymbol() for a in mol.GetAtoms()]
    c, o = x[elements.index("C")], x[elements.index("O")]
    h = x[[i for i, e in enumerate(elements) if e == "H"]]
    up, across = (o - c) / norm(o - c), (h[0] - h[1]) / norm(h[0] - h[1])
    front = np.cross(up, across)
    row = []
    for k, text in enumerate(("CH₂ out of plane", "CH₂ rock", "CH₂ scissors", "C=O stretch", "CH symmetric\nstretch", "CH antisymmetric\nstretch")):
        item = dialog.tree.topLevelItem(k)
        mode = dialog.frequencies[int(item.text(0))]
        dialog.spin_vec_scale.setValue(0.85 / norm(mode["vector"], axis=1).max())
        dialog.tree.setCurrentItem(item)
        pump(0.3)
        direction = front + 1.3 * across + 0.3 * up if k == 0 else front + 0.3 * up
        row.append((shoot(direction, up, 2.6, (x.max(0) + x.min(0)) / 2), f"{text}\n{float(item.text(1)):.0f} cm⁻¹"))
    dialog.close()
    analyzer.close()
    settings.clear()
    settings.update(before)
    save("formaldehyde_modes.png", [row[:3], row[3:]], 100, size=26)


def crystals():
    """Drawn by CIF Viewer. 1.01 cells per axis, so that the atoms on all faces are shown."""
    face_centered = [(0, 0, 0), (0, 0.5, 0.5), (0.5, 0, 0.5), (0.5, 0.5, 0)]
    diamond = face_centered + [tuple((np.array(p) + 0.25) % 1) for p in face_centered]
    row = []
    for element, a, basis, text in (("Si", 5.47, diamond, "silicon (diamond structure)"), ("Cu", 3.615, face_centered, "copper (fcc)")):
        open_with_plugin(write_cif(element, a, basis))
        panel = widget("CifViewerWidget")
        panel._set_button_color(panel.color_cell_edges, "#334155")
        panel.show_bonds.setChecked(element == "Si")
        panel.keep_connected.setChecked(False)
        panel.show_axes.setChecked(False)
        panel.axis_width.setValue(5)
        panel.set_supercell_preset(1.01)
        pump(2)
        row.append((shoot((1, 0.42, 0.3), (0, 0, 1), 4.8, np.full(3, a / 2)), text))
    panel.parent().hide()
    save("crystal_cells.png", [row], 60, 1100)


def silicon():
    """Last structures of the simulations in examples/qe_aimd_silicon, drawn by CIF Viewer."""
    row = []
    for name, a, text in (("crystal", 10.80, "crystal, 300 K"), ("liquid", 10.51, "liquid, 1800 K")):
        open_with_plugin(EXAMPLES / "qe_aimd_silicon" / f"{name}_last.cif")
        panel = widget("CifViewerWidget")
        panel._set_button_color(panel.color_cell_edges, "#334155")
        panel.show_bonds.setChecked(True)
        panel.keep_connected.setChecked(False)
        panel.show_axes.setChecked(False)
        panel.axis_width.setValue(5)
        panel.set_supercell_preset(1)
        pump(2)
        row.append((shoot((1, 0.24, 0.16), (0, 0, 1), 8.4, np.full(3, a / 2)), text))
    panel.parent().hide()
    save("aimd_silicon_structures.png", [row], 48, 1300)


def slab():
    """Made and drawn by Slab Builder."""
    face_centered = [(0, 0, 0), (0, 0.5, 0.5), (0.5, 0, 0.5), (0.5, 0.5, 0)]
    window.view_3d_manager.set_3d_style("cpk")
    next(m for m in list(sys.modules.values()) if getattr(m, "PLUGIN_NAME", "") == "Slab Builder" and hasattr(m, "run")).run(window)
    builder = widget("SlabBuilderDialog")
    builder.load_cif_path(str(write_cif("Cu", 3.615, face_centered)))
    builder.primitive_check.setChecked(True)
    for spin, value in zip([*builder.miller_spins, builder.layers_spin, *builder.repeat_spins], (1, 1, 1, 5, 3, 3, 1)):
        spin.setValue(value)
    step, vacuum = 3.615 / 3**0.5, 15
    for _ in range(2):
        builder.vacuum_spin.setValue(vacuum)
        builder.preview_in_3d()
        pump(0.5)
        plotter = window.view_3d_manager.plotter
        for name, actor in list(plotter.actors.items()):
            if "cell" in name and "label" in name.lower():
                plotter.remove_actor(name)
            elif "cell" in name:
                actor.prop.color = "#334155"
        cell = np.array(builder.build_slab().lattice)
        up, along, height = cell[2] / norm(cell[2]), cell[0] / norm(cell[0]), norm(cell[2])
        # from the side, so that heights in the picture are heights in the cell
        picture, scale = shoot(0.35 * along - np.cross(up, along), up, 15, cell.sum(0) / 2, crop=False)
        red, _, blue = (np.array(band, int) for band in picture.split())
        half = (picture.height / 2 - np.nonzero(((red > 60) & (red > 2 * blue)).sum(1) > 40)[0][0]) / scale
        vacuum = 15 + 2 * (half - 2 * step) - step  # 15 angstrom between the surfaces of the atoms
    builder.close()
    left, _, right, _ = ImageChops.difference(picture, Image.new("RGB", picture.size, "white")).getbbox()
    margin = 24
    middle, top = picture.height / 2, height / 2 * scale
    picture = picture.crop((left, round(middle - top) - margin, right, round(middle + top) + margin))
    f = 900 / picture.height
    picture = picture.resize((round(picture.width * f), 900), Image.LANCZOS)
    page, left = Image.new("RGB", (1480, 900), "white"), 400
    page.paste(picture, (left, 0))
    pen, font, x = ImageDraw.Draw(page), ImageFont.truetype(FONT, 30), left + picture.width + 30
    marks = [450 + y * f for y in (-top, -half * scale, half * scale, top)]
    for y0, y1, text in zip(marks, marks[1:], ("vacuum\n(7.5 Å)", "slab\n(5 layers)", "vacuum\n(7.5 Å)")):
        pen.line((x, y0, x, y1), fill=INK, width=3)
        for y in (y0, y1):
            pen.line((x - 10, y, x + 10, y), fill=INK, width=3)
        pen.multiline_text((x + 26, (y0 + y1) / 2), text, font=font, fill=INK, anchor="lm")
    page.save(OUT / "slab_model.png", optimize=True)
    print("slab_model.png", f"cell {height:.2f}, slab {2 * half:.2f}")


def base_pairs():
    """IGMH of examples/adenine_thymine_stack.wfn of IGMH Analyzer. Set IGMH_RESULTS to a saved
    result file of the plugin, otherwise it calculates the grid (a few minutes)."""
    saved = os.environ.get("IGMH_RESULTS")
    settings = window.init_manager.settings
    settings.update(stick_bond_radius=0.11)
    next(a["callback"] for a in window.plugin_manager.menu_actions if a["path"].endswith("IGMH Analyzer..."))()
    dialog = widget("IgmhDialog")
    window.state_manager.has_unsaved_changes = False
    dialog.load_file(str(saved or ROOT.parent / "moleditpy_igmh_analyzer/examples/adenine_thymine_stack.wfn"))
    if not saved:
        dialog.spacing_spin.setValue(0.15)
        dialog.start_calculation()
        while dialog.is_busy():
            pump(1)
    dialog.opacity_spin.setValue(1)
    dialog.bar_check.setChecked(False)
    soft(dialog, 0.45, 0.6)
    view = window.view_3d_manager
    view.set_3d_style("stick")
    dialog.draw()
    pump(0.5)
    x = window.current_mol.GetConformer().GetPositions()
    axes = np.linalg.svd(x[:36] - x[:36].mean(0))[2]
    up = axes[2] * np.sign((x[36:].mean(0) - x[:36].mean(0)) @ axes[2])
    picture, _ = shoot(np.cross(axes[0], up) + 0.15 * up, up, 4.5, (x.max(0) + x.min(0)) / 2)
    dialog.close()
    picture = picture.resize((1160, round(picture.height * 1160 / picture.width)), Image.LANCZOS)
    page = Image.new("RGB", (1240, picture.height + 170), "white")
    page.paste(picture, (40, 10))
    low, high, name = dialog.settings["color_min"], dialog.settings["color_max"], dialog.settings["colormap"]
    colors = sys.modules[type(dialog).__module__].settings.colormap(name)
    colors = matplotlib.colormaps[colors] if isinstance(colors, str) else colors
    pen, font, y = ImageDraw.Draw(page), ImageFont.truetype(FONT, 26), picture.height + 50
    for i in range(700):
        pen.line((270 + i, y, 270 + i, y + 24), fill=tuple(int(255 * c) for c in colors(i / 699)[:3]))
    for i, text in ((0, "strong attraction"), (350, "weak (van der Waals)"), (700, "repulsion")):
        pen.text((270 + i, y + 32), f"{low + (high - low) * i / 700:+.2f}".replace("-", "−").replace("+0.00", "0"), font=font, fill=INK, anchor="ma")
        pen.text((270 + i, y + 66), text, font=font, fill=INK, anchor="ma")
    pen.text((620, y - 10), "sign(λ₂)ρ (a.u.)", font=font, fill=INK, anchor="mb")
    page.save(OUT / "igmh_base_pairs.png", optimize=True)
    print("igmh_base_pairs.png", page.size)


def open_results(title, dialog_name, name):
    """Open a saved result file of an analyzer plugin, from the folder in ANALYZER_RESULTS."""
    window.state_manager.has_unsaved_changes = False
    window.init_manager.settings.update(stick_bond_radius=0.11)
    next(a["callback"] for a in window.plugin_manager.menu_actions if a["path"].endswith(title + "..."))()
    dialog = widget(dialog_name)
    dialog.load_saved(str(Path(os.environ["ANALYZER_RESULTS"]) / name)) if hasattr(dialog, "load_saved") else dialog.load_file(str(Path(os.environ["ANALYZER_RESULTS"]) / name))
    pump(0.5)
    return dialog


def plane_of(atoms=None):
    """(normal, long axis) of the plane of the molecule that the window shows."""
    x = window.current_mol.GetConformer().GetPositions()
    axes = np.linalg.svd(x - x.mean(0))[2]
    return axes[2], axes[0], (x.max(0) + x.min(0)) / 2


def face(normal, axis, tilt=0.0):
    """(view direction, up) that show a planar molecule from its front with `axis` to the right."""
    up = np.cross(normal, axis)
    return normal + tilt * up / norm(up), up


def soft(dialog, ambient, diffuse):
    """The Soft shading option of the analyzers, with these values."""
    dialog.soft_check.setChecked(True)
    dialog.soft_check.spins["ambient"].setValue(ambient)
    dialog.soft_check.spins["diffuse"].setValue(diffuse)


def qtaim():
    """Critical points and bond paths of benzene and the water dimer by QTAIM Analyzer."""
    row = []
    for name, half, text in (("qtaim_b_c6h6.npz", 3.0, "benzene"), ("qtaim_b_dimer.npz", 2.2, "water dimer")):
        dialog = open_results("QTAIM Analyzer", "AimDialog", name)
        pump(0.5)
        normal, axis, center = plane_of()
        row.append((shoot(*face(normal, axis), half, center), text))
    dialog.close()
    save("qtaim_points.png", [row], 82, 1100)


def esp():
    """Electrostatic potential on the 0.001 a.u. density surface by ESP Analyzer."""
    row, limit = [], 45
    for name, half, text in (("esp_b_c6h6.npz", 4.6, "benzene"), ("esp_q_h2o_def2-TZVP.npz", 3.2, "water"), ("esp_q_formamide_def2-TZVP.npz", 4.2, "formamide")):
        dialog = open_results("ESP Analyzer", "EspDialog", name)
        window.view_3d_manager.set_3d_style("ball_and_stick")
        dialog.units_combo.setCurrentIndex(next(i for i in range(dialog.units_combo.count()) if dialog.units_combo.itemText(i).startswith("kcal")))
        dialog.range_combo.setCurrentText("Manual")
        dialog.min_spin.setValue(-limit)
        dialog.max_spin.setValue(limit)
        dialog.show_extrema_check.setChecked(False)
        dialog.opacity_spin.setValue(0.6)
        dialog.bar_check.setChecked(False)
        dialog.soft_check.setChecked(True)
        pump(0.3)
        normal, axis, center = plane_of()
        row.append((shoot(*face(normal, axis, 0), half, center), text))
    colors = matplotlib.colormaps[dialog.cmap_combo.currentText()]
    assert dialog.units_combo.currentText().startswith("kcal"), dialog.units_combo.currentText()
    dialog.close()
    save("esp_surfaces.png", [row], 50, 1300)
    picture = Image.open(OUT / "esp_surfaces.png")
    page = Image.new("RGB", (1300, picture.height + 90), "white")
    page.paste(picture, (0, 0))
    pen, font, y = ImageDraw.Draw(page), ImageFont.truetype(FONT, 24), picture.height
    for i in range(500):
        pen.line((400 + i, y, 400 + i, y + 22), fill=tuple(int(255 * c) for c in colors(i / 499)[:3]))
    for i, text in ((0, f"−{limit}"), (250, "0"), (500, f"+{limit} kcal/mol")):
        pen.text((400 + i, y + 30), text, font=font, fill=INK, anchor="ma")
    page.save(OUT / "esp_surfaces.png", optimize=True)


def elf():
    """Isosurfaces of ELF by ELF Analyzer."""
    row = []
    for name, text in (("elf_b_lif.npz", "LiF"), ("elf_b_n2.npz", "N₂"), ("elf_b_c2h4.npz", "ethylene"), ("elf_b_c2h2.npz", "acetylene")):
        dialog = open_results("ELF Analyzer", "ElfDialog", name)
        window.view_3d_manager.set_3d_style("stick")
        dialog.settings.update(isovalue=0.85, opacity=0.6, surface_color="#3b82f6")
        soft(dialog, 0.5, 0.55)
        dialog.draw()
        pump(0.2)
        normal, axis, center = plane_of()
        row.append((shoot(*face(normal, axis, 0.45), 3.0, center), text))
    dialog.close()
    save("elf_surfaces.png", [row], 60)


def esca():
    """Ethyl trifluoroacetate with its four carbons marked; the spectrum below is drawn by figures.esca()."""
    atoms = read_xyz("orca_xps/structure.xyz")
    x = np.array([a[1] for a in atoms])
    axis = x[5] - x[0]
    normal = np.linalg.svd(x[[0, 1, 2, 3, 5]] - x[[0, 1, 2, 3, 5]].mean(0))[2][2]
    center = (x.max(0) + x.min(0)) / 2
    up = np.cross(normal, axis)
    up *= np.sign(up @ (x[4] - x[3])) / norm(up)
    right = axis / norm(axis)
    view = np.cross(right, up)
    image, s = draw(atoms, -view, up, 3.0, center=center, style="ball_and_stick")
    image.save(OUT / "esca_molecule.png", optimize=True)
    print("esca_molecule.png", image.size, s)


def qmmm():
    """Acetone with five water molecules (QM) in the water of the force field (MM), which is drawn by Large System Viewer."""
    here = EXAMPLES / "orca_qmmm_acetone"
    qm = [(line.split()[0], np.array([float(v) for v in line.split()[1:4]])) for line in (here / "s06_q5.inp").read_text().split("* xyz 0 1\n")[1].split("\n") if len(line.split()) > 3]
    charges = np.array([[float(v) for v in line.split()] for line in (here / "s06_q5.pc").read_text().split("\n")[1:] if line.strip()])[:, 1:]
    water = [w for w in charges.reshape(-1, 3, 3) if norm(w[0] - qm[0][1]) < 10]
    path = Path(tempfile.mkdtemp()) / "water.pdb"
    path.write_text("".join(f"HETATM{3 * i + j + 1:5d}  {n:<3s} HOH A{i + 1:4d}    {x[0]:8.3f}{x[1]:8.3f}{x[2]:8.3f}  1.00  0.00           {n[0]}\n" for i, w in enumerate(water) for j, (n, x) in enumerate(zip(("O", "H1", "H2"), w))) + "END\n")
    view, up, size = np.array((-1.0, 0.45, 0.1)), (0, 0, 1), 8.6
    viewer = window._large_system_viewer_controller
    viewer.open_file(str(path))
    pump(1.0)
    faint, s = shoot(view, up, size, np.zeros(3), crop=False)
    window.state_manager.has_unsaved_changes = False
    faint = Image.blend(faint.convert("RGB"), Image.new("RGB", faint.size, "white"), 0.62)
    window.view_3d_manager.set_3d_style("ball_and_stick")
    window.view_3d_manager.draw_molecule_3d(molecule(qm))
    pump(0.5)
    solid, _ = shoot(view, up, size, np.zeros(3), crop=False)
    solid = solid.convert("RGB")
    mask = Image.fromarray(((np.asarray(solid).astype(int).min(2) < 250) * 255).astype("uint8"))
    faint.paste(solid, (0, 0), mask)
    w, h = faint.size
    faint = faint.crop((max(0, (w - h) // 2), 0, min(w, (w + h) // 2), h)).resize((900, 900), Image.LANCZOS)
    faint.save(OUT / "qmmm_acetone.png", optimize=True)
    print("qmmm_acetone.png", faint.size, len(water))


def nics():
    """NICSzz above four rings by ORCA NICS Analyzer, from examples/orca_analysis/nics_*.out."""
    limit, scale, font = 60, 62, ImageFont.truetype(FONT, 21)
    names = ("benzene", "pyridine", "pyrrole", "cyclobutadiene")
    view, up = np.array((0.25, -1, 0.3)), np.array((0, 0, 1.0))
    view /= norm(view)
    right = np.cross(up, view) / norm(np.cross(up, view))
    high = np.cross(view, right)
    page = Image.new("RGB", (1480, 425), "white")
    pen = ImageDraw.Draw(page)
    for k, name in enumerate(names):
        window.state_manager.has_unsaved_changes = False
        next(a["callback"] for a in window.plugin_manager.menu_actions if a["path"].endswith("ORCA NICS Analyzer..."))()
        dialog = next(w for w in app.topLevelWidgets() if type(w).__name__ == "NicsAnalyzerDialog" and w.isVisible())
        dialog.load_file(str(EXAMPLES / "orca_analysis" / f"nics_{name}.out"))
        dialog._load_molecule(False)
        window.view_3d_manager.set_3d_style("stick")
        tab = dialog.probe_tab
        tab.sphere_component_combo.setCurrentIndex(tab.sphere_component_combo.findData("zz"))
        tab.sphere_cmap.setCurrentText("RdBu_r")
        tab.sphere_auto_range.setChecked(False)
        tab.sphere_range.setValue(limit)
        tab.sphere_opacity.setValue(100)
        tab.sphere_radius.setValue(0.17)
        tab.draw_spheres(force=True)
        p = window.view_3d_manager.plotter
        for bar in list(p.scalar_bars.keys()):
            p.remove_scalar_bar(bar)
        center = np.array((0, 0, 1.0))
        picture, s = shoot(view, up, 3.1, center, crop=False)
        picture = picture.resize((round(picture.width * scale / s), round(picture.height * scale / s)), Image.LANCZOS)
        picture = picture.crop((picture.width // 2 - 180, 0, picture.width // 2 + 180, picture.height))
        x0, y0 = 370 * k + 5, -40
        page.paste(picture, (x0, y0))
        for point, value in zip(np.asarray(dialog.field.probe_coords), tab.sphere_values()):
            x, y = (point - center) @ right, (point - center) @ high
            pen.text((x0 + 180 + scale * (x + 0.28), y0 + picture.height / 2 - scale * y), f"{value:+.0f}".replace("-", "−"), font=font, fill=INK, anchor="lm", stroke_width=3, stroke_fill="white")
        pen.rectangle((x0, 285, x0 + 365, 360), fill="white")
        pen.text((x0 + 180, 300), name, font=ImageFont.truetype(FONT, 26), fill=INK, anchor="ma")
        dialog.close()
    colors, y = matplotlib.colormaps["RdBu_r"], 375
    for i in range(400):
        pen.line((540 + i, y, 540 + i, y + 20), fill=tuple(int(255 * c) for c in colors(i / 399)[:3]))
    pen.text((530, y + 10), f"−{limit}", font=font, fill=INK, anchor="rm")
    pen.text((950, y + 10), f"+{limit} ppm", font=font, fill=INK, anchor="lm")
    page.save(OUT / "nics_probes.png", optimize=True)
    print("nics_probes.png", page.size)


def fukui():
    """Fukui functions of acrolein by Fukui Function Analyzer."""
    dialog = open_results("Fukui Function Analyzer", "FukuiDialog", "fm_acrolein.npz")
    window.view_3d_manager.set_3d_style("stick")
    x = window.current_mol.GetConformer().GetPositions()
    normal, _, center = plane_of()
    axis = x[3] - x[0]
    up = np.cross(normal, axis)
    up *= np.sign(up @ (x[1] - x[0]))
    row = []
    for key, text in (("f_plus", "f⁺"), ("f_minus", "f⁻"), ("dual", "dual descriptor f⁺ − f⁻")):
        dialog.settings.update(quantity=key, isovalue=0.01, opacity=0.55, color_positive="#3b82f6", color_negative="#f97316")
        soft(dialog, 0.5, 0.55)
        dialog.draw()
        pump(0.3)
        out = np.cross(axis, up) / norm(np.cross(axis, up))
        row.append((shoot(out + 0.3 * up / norm(up) - 0.25 * axis / norm(axis), up, 3.6, center), text))
    dialog.close()
    save("fukui_acrolein.png", [row], 62)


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


PICTURES = {f.__name__: f for f in (complexes, sn2, hydrogen_transfer, clusters, small_molecules, formaldehyde_modes, crystals, silicon, slab, base_pairs, qtaim, esp, elf, esca, qmmm, nics, fukui, ethane)}

if __name__ == "__main__":
    start()
    for name in sys.argv[1:] or PICTURES:
        PICTURES[name]()
    window.state_manager.has_unsaved_changes = False
    sys.stdout.flush()
    os._exit(0)

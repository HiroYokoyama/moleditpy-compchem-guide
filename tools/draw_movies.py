"""Draw the two animated pictures with MoleditPy and its plugin Large System Viewer.

    python tools/draw_movies.py --plugin PATH ubiquitin TRAJECTORY.pdb
    python tools/draw_movies.py --plugin PATH scales em.gro 1ubq.pdb [--test]

PATH is the folder large_system_viewer of the plugin. TRAJECTORY.pdb holds the
fitted frames of the protein as MODEL records. em.gro comes from
examples/gromacs_ubiquitin/run.sh, and 1ubq.pdb from the PDB (its HELIX and SHEET
lines are used). --test writes only a few frames of the scales picture.
Needs MoleditPy and a display. The settings of MoleditPy are not changed.
"""

import argparse
import json
import os
import shutil
import sys
import tempfile
import time
from pathlib import Path

import matplotlib
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageSequence

ROOT = Path(__file__).resolve().parents[1]
DYES, OUT = ROOT / "examples" / "orca_wavelengths" / "dyes", ROOT / "img"
FONTS = Path(matplotlib.get_data_path()) / "fonts" / "ttf"
app = window = None


def pump(seconds):
    end = time.time() + seconds
    while time.time() < end:
        app.processEvents()
        time.sleep(0.01)


def start(plugin, width, height, **options):
    """MoleditPy with an empty home folder that holds only the plugin. Returns its controller."""
    global app, window
    home = Path(tempfile.mkdtemp())
    shutil.copytree(plugin, home / ".moleditpy" / "plugins" / "large_system_viewer")
    options = {"ribbon_color_mode": "rainbow", "auto_open_panel": False, "large_action": "switch", "switch_threshold": 10, "show_box": False, "whole_molecules": False, **options}
    (home / ".moleditpy" / "plugins" / "large_system_viewer" / "settings.json").write_text(json.dumps(options))
    (home / ".moleditpy" / "settings.json").write_text(json.dumps({"background_color": "#FFFFFF", "show_3d_axes": False, "projection_mode": "Orthographic"}))
    os.environ["HOME"] = os.environ["USERPROFILE"] = str(home)
    from PySide6.QtWidgets import QApplication, QMessageBox

    for name in ("warning", "critical", "information", "question"):
        setattr(QMessageBox, name, staticmethod(lambda *a, **k: QMessageBox.StandardButton.Yes))
    app = QApplication(["moleditpy"])
    from moleditpy.ui.main_window import MainWindow

    window = MainWindow()
    window.setGeometry(40, 60, width, height)
    window.show()
    pump(1.5)
    return window._large_system_viewer_controller


# ---- ubiquitin_md.gif
def ubiquitin(plugin, trajectory):
    path = Path(trajectory).resolve()
    lines = path.read_text().splitlines()
    ca = np.array([[float(line[30 + 8 * i : 38 + 8 * i]) for i in range(3)] for line in lines if line[12:16] == " CA "]).reshape(-1, 76, 3)
    viewer = start(plugin, 800, 880, representation="ribbon")
    viewer.open_file(str(path))
    pump(2)
    core = ca[0][:70]
    middle = core.mean(0)
    x, y = np.linalg.svd(core - middle)[2][:2]
    z = np.cross(x, y)
    if (ca[:, 75].mean(0) - middle) @ x < 0:  # the moving end to the right
        x, y = -x, -y
    points = ca.reshape(-1, 3) - middle
    ends = [((points @ v).max() + (points @ v).min()) / 2 for v in (x, y)]
    p = window.view_3d_manager.plotter
    camera, (w, h) = p.camera, p.window_size
    camera.parallel_projection = True
    camera.focal_point = middle + ends[0] * x + ends[1] * y
    camera.position = np.array(camera.focal_point) + 120 * z
    camera.up = y
    camera.parallel_scale = max(np.ptp(points @ y) / 2 + 3, (np.ptp(points @ x) / 2 + 3) * h / w)
    p.renderer.ResetCameraClippingRange()
    p.render()
    pump(0.3)
    raw = Path(tempfile.mkdtemp()) / "raw.gif"
    viewer.export_gif(str(raw), 8, 1, False, True)
    # crop, and write the time over each frame (0.5 ns apart)
    frames = [f.convert("RGB") for f in ImageSequence.Iterator(Image.open(raw))]
    boxes = np.array([ImageChops.difference(f, Image.new("RGB", f.size, "white")).point(lambda v: 255 if v > 12 else 0).getbbox() for f in frames])
    x0, y0, x1, y1 = (int(v) for v in (*boxes[:, :2].min(0) - 14, *boxes[:, 2:].max(0) + 14))
    font, pages = ImageFont.truetype(str(FONTS / "DejaVuSans.ttf"), 17), []
    for k, frame in enumerate(frames):
        page = Image.new("RGB", (x1 - x0, y1 - y0 + 34), "white")
        page.paste(frame.crop((x0, y0, x1, y1)), (0, 34))
        ImageDraw.Draw(page).text((14, 9), f"{k * 0.5:4.1f} ns", font=font, fill="#222222")
        pages.append(page)
    sample = Image.new("RGB", (pages[0].width, pages[0].height * 3))
    for n, k in enumerate((0, len(pages) // 2, -1)):
        sample.paste(pages[k], (0, pages[0].height * n))
    palette = sample.quantize(128, dither=Image.Dither.NONE)
    pages = [page.quantize(palette=palette, dither=Image.Dither.NONE) for page in pages]
    for page in pages:  # the background exactly white
        white, colors = page.getpixel((2, 2)), page.getpalette()
        colors[3 * white : 3 * white + 3] = [255] * 3
        page.putpalette(colors)
    pages[0].save(OUT / "ubiquitin_md.gif", save_all=True, append_images=pages[1:], duration=120, loop=0, optimize=True)


# ---- molecule_scales.webp: water, anthracene, carotene, ubiquitin, ubiquitin in water
WIDTH, HEIGHT, CAPTION, FPS = 960, 600, 0.215, 15
HOLD, MOVE = [1.5, 1.5, 1.6, 1.8, 2.4], [1.1, 1.1, 1.1, 1.3, 1.5]
TOTAL = sum(HOLD) + sum(MOVE)
FRAMES = int(TOTAL * FPS)
SCENES = [(-2.4, 2.4, -1.5, 1.9), (-2.2, 16.2, -4.4, 4.4), (-9, 25, -15, 4.5), (-10, 68, -24, 20), (-10, 117, -51, 45)]
TEXT = [
    ("Water", "3 atoms", "CCSD(T)"),
    ("Anthracene", "24 atoms", "DLPNO-CCSD(T), DFT"),
    ("β-Carotene", "96 atoms", "DFT"),
    ("Ubiquitin", "1,231 atoms", "Semiempirical methods, QM/MM"),
    ("Ubiquitin in water", "22,372 atoms", "Molecular dynamics (MD)"),
]


def mix(a, b, t):
    return a + (b - a) * t


def scene_view(box):
    w, h = (box[1] - box[0]) * 1.07, (box[3] - box[2]) * 1.07
    high = max(h / (1 - CAPTION), w * HEIGHT / WIDTH)
    return np.array([(box[0] + box[1]) / 2, (box[2] + box[3]) / 2 - CAPTION / 2 * high, np.log(high)])


def timeline(t):
    """Scene, next scene, progress, view (x, y, log height), opacity of water, place of the protein."""
    for i in range(5):
        if t < HOLD[i]:
            j, u = i, 0.0
            break
        t -= HOLD[i]
        if t < MOVE[i]:
            s = t / MOVE[i]
            j, u = (i + 1) % 5, s**3 * (s * (6 * s - 15) + 10)
            break
        t -= MOVE[i]
    a, b = scene_view(SCENES[i]), scene_view(SCENES[j])
    view = mix(a, b, u)
    if i != j:
        view[:2] = mix(a[:2], b[:2], (np.exp(view[2]) - np.exp(a[2])) / (np.exp(b[2]) - np.exp(a[2])))
    if i == j:
        water = float(i == 4)
    else:
        water = float(np.clip(2 * u - 1, 0, 1)) if j == 4 else float(np.clip(1 - 2 * u, 0, 1)) if i == 4 else 0.0
    place = [72 if k == 4 else 47 for k in (i, j)]
    return i, j, u, view, water, mix(*place, u)


def turn(y, x):
    a, b = np.radians(y), np.radians(x)
    ry = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
    rx = np.array([[1, 0, 0], [0, np.cos(b), -np.sin(b)], [0, np.sin(b), np.cos(b)]])
    return (rx @ ry).T


def flat_molecule(name):
    lines = [line.split() for line in (DYES / f"{name}_opt.xyz").read_text().split("\n")]
    rows = lines[2 : 2 + int(lines[0][0])]
    x = np.array([[float(v) for v in r[1:4]] for r in rows])
    x -= x.mean(0)
    v = np.linalg.svd(x, full_matrices=False)[2]
    return [r[0] for r in rows], x @ (v if np.linalg.det(v) > 0 else v * [[1], [1], [-1]]).T


def solvated_protein(gro):
    """Protein, waters and ions, with the solvent in the compact cell around the protein."""
    lines = Path(gro).read_text().split("\n")
    n = int(lines[1])
    names = [(int(line[:5]), line[5:10].strip(), line[10:15].strip()) for line in lines[2 : 2 + n]]
    x = np.array([[float(line[20 + 8 * i : 28 + 8 * i]) for i in range(3)] for line in lines[2 : 2 + n]]) * 10
    b = [float(v) * 10 for v in lines[2 + n].split()] + [0] * 6
    cell = np.array([[b[0], b[3], b[4]], [b[5], b[1], b[6]], [b[7], b[8], b[2]]])
    inverse, kind = np.linalg.inv(cell), np.array([r[1] for r in names])
    solvent, ion = kind == "SOL", np.isin(kind, ("NA", "CL"))
    protein = ~solvent & ~ion
    x -= x[protein].mean(0)
    shifts = (np.array(list(np.ndindex(5, 5, 5))) - 2) @ cell

    def compact(v):
        return v + shifts[((v[:, None] + shifts) ** 2).sum(2).argmin(1)]

    first = np.where(solvent & np.array([r[2] == "OW" for r in names]))[0]
    oxygen = compact(x[first])
    water = [oxygen]
    for k in (1, 2):
        d = x[first + k] - x[first]
        water.append(oxygen + d - np.rint(d @ inverse) @ cell)
    alpha = x[protein][[r[2] == "CA" for r, keep in zip(names, protein) if keep]]
    v = np.linalg.svd(alpha, full_matrices=False)[2]
    v = v if np.linalg.det(v) > 0 else v * [[1], [1], [-1]]
    return [r for r, keep in zip(names, protein) if keep], x[protein] @ v.T, len(first), [r for r, keep in zip(names, ion) if keep], np.r_[np.stack(water, 1).reshape(-1, 3), compact(x[ion])] @ v.T


def pdb_rows(record, rows, chain):
    """PDB lines with %8.3f in place of the coordinates; rows: (atom, residue, number, element)."""
    return ["%-6s%5d %-4s %3s %s%4d    " % (record, 0, " " + n if len(n) < 4 else n, r, chain, q % 10000) + "%8.3f%8.3f%8.3f" + "  1.00  0.00          %2s\n" % e for n, r, q, e in rows]


def write_frames(folder, gro, structure, wanted):
    protein, xp, waters, ions, xs = solvated_protein(gro)
    a = np.radians(52.25)
    water = ["O", "H", "H"], np.array([[0, 0.35, 0], [0.96 * np.sin(a), 0.35 - 0.96 * np.cos(a), 0], [-0.96 * np.sin(a), 0.35 - 0.96 * np.cos(a), 0]])
    anthracene, carotene = flat_molecule("anthracene"), flat_molecule("carotene")
    head = pdb_rows("ATOM", [({"OC1": "O", "OC2": "OXT"}.get(n, n), r, q, n[0]) for q, r, n in protein], "A")
    for chain, name, m in (("B", "MOL", water), ("C", "ANT", anthracene), ("D", "CAR", carotene)):
        head += pdb_rows("HETATM", [(e + str(i + 1), name, 1, e) for i, e in enumerate(m[0])], chain)
    tail = pdb_rows("HETATM", [(n, "SOL", i + 1, n[0]) for i in range(waters) for n in ("OW", "HW1", "HW2")], "W")
    tail += pdb_rows("HETATM", [(r[1], r[1], i + 1, r[1]) for i, r in enumerate(ions)], "X")
    sheets = [line + "\n" for line in Path(structure).read_text().splitlines() if line[:6] in ("HELIX ", "SHEET ")]
    dry, wet, dry_frames, wet_frames = sheets[:], sheets[:], [], []
    for k in wanted:
        t = k / FPS
        i, j, u, _, opacity, place = timeline(t)
        swing = np.sin(4 * np.pi * t / TOTAL)
        large, third = (mix(float(i >= n), float(j >= n), u) for n in (3, 2))
        place += 18 * (1 - large)
        spin = turn(360 * t / TOTAL, 0)
        x = np.r_[
            xp @ spin + [place, -3, 0],
            water[1] @ turn(28 * swing, 0),
            anthracene[1] @ turn(30 * swing, 18) + [9.3, 0, 0],
            carotene[1] @ turn(22 * swing, 14) + [8, -10 - 8 * (1 - third), 0],
        ]
        if opacity > 0:
            text, lines, done, x = head + tail, wet, wet_frames, np.r_[x, xs @ spin + [place, -3, 0]]
        else:
            text, lines, done = head, dry, dry_frames
        done.append(k)
        lines.append(f"MODEL     {len(done):4d}\n" + "".join(text) % tuple(x.ravel()) + "ENDMDL\n")
    (folder / "dry.pdb").write_text("".join(dry) + "END\n")
    (folder / "wet.pdb").write_text("".join(wet) + "END\n")
    return dry_frames, wet_frames


def scales(plugin, gro, structure, test):
    folder = Path(tempfile.mkdtemp())
    ends = np.cumsum([0] + [a + b for a, b in zip(HOLD, MOVE)])
    wanted = [int((ends[k] + HOLD[k] * 0.6) * FPS) for k in range(5)] if test else list(range(FRAMES))
    dry_frames, wet_frames = write_frames(folder, gro, structure, wanted)
    viewer = start(plugin, 1040, 830, representation="ribbon_ligands")
    bold, normal, small = (ImageFont.truetype(str(FONTS / n), s * 2) for n, s in (("DejaVuSans-Bold.ttf", 36), ("DejaVuSans.ttf", 25), ("DejaVuSans.ttf", 21)))
    pictures = {}

    def shoot(k, index, wet):
        i, j, u, view, opacity, _ = timeline(k / FPS)
        if wet:
            viewer.set_selection_display("Solvent", "licorice", True, max(1, round(25 * opacity)), None)
        viewer.show_frame(index, commit=False)
        p = window.view_3d_manager.plotter
        (w, h), high = p.window_size, np.exp(view[2])
        seen = high if w >= WIDTH * h / HEIGHT else high * h / (w * HEIGHT / WIDTH)
        camera = p.camera
        camera.parallel_projection = True
        camera.focal_point, camera.position, camera.up = (view[0], view[1], 0), (view[0], view[1], 300), (0, 1, 0)
        camera.parallel_scale, camera.clipping_range = seen / 2, (1, 700)
        p.render()
        image = Image.fromarray(p.screenshot(return_img=True, scale=2)).convert("RGB")
        ch = high * image.height / seen
        cw = ch * WIDTH / HEIGHT
        image = image.crop([round(v) for v in ((image.width - cw) / 2, (image.height - ch) / 2, (image.width + cw) / 2, (image.height + ch) / 2)]).resize((WIDTH * 2, HEIGHT * 2), Image.LANCZOS)
        pen, y = ImageDraw.Draw(image, "RGBA"), int(HEIGHT * 2 * (1 - CAPTION))
        for scene, alpha in ((i, 1.0),) if i == j else ((i, np.clip(1 - 2.5 * u, 0, 1)), (j, np.clip(2.5 * u - 1.5, 0, 1))):
            name, size, method = TEXT[scene]
            alpha = int(255 * alpha)
            pen.text((72, y + 104), name, font=bold, fill=(15, 23, 42, alpha), anchor="ls")
            pen.text((108 + pen.textlength(name, font=bold), y + 104), size, font=normal, fill=(71, 85, 105, alpha), anchor="ls")
            pen.text((72, y + 196), method, font=normal, fill=(37, 99, 235, alpha), anchor="ls")
        px = HEIGHT * 2 / high
        bar = [v for v in (1, 2, 5, 10, 20, 50) if v * px < 400][-1]
        x1, y = (WIDTH - 36) * 2, (HEIGHT - 34) * 2
        pen.line((x1 - bar * px, y, x1, y), fill=(71, 85, 105), width=6)
        pen.text((x1 - bar * px / 2, y - 16), f"{bar / 10:g} nm", font=small, fill=(71, 85, 105), anchor="mb")
        pictures[k] = image.resize((WIDTH, HEIGHT), Image.LANCZOS)

    for name, frames in (("dry.pdb", dry_frames), ("wet.pdb", wet_frames)):
        viewer.open_file(str(folder / name))
        pump(1.5)
        if frames is wet_frames:
            viewer.select("resname SOL,NA,CL as Solvent")
        for index, k in enumerate(frames):
            shoot(k, index, frames is wet_frames)
        window.state_manager.has_unsaved_changes = False
    if test:
        for n, k in enumerate(wanted):
            pictures[k].save(OUT.parent / f"scales_test_{n + 1}.png")
        return
    frames = [pictures[k] for k in wanted]
    frames[0].save(OUT / "molecule_scales.webp", save_all=True, append_images=frames[1:], duration=67, loop=0, quality=65, method=4)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--plugin", required=True)
    commands = parser.add_subparsers(dest="picture", required=True)
    one = commands.add_parser("ubiquitin")
    one.add_argument("trajectory")
    two = commands.add_parser("scales")
    two.add_argument("gro")
    two.add_argument("structure")
    two.add_argument("--test", action="store_true")
    args = parser.parse_args()
    if args.picture == "ubiquitin":
        ubiquitin(args.plugin, args.trajectory)
    else:
        scales(args.plugin, args.gro, args.structure, args.test)
    window.state_manager.has_unsaved_changes = False
    sys.stdout.flush()
    os._exit(0)

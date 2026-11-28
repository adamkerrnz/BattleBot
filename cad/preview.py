#!/usr/bin/env python3
"""Render a PNG contact sheet of every printable part (python3 cad/preview.py).

The assembly_*.png images were rendered from stl/reference/assembly_reference.stl
in a WebGL viewer; open that STL (or the .glb) in any 3D viewer for the full bot."""
import os, sys, math
import numpy as np
import trimesh
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import generate as g

COL = {"chassis": "#2f5a3f", "lid_cab": "#3b6b4c", "lid_bonnet": "#3b6b4c", "drum_core": "#3a3d40",
       "motor_pulley": "#9aa0a6", "wheel_hub_x2": "#b9bdb6", "tyre_x2": "#262726", "roof_rack": "#1b1d1c",
       "spare_wheel": "#2f5a3f", "bullbar_hoop_x2": "#1b1d1c", "weapon_lock_pin": "#ef7a1f"}

def tm(m):
    mesh = m.to_mesh()
    return trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts))

def draw(ax, mesh, color, light=np.array([0.4, -0.6, 0.8])):
    light = light / np.linalg.norm(light)
    tris = mesh.vertices[mesh.faces]
    shade = np.clip(mesh.face_normals @ light, 0, 1) * 0.65 + 0.35
    base = np.array(matplotlib.colors.to_rgb(color))
    fc = np.clip(base[None, :] * shade[:, None] * 1.15, 0, 1)
    pc = Poly3DCollection(tris, facecolors=fc, edgecolors="none", linewidths=0)
    ax.add_collection3d(pc)

def frame(ax, meshes, elev=24, azim=-58):
    pts = np.vstack([m.vertices for m in meshes])
    lo, hi = pts.min(0), pts.max(0)
    c, r = (lo + hi) / 2, (hi - lo).max() / 2
    ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r, c[2] + r)
    ax.set_box_aspect((1, 1, 1)); ax.view_init(elev, azim); ax.set_axis_off()

def parts_sheet(path):
    names = [p[0] for p in g.PARTS]
    cols = 4
    rows = math.ceil(len(names) / cols)
    fig = plt.figure(figsize=(cols * 3.4, rows * 3.3), dpi=110)
    for i, (name, fn, matl, *_ ) in enumerate(g.PARTS):
        ax = fig.add_subplot(rows, cols, i + 1, projection="3d")
        m = tm(fn())
        draw(ax, m, COL.get(name, "#777"))
        frame(ax, [m])
        ext = m.bounds[1] - m.bounds[0]
        ax.set_title(f"{name}\n{ext[0]:.0f} x {ext[1]:.0f} x {ext[2]:.0f} mm, {matl}", fontsize=8)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)

if __name__ == "__main__":
    os.makedirs(g.PREV_DIR, exist_ok=True)
    parts_sheet(os.path.join(g.PREV_DIR, "parts.png"))
    print("previews written to", g.PREV_DIR)

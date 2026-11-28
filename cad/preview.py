#!/usr/bin/env python3
"""Render PNG previews of each STL and an exploded assembly (python3 cad/preview.py)."""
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

def assembly(path, explode=0.0, elev=22, azim=-55, title=""):
    P = g
    items = []
    items.append((tm(g.chassis()), COL["chassis"]))
    items.append((tm(g.lid_cab().translate((0, 0, g.top_frame_cab + explode * 1.0))), COL["lid_cab"]))
    items.append((tm(g.lid_bonnet().translate((0, 0, g.top_frame_bonnet + explode * 1.0))), COL["lid_bonnet"]))
    items.append((tm(g.roof_rack().translate((0, 0, g.cab_top + explode * 2.0))), COL["roof_rack"]))
    items.append((tm(g.drum_core().rotate((0, 90, 0)).translate((P.pulley_x0, P.drum_y, P.drum_z + explode * 0.0))
                     .translate((0, explode * 0.6, 0))), COL["drum_core"]))
    for s in (-1, 1):
        x0 = s * P.wheel_x0 if s > 0 else -P.wheel_x0 - P.wheel_w
        hub = g.wheel_hub().rotate((0, 90 if s > 0 else -90, 0))
        hub = hub.translate((s * (P.wheel_x0 + (0 if s > 0 else 0)) + (0 if s > 0 else 0), P.wheel_y, P.axle_z))
        items.append((tm(hub.translate((s * explode * 0.5, 0, 0))), COL["wheel_hub_x2"]))
        ty = g.tyre().rotate((0, 90 if s > 0 else -90, 0)).translate((s * (P.wheel_x0 + 0.8), P.wheel_y, P.axle_z))
        items.append((tm(ty.translate((s * explode * 0.8, 0, 0))), COL["tyre_x2"]))
    sp = g.spare_wheel().rotate((-90, 0, 0)).translate((P.spare_x, P.rear_y - 4.6 + 0.0, P.spare_z))
    items.append((tm(sp.translate((0, -explode * 0.6, 0))), COL["spare_wheel"]))
    for s in (-1, 1):
        hp = g.bullbar_hoop().translate((27.0, 9.0, 0))            # back to fork-face coords (Y, Z, out)
        hp = hp.rotate((90, 0, 90)) if s > 0 else hp.rotate((90, 0, 90)).mirror((1, 0, 0))
        hp = hp.translate((s * (P.fork_in + P.fork_t + explode * 0.4), 0, 0))
        items.append((tm(hp), COL["bullbar_hoop_x2"]))
    fig = plt.figure(figsize=(9, 7), dpi=120)
    ax = fig.add_subplot(111, projection="3d")
    for m, c in items:
        draw(ax, m, c)
    frame(ax, [m for m, _ in items], elev, azim)
    if title:
        ax.set_title(title, fontsize=11)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)

if __name__ == "__main__":
    os.makedirs(g.PREV_DIR, exist_ok=True)
    parts_sheet(os.path.join(g.PREV_DIR, "parts.png"))
    assembly(os.path.join(g.PREV_DIR, "assembly.png"), 0, title="Seventy8: printed parts assembled")
    assembly(os.path.join(g.PREV_DIR, "assembly_exploded.png"), 14, title="Exploded")
    assembly(os.path.join(g.PREV_DIR, "assembly_rear.png"), 0, elev=20, azim=125, title="Rear 3/4")
    print("previews written to", g.PREV_DIR)

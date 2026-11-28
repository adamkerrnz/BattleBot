#!/usr/bin/env python3
"""
Seventy8 antweight: parametric generator for all 3D-printed parts.

    pip install manifold3d trimesh numpy matplotlib
    python3 cad/generate.py            # writes stl/*.stl and cad/previews/*.png

Bot frame used throughout (millimetres):
    X = across the bot (+X = right-hand side, driver's view)
    Y = forward (+Y = front, the drum end)
    Z = up (Z = 0 is the floor)
Each STL is exported in its print orientation, sitting on Z = 0.

Edit the parameters below to suit the parts you actually buy, then re-run.
"""
import math, os, sys
import numpy as np
from manifold3d import Manifold, CrossSection
import trimesh

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
STL_DIR = os.path.join(ROOT, "stl")
PREV_DIR = os.path.join(HERE, "previews")
SEG = 64

# ----------------------------------------------------------------- parameters
P = dict(
    # overall
    axle_z=17.5,            # wheel axle height = mid-height, so it drives either way up
    lid_t=1.0,              # top lid thickness (cab and bonnet)
    floor_t=1.0,            # integrated chassis floor
    floor_z=2.5,            # underside of the chassis floor
    cab_top=32.5,           # top of cab lid
    bonnet_top=29.5,        # top of bonnet lid
    wall=2.0,               # side / rear wall (TPU)
    rear_half_w=39.0,       # cab body half-width (outer)
    front_half_w=49.0,      # bonnet / guard section half-width (outer)
    rear_y=-50.0, step_y=2.0, face_y=22.0, nose_y=46.0,
    # drum and forks
    drum_y=36.5, drum_z=16.0, fork_in=19.0, fork_t=5.0,
    core_d=22.0, core_x0=-11.0, core_x1=17.0,     # printed core length 28 mm
    pulley_x0=-15.0,                               # integrated drum pulley, X -15..-11
    drum_pulley_pitch_d=10.0, motor_pulley_pitch_d=12.0, belt_d=2.0,
    tooth_w=3.0, tooth_seat=2.0,                   # 3 x 4 mm steel tooth, 2 mm seated
    shaft_d=3.0, bearing_od=6.0, bearing_w=2.5,    # MR63 bearings
    lock_r=7.0,                                    # weapon-lock pin radius on drum end face
    # weapon motor (1806 outrunner), shaft pointing -X toward the belt plane
    wmotor_y=8.0, wmotor_d=23.0, wmotor_len=16.0, wplate_x0=-17.5, wplate_t=2.0,
    wmotor_hole_sq=12.0, boss_r=2.6, boss_h=5.5,      # M2 mounting holes on a square of this side: CHECK YOUR MOTOR
    wmotor_shaft_clear=8.0,
    motor_bore=5.0,           # motor pulley bore (M5 prop shaft); 2 or 3 for a plain shaft
    # drive (N20 gearmotors) and wheels
    wheel_y=-32.0, n20_w=12.0, n20_h=10.0, n20_gear_len=9.0, n20_motor_len=15.0,
    n20_boss_clear=4.4, n20_screw_sp=9.0, n20_screw_d=1.8,
    wheel_d=35.0, wheel_w=9.0, wheel_x0=40.0, hub_d=26.0, dshaft=3.0, dflat=2.5,
    # misc
    insert_d=3.2, insert_depth=5.0, screw_clear=2.2,
    spare_x=-18.0, spare_z=14.5, spare_hole=14.0,
)
globals().update(P)

# ----------------------------------------------------------------- helpers
def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))

def cyl(r, h, axis="z", at=(0, 0, 0), seg=SEG, r2=None):
    m = Manifold.cylinder(h, r, r if r2 is None else r2, seg, True)
    if axis == "x":
        m = m.rotate((0, 90, 0))
    elif axis == "y":
        m = m.rotate((90, 0, 0))
    return m.translate(at)

def ring(r_in, r_out, h, axis="z", at=(0, 0, 0)):
    return cyl(r_out, h, axis, at) - cyl(r_in, h + 1, axis, at)

def torus_z(R, r, at=(0, 0, 0), seg=SEG):
    return CrossSection.circle(r, 24).translate((R, 0)).revolve(seg).translate(at)

def union(ms):
    out = None
    for m in ms:
        out = m if out is None else out + m
    return out

def vol(m):
    return m.volume() if hasattr(m, "volume") else m.get_volume()

def tube_path(pts, r):
    """Swept tube along a polyline, as a hull of spheres per segment."""
    sph = [Manifold.sphere(r, 24).translate(p) for p in pts]
    return union([Manifold.batch_hull([a, b]) for a, b in zip(sph, sph[1:])])

top_frame_cab = cab_top - lid_t
top_frame_bonnet = bonnet_top - lid_t
z0 = floor_z + floor_t       # top of the floor
BIG = 200

# lid screw columns: (x, y, top of column)
COLS_CAB = [(sx * 34.0, y) for sx in (-1, 1) for y in (-45.0, -9.0)]
COLS_BON = [(sx * 44.0, y) for sx in (-1, 1) for y in (6.0, 17.0)]

# ----------------------------------------------------------------- chassis
def chassis():
    rw, fw, w = rear_half_w, front_half_w, wall
    outer = box(-rw, rw, rear_y, step_y, floor_z, top_frame_cab) + \
            box(-fw, fw, step_y, face_y, floor_z, top_frame_bonnet)
    hollow = box(-(rw - w), rw - w, rear_y + w, step_y + w, z0, BIG) + \
             box(-(fw - w), fw - w, step_y + w, face_y - w, z0, BIG)
    m = outer - hollow
    # cab front beam (closes the step between cab lid and bonnet lid)
    m += box(-(rw - w), rw - w, step_y - 3, step_y, top_frame_bonnet, top_frame_cab)
    # forks, full height down to the floor line (they double as front skids)
    for s in (-1, 1):
        m += box(min(s * fork_in, s * (fork_in + fork_t)), max(s * fork_in, s * (fork_in + fork_t)),
                 face_y - w, nose_y, floor_z, top_frame_bonnet)
    # lid screw columns
    for cols, top, half in ((COLS_CAB, top_frame_cab, rw), (COLS_BON, top_frame_bonnet, fw)):
        for x, y in cols:
            sx = 1 if x > 0 else -1
            zb = top - boss_h
            m += cyl(boss_r, boss_h, "z", (x, y, zb + boss_h / 2))
            m += box(min(x, sx * (half - w / 2)), max(x, sx * (half - w / 2)), y - boss_r, y + boss_r, zb, top)
            m += box(min(x, sx * (half - w / 2)), max(x, sx * (half - w / 2)), y - 0.6, y + 0.6, zb - 4, zb)  # gusset
    # N20 clamp blocks against the side walls
    for s in (-1, 1):
        xi = s * (rw - w)
        m += box(min(xi, xi - s * 9), max(xi, xi - s * 9), wheel_y - n20_w / 2 - 1.8, wheel_y + n20_w / 2 + 1.8,
                 axle_z - n20_h / 2 - 1.8, axle_z + n20_h / 2 + 1.8)
        m += box(min(xi, xi - s * 9), max(xi, xi - s * 9), wheel_y - 1, wheel_y + 1, z0, axle_z)   # web to floor
    # weapon motor plate (motor on the -X side, shaft pointing -X)
    m += box(wplate_x0, wplate_x0 + wplate_t, wmotor_y - 11.5, face_y - w, z0, top_frame_bonnet)

    cut = []
    # lid heat-set insert holes, top and bottom of every column
    for x, y in COLS_CAB:
        cut.append(cyl(insert_d / 2, 2 * insert_depth, "z", (x, y, top_frame_cab)))
    for x, y in COLS_BON:
        cut.append(cyl(insert_d / 2, 2 * insert_depth, "z", (x, y, top_frame_bonnet)))
    # floor lightening pockets (clear of the motors, collars and battery seat)
    for xa, xb in ((-30, -16), (-12, 12), (16, 30)):
        cut.append(box(xa, xb, -46 + 1, -40, floor_z - 1, z0 + 0.01))
    for xa, xb in ((-24, -4), (4, 24)):
        cut.append(box(xa, xb, -22, -4, floor_z - 1, z0 + 0.01))
    for sx in (-1, 1):
        cut.append(box(min(sx * 38, sx * 46), max(sx * 38, sx * 46), 7, 15, floor_z - 1, z0 + 0.01))
    # fork profile: drop the top-front corner (drum stays fully supported at the shaft)
    for sx in (-1, 1):
        cutter = box(-6, 6, 0, 40, 0, 20).rotate((-16, 0, 0)).translate((sx * (fork_in + fork_t / 2), 22.0, 27.0))
        cut.append(cutter ^ box(-BIG, BIG, 38.0, BIG, -BIG, BIG))
    # fork lightening windows, clear of the shaft, lock and hoop holes
    for sx in (-1, 1):
        xa, xb = sorted((sx * (fork_in - 1), sx * (fork_in + fork_t + 1)))
        cut.append(box(xa, xb, 22.5, 30.5, 7.0, 19.5))
        cut.append(box(xa, xb, 40.0, 43.5, 13.0, 23.0))
    for dy, dz in ((-8.5, 0), (8.5, 0), (0, -8.5), (0, 8.5)):
        cut.append(cyl(2.4, 10, "x", (wplate_x0, wmotor_y + dy, drum_z + dz)))
    # drum shaft holes and weapon lock hole (right fork)
    cut.append(cyl(shaft_d / 2 + 0.05, 120, "x", (0, drum_y, drum_z)))
    cut.append(cyl(1.65, 20, "x", (fork_in + fork_t / 2, drum_y, drum_z + lock_r)))
    # bullbar hoop screw holes (M2 into inserts, both forks)
    for s in (-1, 1):
        for (yy, zz) in ((27.0, 24.0), (42.5, 8.0)):
            cut.append(cyl(insert_d / 2, 8, "x", (s * (fork_in + fork_t), yy, zz)))
    # N20 pockets, shaft bosses and screw holes
    for s in (-1, 1):
        xi = s * (rw - w)
        cut.append(box(min(xi, xi - s * 11), max(xi, xi - s * 11),
                       wheel_y - n20_w / 2 - 0.1, wheel_y + n20_w / 2 + 0.1,
                       axle_z - n20_h / 2 - 0.1, axle_z + n20_h / 2 + 0.1))
        cut.append(cyl(n20_boss_clear / 2, 12, "x", (s * rw, wheel_y, axle_z)))
        for d in (-1, 1):
            cut.append(cyl(n20_screw_d / 2, 12, "x", (s * rw, wheel_y + d * n20_screw_sp / 2, axle_z)))
    # weapon motor plate: shaft clearance + 4 x M2
    cut.append(cyl(wmotor_shaft_clear / 2, 10, "x", (wplate_x0, wmotor_y, drum_z)))
    h = wmotor_hole_sq / 2
    for dy in (-h, h):
        for dz in (-h, h):
            cut.append(cyl(1.1, 10, "x", (wplate_x0, wmotor_y + dy, drum_z + dz)))
    # belt slot through the front bulkhead, in the belt plane
    cut.append(box(-17.0, -9.0, face_y - w - 1, face_y + 1, drum_z - 9, drum_z + 9))
    # rear: spare-wheel plug hole (power switch access) and number-plate recess
    cut.append(cyl(spare_hole / 2, 12, "y", (spare_x, rear_y, spare_z)))
    cut.append(box(-4, 18, rear_y - 1, rear_y + 0.6, 4.4, 10.4))
    # styling: shut lines, two-tone seam, window recesses, lights, grille
    for s in (-1, 1):
        xo = s * rw
        for y in (-29.8, -19.2, -8.2):
            cut.append(box(xo - 0.6, xo + 0.6, y - 0.3, y + 0.3, z0 + 1, top_frame_cab - 0.5))
        cut.append(box(xo - 0.6, xo + 0.6, rear_y + 1, step_y - 0.5, 14.3, 14.9))
        for a, b in ((-41, -35.5), (-28, -22.5), (-16, -10.5), (-5, -1)):   # open side windows
            cut.append(box(xo - 3, xo + 3, a, b, 22.0, top_frame_cab - 1.2))
        cut.append(box(s * 34 - 5.25, s * 34 + 5.25, face_y - 0.8, face_y + 1, 19.75, 25.25))
        cut.append(box(s * 34 - 2.5, s * 34 + 2.5, face_y - 0.6, face_y + 1, 15.6, 18.0))
        cut.append(box(s * 35.5 - 2, s * 35.5 + 2, rear_y - 1, rear_y + 0.6, 17.0, 25.0))
    cut.append(box(-32, 12, rear_y - 1, rear_y + w + 1, 23.0, top_frame_cab - 1.2))   # rear-door window
    for sx in (-1, 1):                                                               # bumper vents
        cut.append(box(min(sx * 27, sx * 44), max(sx * 27, sx * 44), face_y - w - 1, face_y + 1, 6.0, 13.0))
    cut.append(box(21, 35, 6.5, 16.5, floor_z - 1, z0 + 0.01))                       # floor pockets,
    cut.append(box(-14, -4, 6.5, 16.5, floor_z - 1, z0 + 0.01))                      # bonnet section
    for zz in (24.6, 26.4):
        cut.append(box(-12, 12, face_y - 0.6, face_y + 1, zz - 0.4, zz + 0.4))
    m = m - union(cut)

    # add-ons after cutting: wheel-arch lips and rear-door ladder relief
    for s in (-1, 1):
        lip = ring(18.6, 20.0, 3.0, "x", (s * (rw + 1.5), wheel_y, axle_z))
        lip = lip ^ box(-BIG, BIG, -BIG, BIG, z0, top_frame_cab)
        m += lip
    for x in (21.0, 28.0):
        m += box(x - 0.45, x + 0.45, rear_y - 0.9, rear_y, 12.0, 29.0)
    z = 13.0
    while z <= 28.5:
        m += box(20.5, 28.5, rear_y - 0.7, rear_y, z - 0.3, z + 0.3)
        z += 3.6
    return m

# ----------------------------------------------------------------- lids
def countersink(x, y, z_top, t):
    return cyl(screw_clear / 2, 10, "z", (x, y, z_top - t / 2)) + \
           cyl(0.1, 1.2, "z", (x, y, z_top - 0.6), r2=2.1)

def lid_cab():
    rw = rear_half_w
    m = box(-rw, rw, rear_y, step_y, 0, lid_t)
    for y0_, y1_ in ((-40, -29), (-25, -14)):          # pockets hidden under the roof rack
        m -= box(-27, 27, y0_, y1_, -1, 5)
    for x, y in COLS_CAB:
        m -= countersink(x, y, lid_t, lid_t)
    return m

def lid_bonnet():
    fw = front_half_w
    m = box(-fw, fw, step_y, face_y, 0, lid_t)
    m += box(-20, 20, step_y + 1, face_y - 1, lid_t, lid_t + 0.4)   # bonnet bulge
    for x, y in COLS_BON:
        m -= countersink(x, y, lid_t, lid_t)
    return m

# ----------------------------------------------------------------- drum
def drum_core():
    """Printed axis-vertical. Local Z = bot X; Z=0 is the pulley end."""
    L = core_x1 - core_x0
    pl = core_x0 - pulley_x0
    r = core_d / 2
    m = cyl(r, L, "z", (0, 0, pl + L / 2))
    # integrated pulley with a round-belt groove
    flange = drum_pulley_pitch_d / 2 + belt_d / 2 + 0.8
    m += cyl(flange, pl, "z", (0, 0, pl / 2))
    m -= torus_z(drum_pulley_pitch_d / 2 + belt_d / 2 - 0.2, belt_d / 2 + 0.1, (0, 0, pl / 2))
    # tooth seats with 2 x M2 insert holes each
    for s in (-1, 1):
        y0, y1 = (r - tooth_seat, r + 0.5) if s > 0 else (-r - 0.5, -r + tooth_seat)
        m -= box(-tooth_w / 2 - 0.05, tooth_w / 2 + 0.05, y0, y1, pl, pl + L + 0.1)
        for zz in (pl + 7, pl + L - 7):
            m -= cyl(insert_d / 2, 2 * insert_depth, "y", (0, s * (r - tooth_seat), zz))
    # axial lightening holes between the teeth, blind from the plain end
    for a in (45, 135, 225, 315):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        m -= cyl(2.5, L - 2.5, "z", (6.4 * ca, 6.4 * sa, pl + 2.5 + (L - 2.5) / 2 + 0.01))
    # bearings both ends, shaft clearance
    m -= cyl(bearing_od / 2, 2 * bearing_w, "z", (0, 0, 0))
    m -= cyl(bearing_od / 2, 2 * bearing_w, "z", (0, 0, pl + L))
    m -= cyl(shaft_d / 2 + 0.25, 100, "z", (0, 0, 0))
    # weapon-lock pin hole in the plain end face, 90 deg from the teeth
    m -= cyl(1.75, 8, "z", (lock_r, 0, pl + L))
    return m

def motor_pulley():
    t = 4.0
    flange = motor_pulley_pitch_d / 2 + belt_d / 2 + 0.8
    m = cyl(flange, t, "z", (0, 0, t / 2))
    m -= torus_z(motor_pulley_pitch_d / 2 + belt_d / 2 - 0.2, belt_d / 2 + 0.1, (0, 0, t / 2))
    m -= cyl(motor_bore / 2 + 0.1, 20, "z", (0, 0, 0))
    return m

# ----------------------------------------------------------------- wheels
def wheel_hub():
    w = wheel_w
    r = hub_d / 2
    m = ring(r - 1.2, r, w, "z", (0, 0, w / 2))
    m += cyl(r + 0.6, 0.8, "z", (0, 0, 0.4)) + cyl(r + 0.6, 0.8, "z", (0, 0, w - 0.4))
    m += cyl(r - 1.0, 1.0, "z", (0, 0, w - 0.5))           # outer face disc
    m += cyl(3.5, w, "z", (0, 0, w / 2))                    # centre boss
    for i in range(6):
        a = i * math.pi / 3
        m -= cyl(2.3, 5, "z", (7.6 * math.cos(a), 7.6 * math.sin(a), w - 1))
    bore = cyl(dshaft / 2 + 0.05, 30, "z", (0, 0, 0)) - box(dflat - dshaft / 2, 5, -5, 5, -20, 20)
    m -= bore
    return m

def tyre():
    w = wheel_w - 1.6
    r_in = hub_d / 2
    base = wheel_d / 2 - 1.5
    m = ring(r_in, base, w, "z", (0, 0, w / 2))
    n = 18
    for i in range(n):
        a = 360.0 * i / n
        off = 1.7 if i % 2 else -1.7
        blk = box(-2.1, 2.1, base - 0.3, wheel_d / 2, w / 2 + off - 2.0, w / 2 + off + 2.0)
        m += blk.rotate((0, 0, a))
    return m

# ----------------------------------------------------------------- styling bits
def roof_rack():
    m = None
    for s in (-1, 1):
        r = box(s * 32 - 0.7, s * 32 + 0.7, -45, -7, 0, 1.2)
        m = r if m is None else m + r
    for y in (-41, -33, -25, -17, -11):
        m += box(-31.3, 31.3, y - 0.6, y + 0.6, 0, 1.0)
    for x, y in COLS_CAB:
        m += cyl(2.8, 1.2, "z", (x, y, 0.6))
        m -= countersink(x, y, 1.2, 1.2)
    return m.translate((0, 0, 0))

def spare_wheel():
    """Press-fit plug for the rear power-switch hole, styled as the rear-door spare."""
    m = ring(8.6, 11.0, 4.4, "z", (0, 0, 2.2))
    for i in range(14):
        a = 360.0 * i / 14
        m += box(-1.4, 1.4, 10.6, 11.6, 0.4, 4.0).rotate((0, 0, a))
    m += cyl(8.6, 1.2, "z", (0, 0, 3.8)) + torus_z(8.6, 0.6, (0, 0, 4.0))
    m = m.rotate((180, 0, 0)).translate((0, 0, 4.6))      # cover face down on the bed
    m += ring(spare_hole / 2 - 1.4, spare_hole / 2 - 0.15, 4.0, "z", (0, 0, 4.6 + 2.0))
    m += torus_z(spare_hole / 2 - 0.1, 0.35, (0, 0, 4.6 + 3.6))   # snap bump
    return m

def bullbar_hoop():
    """One per fork, printed lying flat. Local XY = bot YZ on the fork face."""
    r = 1.6
    pts = [(27.0, 24.0), (31.0, 30.0), (39.0, 30.0), (44.5, 25.5), (47.5, 17.0), (46.0, 9.5), (42.5, 8.0)]
    m = tube_path([(y, z, r) for y, z in pts], r)
    for (y, z) in ((27.0, 24.0), (42.5, 8.0)):
        m += cyl(3.2, 2.0, "z", (y, z, 1.0))
        m -= cyl(screw_clear / 2, 10, "z", (y, z, 0)) + cyl(0.1, 1.2, "z", (y, z, 2.6), r2=2.1)
    return m.translate((-27.0, -9.0, 0))

def lock_pin():
    L = fork_t + (fork_in - core_x1) + 4.0
    m = cyl(1.5, L, "z", (0, 0, L / 2))
    m += box(-6, 6, -1.0, 1.0, L, L + 10)
    m -= cyl(2.5, 4, "y", (0, 0, L + 6))
    return m.rotate((90, 0, 0)).translate((0, 0, 1.0))

# ----------------------------------------------------------------- export
PARTS = [
    # name, builder, material, density g/cc, approx fill fraction at the spec'd settings
    ("chassis", chassis, "TPU 95A", 1.21, 0.9),
    ("lid_cab", lid_cab, "TPU 95A or PETG", 1.24, 1.0),
    ("lid_bonnet", lid_bonnet, "TPU 95A or PETG", 1.24, 1.0),
    ("drum_core", drum_core, "PA-CF or PETG", 1.20, 1.0),
    ("motor_pulley", motor_pulley, "PETG or PA-CF", 1.27, 1.0),
    ("wheel_hub_x2", wheel_hub, "PETG", 1.27, 1.0),
    ("tyre_x2", tyre, "TPU 95A", 1.21, 1.0),
    ("roof_rack", roof_rack, "PETG", 1.27, 1.0),
    ("spare_wheel", spare_wheel, "PETG", 1.27, 1.0),
    ("bullbar_hoop_x2", bullbar_hoop, "PETG", 1.27, 1.0),
    ("weapon_lock_pin", lock_pin, "PETG (orange)", 1.27, 1.0),
]

def _xf(m, rows, t):
    r = [list(rows[0]) + [t[0]], list(rows[1]) + [t[1]], list(rows[2]) + [t[2]]]
    return m.transform(r)

def assemble(with_bought=True):
    """All parts placed in the bot frame: list of (name, Manifold, hex colour)."""
    A = []
    A.append(("chassis", chassis(), "#2f5a3f"))
    A.append(("lid_cab", lid_cab().translate((0, 0, top_frame_cab)), "#2f5a3f"))
    A.append(("lid_bonnet", lid_bonnet().translate((0, 0, top_frame_bonnet)), "#2f5a3f"))
    A.append(("roof_rack", roof_rack().translate((0, 0, cab_top)), "#1b1d1c"))
    rot_x_axis = ((0, 0, 1), (1, 0, 0), (0, 1, 0))          # local Z -> bot X, local Y -> bot Z
    A.append(("drum_core", _xf(drum_core(), rot_x_axis, (pulley_x0, drum_y, drum_z)), "#3a3d40"))
    A.append(("motor_pulley", _xf(motor_pulley(), rot_x_axis, (pulley_x0, wmotor_y, drum_z)), "#9aa0a6"))
    wheel_rot = ((0, 0, 1), (0, 1, 0), (-1, 0, 0))
    for s in (-1, 1):
        hub = _xf(wheel_hub(), wheel_rot, (wheel_x0, wheel_y, axle_z))
        ty = _xf(tyre(), wheel_rot, (wheel_x0 + 0.8, wheel_y, axle_z))
        if s < 0:
            hub, ty = hub.mirror((1, 0, 0)), ty.mirror((1, 0, 0))
        A += [("wheel_hub", hub, "#b9bdb6"), ("tyre", ty, "#262726")]
    A.append(("spare_wheel", _xf(spare_wheel(), ((-1, 0, 0), (0, 0, 1), (0, 1, 0)),
                                 (spare_x, rear_y - 4.6, spare_z)), "#2f5a3f"))
    for s in (-1, 1):
        hp = _xf(bullbar_hoop(), ((0, 0, 1), (1, 0, 0), (0, 1, 0)), (fork_in + fork_t, 27.0, 9.0))
        A.append(("bullbar_hoop", hp if s > 0 else hp.mirror((1, 0, 0)), "#1b1d1c"))
    if with_bought:
        r = core_d / 2
        for sz in (-1, 1):
            A.append(("tooth (steel)", box(core_x0, core_x1, -tooth_w / 2, tooth_w / 2, -2, 2)
                      .translate((0, drum_y, drum_z + sz * r)), "#c9ccd0"))
        A.append(("shaft (steel)", cyl(shaft_d / 2, 2 * (fork_in + fork_t), "x", (0, drum_y, drum_z)), "#c9ccd0"))
        A.append(("1806 motor", cyl(wmotor_d / 2, wmotor_len, "x", (wplate_x0 - wmotor_len / 2, wmotor_y, drum_z)), "#8a6d3b"))
        for s in (-1, 1):
            A.append(("N20", box(min(s * 11, s * 35), max(s * 11, s * 35), wheel_y - 6, wheel_y + 6,
                                 axle_z - 5, axle_z + 5), "#b08d57"))
        A.append(("2S LiPo", box(-26, 26, -22, -5, z0, z0 + 13), "#3d6fb6"))
        A.append(("Malenki Nano", box(-15, 15, -22, -2, z0 + 13.2, z0 + 19.2), "#7a2f8f"))
        A.append(("weapon ESC", box(22, 44, 5, 18, z0, z0 + 5), "#2e8b57"))
        # round belt between the pulleys
        a = Manifold.batch_hull([cyl(motor_pulley_pitch_d / 2 + 1, 2, "x", (-13, wmotor_y, drum_z)),
                                 cyl(drum_pulley_pitch_d / 2 + 1, 2, "x", (-13, drum_y, drum_z))])
        b = Manifold.batch_hull([cyl(motor_pulley_pitch_d / 2 - 1, 3, "x", (-13, wmotor_y, drum_z)),
                                 cyl(drum_pulley_pitch_d / 2 - 1, 3, "x", (-13, drum_y, drum_z))])
        A.append(("belt", a - b, "#ef7a1f"))
    return A

def to_trimesh(m):
    mesh = m.to_mesh()
    return trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts), process=True)

def main():
    os.makedirs(STL_DIR, exist_ok=True)
    os.makedirs(PREV_DIR, exist_ok=True)
    rows = []
    for name, fn, matl, dens, fill in PARTS:
        m = fn()
        tm = to_trimesh(m)
        tm.apply_translation((0, 0, -tm.bounds[0][2]))      # sit on the bed
        assert tm.is_watertight, name
        path = os.path.join(STL_DIR, f"{name}.stl")
        tm.export(path)
        g = vol(m) / 1000.0 * dens * fill
        qty = 2 if name.endswith("_x2") else 1
        ext = tm.bounds[1] - tm.bounds[0]
        rows.append((name, matl, qty, g * qty, ext))
        print(f"{name:18s} {matl:16s} x{qty}  {g*qty:6.1f} g   {ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f} mm")
    print(f"{'printed total':18s} {'':16s}      {sum(r[3] for r in rows):6.1f} g")
    # reference assembly (not for printing): one STL for GitHub's viewer, one GLB with colours
    ref = os.path.join(STL_DIR, "reference")
    os.makedirs(ref, exist_ok=True)
    scene = trimesh.Scene()
    allm = []
    for i, (n, m, c) in enumerate(assemble()):
        t = to_trimesh(m)
        t.visual.face_colors = trimesh.visual.color.hex_to_rgba(c)
        scene.add_geometry(t, node_name=f"{i:02d}_{n}")
        allm.append(t)
    trimesh.util.concatenate(allm).export(os.path.join(ref, "assembly_reference.stl"))
    scene.export(os.path.join(ref, "assembly_reference.glb"))
    return rows

if __name__ == "__main__":
    main()

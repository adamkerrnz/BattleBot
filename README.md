# BattleBot — Seventy8

A 150 g antweight combat robot: a 2WD vertical drum spinner styled as a 1993 J78 Land Cruiser Prado.

| | |
| --- | --- |
| Class | 150 g antweight (SPARC-based NZ rules) |
| Weapon | Printed drum with 2 hardened steel teeth, internal belt from an 1806 outrunner, ~2.2 J at ~18k rpm |
| Drive | 2x N20 600 rpm gearmotors, 35 mm TPU mud-terrain wheels, ~1.35 m/s |
| Electronics | Malenki Nano, BLHeli_S/AM32 weapon ESC (bidirectional), 2S 300 mAh LiPo |
| Size | 100 × 98 × 30 mm, invertible |
| Estimated mass | ~146 g (about 4 g margin) |

## Repo layout

- [`docs/design-spec.md`](docs/design-spec.md): full design spec (rules, styling, layout, weapon, electronics, printing, build and test)
- [`stl/`](stl): printable parts in print orientation, plus `stl/reference/` (the full assembly for fit checks)
- [`cad/generate.py`](cad/generate.py): parametric generator for every STL (`pip install manifold3d trimesh numpy`, then `python3 cad/generate.py`)
- [`cad/previews/`](cad/previews): rendered previews of the parts and assembly
- [`render/index.html`](render/index.html): interactive three.js 3D concept render (open in a browser; loads three.js from a CDN)
- [`bom/weight-budget.csv`](bom/weight-budget.csv): weight budget; fill in `actual_g` as parts arrive

## Status

Design stage, with printable STLs. All masses, speeds and energy figures are estimates. Confirm current class rules with [Combat Robotics NZ](https://combatrobotics.co.nz/) before ordering parts.

![Seventy8 assembly](cad/previews/assembly.png)

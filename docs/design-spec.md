# Seventy8 — Design Spec

150 g antweight vertical drum spinner, styled as a 1993 J78 Land Cruiser Prado (5-door).

Live working copy: https://claude.ai/artifact/Y7t2adsPFZUcKBeJboWimG

## Concept and rules

**Seventy8** is a 2WD vertical drum spinner styled as a 1993 J78 Land Cruiser Prado. It comes to about 146 g, leaving about 4 g of margin under the 150 g limit (see the weight budget for the range). It runs either way up: the wheels stand proud of both lids, and the weapon ESC is bidirectional, so drum direction is flipped from the transmitter after being inverted.

Why a drum: it is compact, hard to get under, and survives better than a horizontal bar at this size. The chassis is printed in TPU so it absorbs hits instead of cracking.

Rules assumptions (check the event pack before printing):

- 150 g limit, the NZ/AU/UK antweight class. NZ events use [SPARC rules with local modifications](https://cdn.shopify.com/s/files/1/0651/4383/2807/files/SPARC_Robot_Construction_Specifications_v1.3.pdf); in SPARC, 150 g is the wheeled limit for this class.
- Some organisers cap size to fit the arena pit, for example [150 × 150 mm in Adelaide](https://docs.google.com/document/d/1rglor9jc-WcKoForwa4ngCy7GGIzPJK_/export?format=pdf). Seventy8 is 100 × 98 mm, so it clears that and the old UK 4-inch cube.
- Spinners need a radio failsafe that stops the weapon and drive on signal loss, a weapon lock for transport, and a power switch or removable link reachable without touching the drum.
- Some events run non-destructive (no active weapon) classes only. If so, swap the drum for the printed wedge in the last section.
- Open question: confirm the current class rules with [Combat Robotics NZ](https://combatrobotics.co.nz/) before ordering parts.

## J78 Prado styling

The bot is a lowered, 30 mm-tall 1993 5-door J78 Prado. Each styling detail also does a job: the bullbar takes hits, the spare wheel covers the power switch, and the roof rack is a skid plate when the bot is inverted. The detailing adds 4 g and the bigger wheels add 1 g, bringing the total to 147 g.

| Prado feature | On the bot | Job it does |
| --- | --- | --- |
| Steel bullbar | The drum forks, styled as bullbar uprights, with a screw-on tube hoop on each | Takes the weapon recoil and front hits |
| Square nose, rectangular headlights | Flat bonnet with rectangular headlight insets and generic grille slots behind the drum | Styling only. No Toyota badge or wordmark |
| 5-door body | Door shut lines engraved into the side walls; the side and rear-door windows are cut right through | The open windows save about 1.5 g |
| Wheel flares | 1 mm raised arch lips moulded into the side walls | Keep opponents' edges off the tyres |
| Snorkel | Runs up the right front guard and A-pillar, below the wheel line | Its tip is a translucent TPU light pipe for the power LED |
| Roof rack | Low-profile printed rack on the top lid, rails 1.2 mm tall | Skid plate when inverted; the wheels still stand 1.3 mm above it |
| Rear-door spare wheel and ladder | A press-fit spare wheel plug in a 14 mm hole in the rear wall, ladder in relief beside it | Pull the spare off to reach the switch or removable link |
| Mud-terrain tyres | 35 mm TPU tyres with a chunky blocked tread, steel-wheel-style hubs | More grip, and 1 mm more clearance for inverted running |
| Two-tone paint | Upper body in green, lower body in black | Filament change at the seam line engraved at Z 14.6 mm |
| Bumper vents | Slots in the front face beside the forks | Cooling for the weapon ESC, and they save weight |
| Number plate | Rear plate reading SEVENTY8 | Name tag for the judges' table |

Printing the look:

- Print the chassis upright and use a pause-at-layer filament change for the two-tone line, green over black. That avoids paint, which cracks on flexing TPU.
- Print the roof rack and spare wheel in PETG so they keep crisp edges, and screw them on with M2 screws so they're replaceable after a fight.
- Keep the engraved lines at least 0.6 mm wide so they show up at a 0.4 mm nozzle.
- Keep all detailing inside the 30 mm height. Anything that sticks up above the wheels stops the bot driving inverted.

## Layout and dimensions

The drum sits across the front between two TPU forks and sticks out 3.5 mm past their noses, so it hits first. The chassis is a TPU tub with a 1 mm floor printed in; only the cab and bonnet lids screw on. The battery sits low and forward so the centre of mass is just behind the drum axle. That stops the bot wheelieing when the drum spins up.

| Dimension | Value | Note |
| --- | --- | --- |
| Footprint | 100 × 98 mm (99.5 mm to the drum tips) | Clears a 150 × 150 mm pit limit |
| Chassis height | 30 mm (cab), 27 mm (bonnet) | Wheels stand 2.5 mm proud of the cab lid and floor so it drives inverted |
| Drum width | 28 mm core + 4 mm integrated pulley | 2 mm clearance to the right fork, 4 mm to the left |
| Drum tip diameter | 26 mm | Bite height about 3 mm off the floor |
| Wheel diameter | 35 mm | Rear corners, inboard of the side walls |
| Wall thickness | 2 mm walls, 1 mm floor and lids, 5 mm forks | Forks take the recoil, so they get the extra material |

Layout, front to back:

1. Drum and forks, with the drum axle 9.5 mm behind the fork noses.
2. Weapon motor inside the left front guard, shaft pointing inboard. The belt runs through a slot in the front bulkhead to the pulley on the drum's left end.
3. Weapon ESC in the right front guard, behind the bumper vents.
4. Battery across the middle with the receiver on top, and drive motors facing outward at the rear.
5. Switch and LED behind the spare wheel on the rear wall.

## Weapon

The drum stores about 2.2 J at 18,000 rpm from an 18 g assembly. That is solid for an ant, and enough to throw lighter wedges and chew printed armour.

An all-steel drum this size weighs over 60 g, which the budget can't carry. So the drum is a printed core with two steel teeth, which keeps the mass at the rim where it stores energy.

| Part | Spec | Mass |
| --- | --- | --- |
| Drum core | 22 mm OD × 28 mm, PA-CF or PETG, 100% infill, four axial lightening holes | 9.8 g |
| Teeth × 2 | 3 × 4 × 28 mm gauge plate or tool steel, hardened, 180° apart, 2 mm proud | 5.3 g |
| Shaft | 3 mm hardened steel, 48 mm, dead axle fixed in the forks | 2.7 g |
| Bearings × 2 | MR63 (3 × 6 × 2.5 mm), pressed into the core | 0.6 g |
| Drum pulley | 10 mm pitch, round-belt groove, printed into the core's left end | — |

Drive train:

- Motor: 1806 2300 KV outrunner. On 2S that is about 17,000 rpm no-load.
- Belt: 2 mm round polyurethane belt, 12 mm motor pulley to 10 mm drum pulley (1.2:1 overdrive), 28.5 mm centres. That gives about 20,000 rpm no-load and 17,000–18,000 in practice. The pitch length is about 92 mm: cut about 85 mm of cord and weld it for preload.
- The motor mounts on an internal plate with 4 × M2 on a 12 mm square. Check your motor's pattern and set `wmotor_hole_sq` in `cad/generate.py`.
- A round belt slips on big hits, which protects the motor bearings. Keep a spare belt in the pit kit.

Tooth retention matters most here: a loose tooth at 18,000 rpm is a projectile. Each tooth sits 2 mm deep in a slot in the core. Drill and countersink it for two M2 screws into heat-set inserts, and use threadlocker. Spin-test inside a closed box before the first fight.

Weapon lock: a printed pin that goes through the right fork into a hole in the drum's end face. Print it in orange so it's obvious, and remove it before fights.

## Drivetrain and electronics

Two 600 rpm N20 gearmotors on 2S give about 1.35 m/s on 35 mm wheels. That is quick enough to line up hits and still controllable for a first bot. Everything runs from one 2S pack.

| Item | Pick | Why |
| --- | --- | --- |
| Drive motors × 2 | N20, 6 V 600 rpm, metal gearbox | Cheap, easy to replace, about 740 rpm on 2S |
| Wheels × 2 | 35 mm, TPU 95A mud-terrain tyre stretched onto a PETG hub, 3 mm D-bore | Print spares, they wear fast |
| Receiver + drive ESC | Malenki Nano (or similar combo board) | Receiver, two brushed ESCs and mixing on one 3 g board, with failsafe |
| Weapon ESC | 12–20 A BLHeli_S or AM32 ESC | Set bidirectional so the drum can reverse when inverted |
| Battery | 2S 300 mAh LiPo, 45C+ | About 19 g, comfortably lasts a 3-minute fight |
| Power | Mini power switch or removable link + LED | Reach it through the rear wall without going near the drum |
| Transmitter | FlySky FS-i6 or any AFHDS 2A radio | Matches the Malenki's protocol |

Wiring notes:

- Battery to switch, then split to the Malenki and the weapon ESC. Use 22 AWG silicone wire for power and 26 AWG for signal.
- Put the weapon on a switch channel for direction and the throttle stick for speed.
- Set and test failsafe before every event: turn the transmitter off and check that the drum and drive stop.
- Add a capacitor at each N20's terminals to cut radio noise.

A custom single PCB (ESP32-C3 or nRF receiver plus two DRV8833-class H-bridges) would also fit this layout. Off-the-shelf is the safer first build.

## Weight budget

The estimate is about 146 g, leaving about 4 g of margin. Printed masses come from the CAD volumes in `cad/generate.py`; the chassis assumes about 90% effective fill. If your slicer prints the 2 mm walls fully solid, the chassis is closer to 34 g and the margin drops to about 1 g. Weigh a PLA test print of the chassis first: PLA is almost the same density as TPU, so it's a good check. Track actual weights in [`bom/weight-budget.csv`](../bom/weight-budget.csv). If over, drop the Prado details first (roof rack, spare wheel and hoops save 3.4 g), then cut extra floor pockets. Never cut the drum.

| Item | Estimate (g) |
| --- | --- |
| Chassis tub (TPU, floor included) | 31.0 |
| Cab and bonnet lids | 6.3 |
| Drum assembly (core 9.8, teeth 5.3, shaft 2.7, bearings 0.6) | 18.4 |
| Motor pulley and belt | 1.1 |
| Weapon motor, 1806 | 18 |
| Drive motors, N20 × 2 | 20 |
| Wheels × 2 (hubs 4.6, tyres 6.0) | 10.6 |
| Malenki Nano | 3 |
| Weapon ESC | 4 |
| 2S 300 mAh LiPo | 19 |
| Switch, LED and wiring | 5 |
| Fasteners and heat-set inserts | 6 |
| Prado details (roof rack 0.7, spare wheel 1.6, bullbar hoops 1.1) | 3.4 |
| **Total** | **145.8** |

The weapon lock pin (0.4 g) comes off before a fight, so it isn't counted.

Rough parts cost is NZ$150–220, depending on where the receiver and motors come from. [CRNZ](https://combatrobotics.co.nz/) stocks ant parts locally.

## Printing, build and testing

All printable parts are in [`stl/`](../stl), generated by [`cad/generate.py`](../cad/generate.py) and exported in print orientation. Change the parameters at the top of the script to match the parts you buy, then re-run it.

| STL | Qty | Material | Settings |
| --- | --- | --- | --- |
| `chassis.stl` | 1 | TPU 95A | Upright, 5 walls, 1 mm solid floor, 25–40 mm/s, dry filament. Pause at Z 14.6 mm to change from black to green |
| `lid_cab.stl` | 1 | TPU 95A or PETG | Flat, 100% |
| `lid_bonnet.stl` | 1 | TPU 95A or PETG | Flat, bulge up, 100% |
| `drum_core.stl` | 1 | PA-CF (hardened nozzle) or PETG | Pulley end down, 100%, 0.12–0.16 mm layers for round bearing seats |
| `motor_pulley.stl` | 1 | PETG or PA-CF | Flat, 100% |
| `wheel_hub_x2.stl` | 2 | PETG | Outer face up, 100% |
| `tyre_x2.stl` | 2 | TPU 95A | Flat, then stretch onto the hub between its lips |
| `roof_rack.stl` | 1 | PETG | Flat. It shares the cab lid's four screws |
| `spare_wheel.stl` | 1 | PETG (green) | Cover face down. Snap-fits in the rear power hole |
| `bullbar_hoop_x2.stl` | 2 | PETG (black) | Flat on the mounting pads. Print one mirrored for the left fork |
| `weapon_lock_pin.stl` | 1 | PETG (orange) | Flat |

`stl/reference/assembly_reference.stl` is the full bot with stand-ins for the bought parts. It's for checking fit, not printing, and GitHub shows it in its 3D viewer.

Hardware: 16 M2 heat-set inserts (8 for the lids, 4 for the bullbar hoops, 4 for the teeth), countersunk M2 screws (4 × 8 mm for the cab lid and rack, 8 × 6 mm for the bonnet lid and hoops, 4 × 6 mm for the teeth), 4 × M2 for the weapon motor, and 4 × M1.6 × 4 for the N20s.

Build order:

1. Print a test chassis in PLA to check fit and weight, then reprint in TPU.
2. Fit the drive motors, wheels and Malenki. Bind the radio and check direction, mixing and failsafe.
3. Fit the drum, belt and weapon ESC. Spin-test at low throttle inside a closed box, then at full throttle.
4. Weigh it, then trim to under 150 g with at least 2 g spare for repairs on the day.
5. Drive practice: 20 minutes on a flat surface, including driving inverted and reversing the drum.

Pit kit: spare belt, spare tyres, two spare teeth, spare N20, charged spare battery, M2 driver, threadlocker, and a scale.

Non-destructive class fallback: replace the drum with a printed PETG wedge on the same fork mounts. Drop the weapon motor and ESC, which saves about 40 g to spend on thicker armour.

## Sources

- [SPARC Robot Construction Specifications v1.3 (NZ notes)](https://cdn.shopify.com/s/files/1/0651/4383/2807/files/SPARC_Robot_Construction_Specifications_v1.3.pdf)
- [SPARC rules as modified for an Australian 150 g event](https://docs.google.com/document/d/1rglor9jc-WcKoForwa4ngCy7GGIzPJK_/export?format=pdf)
- [Combat Robotics NZ](https://combatrobotics.co.nz/)
- Prado references: [square-nose LJ/KZJ78 discussion (IH8MUD)](https://forum.ih8mud.com/threads/square-nose-round-headlights-on-a-kzj-lj78.1145480) · [1993 KZJ78 in Everest Green over black (Japanese Classics)](https://www.japaneseclassics.com/vehicle/1993-land-cruiser-kzj78-5-speed/) · [1993 Prado EX Wide KZJ78 with rear door ladder (IH8MUD)](https://forum.ih8mud.com/threads/socal-93-toyota-landcruizer-prado-ex-wide-kzj78.1364347/)

Masses, speeds and energy are design estimates, not measured values.

# Seventy8 — Design Spec

150 g antweight vertical drum spinner, styled as a 1993 J78 Land Cruiser Prado (5-door).

Live working copy: https://claude.ai/artifact/Y7t2adsPFZUcKBeJboWimG

## Concept and rules

**Seventy8** is a 2WD vertical drum spinner styled as a 1993 J78 Land Cruiser Prado. It comes to 147 g, leaving 3 g of margin under the 150 g limit. It runs either way up: the wheels stand proud of both lids, and the weapon ESC is bidirectional, so drum direction is flipped from the transmitter after being inverted.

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
| Steel bullbar | The drum forks, styled as bullbar uprights with a tube hoop at each end | Takes the weapon recoil and front hits |
| Square nose, rectangular headlights | Flat bonnet with rectangular headlight insets and generic grille slots behind the drum | Styling only. No Toyota badge or wordmark |
| 5-door body | Door, pillar and window shut lines engraved 0.6 mm into the side walls | Styling only, adds no weight |
| Wheel flares | 1 mm raised arch lips moulded into the side walls | Keep opponents' edges off the tyres |
| Snorkel | Runs up the right front guard and A-pillar, below the wheel line | Its tip is a translucent TPU light pipe for the power LED |
| Roof rack | Low-profile printed rack on the top lid, rails 1.2 mm tall | Skid plate when inverted; the wheels still stand 1.3 mm above it |
| Rear-door spare wheel and ladder | A printed spare wheel cover on the rear wall, ladder in relief beside it | Pull the spare off to reach the switch or removable link |
| Mud-terrain tyres | 35 mm TPU tyres with a chunky blocked tread, steel-wheel-style hubs | More grip, and 1 mm more clearance for inverted running |
| Two-tone paint | Upper body in green, lower body and bar in black | See the printing notes below |
| Number plate | Rear plate reading SEVENTY8 | Name tag for the judges' table |

Printing the look:

- Print the chassis upright and use a pause-at-layer filament change for the two-tone line, green over black. That avoids paint, which cracks on flexing TPU.
- Print the roof rack and spare wheel in PETG so they keep crisp edges, and screw them on with M2 screws so they're replaceable after a fight.
- Keep the engraved lines at least 0.6 mm wide so they show up at a 0.4 mm nozzle.
- Keep all detailing inside the 30 mm height. Anything that sticks up above the wheels stops the bot driving inverted.

## Layout and dimensions

The drum sits across the front between two TPU forks, with the electronics bay behind it and the wheels at the rear corners. The battery sits low and forward so the centre of mass is just behind the drum axle. That stops the bot wheelieing when the drum spins up.

| Dimension | Value | Note |
| --- | --- | --- |
| Footprint | 100 × 98 mm | Clears a 150 × 150 mm pit limit |
| Chassis height | 30 mm | Wheels stand 2.5 mm proud of each lid so it drives inverted |
| Drum width | 34 mm | Keep 2 mm clearance to each fork |
| Drum tip diameter | 26 mm | Bite height about 3 mm off the floor |
| Wheel diameter | 35 mm | Rear corners, inboard of the side walls |
| Wall thickness | 4 mm sides, 6 mm forks | Forks take the recoil, so they get the extra material |

Layout, front to back:

1. Drum and forks, with the drum axle 15 mm from the front edge.
2. Weapon motor on the left, belt on the outside face of the left fork.
3. Battery across the middle, under the receiver and weapon ESC.
4. Drive motors facing outward at the rear, switch and LED on the rear wall.

## Weapon

The drum stores about 2.4 J at 18,000 rpm from an 18 g assembly. That is solid for an ant, and enough to throw lighter wedges and chew printed armour.

An all-steel drum this size weighs over 60 g, which the budget can't carry. So the drum is a printed core with two steel teeth, which keeps the mass at the rim where it stores energy.

| Part | Spec | Mass |
| --- | --- | --- |
| Drum core | 22 mm OD × 34 mm, PA-CF or PETG, 100% infill near the teeth | 8 g |
| Teeth × 2 | 3 × 4 × 34 mm gauge plate or tool steel, hardened, 180° apart, 2 mm proud | 6.4 g |
| Shaft | 3 mm hardened steel, 50 mm, dead axle fixed in the forks | 2.8 g |
| Bearings × 2 | MR63 (3 × 6 × 2.5 mm), pressed into the core | 0.6 g |
| Drum pulley | 10 mm, printed into the core's left end | — |

Drive train:

- Motor: 1806 2300 KV outrunner. On 2S that is about 17,000 rpm no-load.
- Belt: 2 mm round polyurethane belt, 12 mm motor pulley to 10 mm drum pulley (1.2:1 overdrive). That gives about 20,000 rpm no-load and 17,000–18,000 in practice.
- A round belt slips on big hits, which protects the motor bearings. Keep a spare belt in the pit kit.

Tooth retention matters most here: a loose tooth at 18,000 rpm is a projectile. Seat each tooth in a dovetail slot and hold it with two M2 screws into heat-set inserts, with threadlocker. Spin-test inside a closed box before the first fight.

Weapon lock: a printed pin that goes through the fork and a hole in the drum core. Make it bright orange so it's obvious.

## Drivetrain and electronics

Two 600 rpm N20 gearmotors on 2S give about 1.35 m/s on 35 mm wheels. That is quick enough to line up hits and still controllable for a first bot. Everything runs from one 2S pack.

| Item | Pick | Why |
| --- | --- | --- |
| Drive motors × 2 | N20, 6 V 600 rpm, metal gearbox | Cheap, easy to replace, about 740 rpm on 2S |
| Wheels × 2 | 35 mm, TPU 95A mud-terrain tyre on a PETG hub, D-shaft bore | Print spares, they wear fast |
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

The estimate comes to 147 g, leaving 3 g of margin. Weigh every part as it arrives and update [`bom/weight-budget.csv`](../bom/weight-budget.csv). If over, drop the Prado details first: the roof rack and spare wheel cover save 2.5 g. Then trim the chassis (thinner lids or lower infill). Never cut the drum.

| Item | Estimate (g) |
| --- | --- |
| Chassis, forks and lids (TPU) | 38 |
| Drum assembly (core, teeth, shaft, bearings) | 18 |
| Weapon motor, 1806 | 18 |
| Pulleys and belt | 3 |
| Drive motors, N20 × 2 | 20 |
| Wheels × 2, 35 mm mud-terrain | 9 |
| Malenki Nano | 3 |
| Weapon ESC | 4 |
| 2S 300 mAh LiPo | 19 |
| Switch, LED and wiring | 5 |
| Fasteners and heat-set inserts | 6 |
| Prado details (roof rack 1.5, spare wheel cover 1, bullbar hoops 1, snorkel 0.5) | 4 |
| **Total** | **147** |

Rough parts cost is NZ$150–220, depending on where the receiver and motors come from. [CRNZ](https://combatrobotics.co.nz/) stocks ant parts locally.

## Printing, build and testing

Print the chassis as one TPU unibody with screw-on lids. TPU flexes instead of shattering, and that is what keeps an ant alive.

| Part | Material | Settings |
| --- | --- | --- |
| Chassis and forks | TPU 95A | 4 walls, 40–50% gyroid, slow (25–40 mm/s), dry the filament first |
| Lids | TPU 95A, or PETG for a stiffer top | 1.6 mm thick, 100% infill |
| Drum core | PA-CF (hardened nozzle) or PETG | 100% infill, print with the axis vertical for round bores |
| Wheel hubs | PETG | Ream the D-bore to fit the motor shaft |
| Tyres | TPU 95A | Print separately and stretch on |

Build order:

1. Print a test chassis in PLA to check fit, then reprint in TPU.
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

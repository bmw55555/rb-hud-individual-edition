# RB HUD Individual Edition 0.1.2 — research / bench only
Prototype derived from bimmer-lab/apps HUD Widgets 0.15.10 (MIT and third-party notices preserved).
The original files and engine remain a basis for a desktop bench, not a verified BMW package.
No vehicle deployment, no real data, no production MGU catalogue. Do not install on a vehicle.
Personal signature RUSLAN BURNASHEV · INDIVIDUAL DESIGN; Orbitron and Michroma. Static preview is drawn separately from the geometry; not a screenshot of a running app.

Design: 8 transparent supplemental elements in the documented visible HUD area; no duplicate speed or opaque/exclusive layer. Lime #83E600, white gear and values, oil/coolant labels. Native speed, warnings, navigation and ACC must remain available; actual G05 geometry and coexistence have not been verified. This is intentionally OFF by default.
Validated: upstream schema, reserved stock-speed geometry, local build with the placeholder BENCH_STUB on Node 24.
Not validated: live HUD renderer (local socket blocked), Node 8 on MGU, physical iDrive selection, ACC/alerts/nav priority, hardware brightness. No .mgu, stub SDK or build artifacts included.
Original: https://github.com/bimmer-lab/apps
Requirements and compatibility: https://github.com/bimmer-lab/apps/blob/main/apps/idrive_hud_widgets/README.md
Special attention: https://github.com/robertnisipeanu/idrive-apps/issues/142

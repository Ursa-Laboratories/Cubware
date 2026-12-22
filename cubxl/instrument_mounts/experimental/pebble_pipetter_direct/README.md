# Pebble Pipetter Direct

![Direct mount on a simulated Cub XL V2 carriage](Mounted.png)

**Experimental · Cub XL V2 · Sartorius Picus 2 single-channel 5 mL.** The blue spine mounts to the carriage. Four rear screws draw the rounded white jaw against it. The jaw locates the pipette and supports the camera. The blue dot is an inlay. This replaces both original clamp halves, the camera cap and the [clip-on cover](../pebble_pipetter/).

[Four-part STEP](PebbleDirect.step) · [Fit assembly with hardware envelopes](FitReference.step) · [Exploded view](Exploded.png)

| Part | Preview | Files |
| --- | --- | --- |
| Spine and carriage saddle | ![Spine](Spine.png) | [STEP](Spine.step) · [STL](Spine.stl) |
| Front jaw and camera seat | ![Jaw](Jaw.png) | [STEP](Jaw.step) · [STL](Jaw.stl) |
| Camera bezel | ![Bezel](Bezel.png) | [STEP](Bezel.step) · [STL](Bezel.stl) |
| Inlay | ![Dot](Dot.png) | [STEP](Dot.step) · [STL](Dot.stl) |

## What changed

The printed envelope is 58 mm wide, compared with 75 mm for the clip-on shell. The upper face slopes back toward the controls. Two locating pins align the jaws. The screw heads sit behind the grip, so servicing the pipette requires taking the assembly off the carriage.

The pipette axis is unchanged. The camera center moves 3.5 mm forward, from Y −30 to −33.5, to clear the shaft with a full square board. **Recalibrate the camera offset before using vision.** Verify the camera board, lens, field of view, connector position and cable bend before printing. The port in the left side of the bezel is for the lead.

## Interface and hardware

Dimensions are in mm. Positive Y points toward the carriage and Z points up. For [the XL V2 Revision 1 clamp](../../../../CubXL%20V2/Instrument%20Mounts/), rotate the raw STL coordinates (a, b, c) to (c, −b, a). The rear channel is inferred from the back mesh. Verify it on the bare machine.

| Feature | Nominal geometry or proposed hardware |
| --- | --- |
| Rear saddle | X −20.5 to +15.5, 36 wide, floor Y 19, ends Y 29, internal R5 |
| Carriage hardware | Retain the four side attachment positions at Y 23.9 and Z −52.25 and −26.75. Ø5 bores with inward 7.1 across-flat pockets. Match actual hardware before use. |
| Jaw joint | Four M4 × 25 socket heads from behind. Four M4 inserts, nominal Ø5.6 × 8. Check the insert maker's pilot dimensions. |
| Grip pads | Eight 5 × 6 × 1 compliant pads, four per jaw including adhesive. Adjust thickness for actual fit. |
| Camera | Assumed 38.3 square × 1.5 board, 27.8 square hole pattern, lens barrel Ø20. Four M3 × 10 low heads and inserts with nominal Ø4.1 × 5.6 envelope. |
| Inlay | Ø11.48, 1.02 thick. Allow 0.18 for bonding film in the recess. |

## Trial assembly

1. Fit-check the bare saddle against the machine. Verify nut capture and fastener access. Check the proposed inserts and the printed seats on a coupon.
2. Use the fit assembly to locate the pads on the opposed sloping faces. The four X/Z centers on each jaw are (−8.5, 1.5), (−12, 13.5), (7.2, 1.5) and (8.1, 13). Keep the display and moving shaft clear.
3. With the assembly off the machine, seat the pipette between the pads. Engage the two locating pins and close the jaws evenly from behind. Reject any fit that binds the shaft or loads the controls. Bench-check rotation and axial slip under pickup and ejection loads with the pipette supported.
4. Install the board and lower bezel from underneath. Route the lead, check camera and shaft clearance, and fit the assembly onto the carriage. Verify travel, tip position, optics and load response before operation.

## Rebuild and verification

With FreeCAD 1.0.2 Python, run [build.py](build.py) and [fit.py](fit.py). Both accept an output directory. The first generates the four manufactured parts. The second adds unthreaded fastener and insert envelopes, uncompressed pads, board and lens for fit review. The pipette and machine are excluded from the distributed STEP files.

For the optional body check, pass a mesh directory to fit.py using `--meshes`. Run the following from this folder with Blender 5.1 and a millimetre binary STL tessellated from the native Picus 2 5 mL STEP. The script aligns it as (−Y, −Z, X).

```sh
blender --background --factory-startup --python-exit-code 1 --python check_body.py -- /path/to/picus.stl /path/to/meshes
```

The rigid parts cleared the local 5 mL body mesh at rest. The jaw, spine and bezel each cleared it at twelve additional approach positions. The eight free pads overlap the housing as intended. Compression, retention force, durability, printed fit, moving clearances and other pipette sizes remain unverified. The illustrations use a representative gantry, camera and tip.

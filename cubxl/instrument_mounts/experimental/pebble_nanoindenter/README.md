# Pebble Nanoindenter

![Pebble on a simulated Cub XL carriage](Mounted.png)

**Concept 02 · Cub XL only.** The white shell encloses the Vernier Go Direct force sensor. Two blue covers hide the six mounting screws. The left opening allows space for USB, and the small front dot marks a proposed power key.

## Files

[Open the five-part STEP assembly](PebbleNanoindenter.step) or use [build.py](build.py) with FreeCAD 1.0.2 Python. Supply an output directory to regenerate the geometry separately. Dimensions are in millimetres. The carriage, sensor and probe in the render are illustrative.

| Part | Preview | Geometry |
| --- | --- | --- |
| Rear carrier | ![Backplate](Backplate.png) | [STEP](Backplate.step) · [STL](Backplate.stl) |
| Front housing | ![Shell](Shell.png) | [STEP](Shell.step) · [STL](Shell.stl) |
| Left screw cover | ![Left cap](LeftCap.png) | [STEP](LeftCap.step) · [STL](LeftCap.stl) |
| Right screw cover | ![Right cap](RightCap.png) | [STEP](RightCap.step) · [STL](RightCap.stl) |
| Power key face | ![Dot](Dot.png) | [STEP](Dot.step) · [STL](Dot.stl) |

## Fit and assembly intent

The design uses the [ASMI Revision 4](../../asmi/) carriage interface. The envelope is 109 wide × 52.5 deep × 148 high. The probe axis is 22 forward of the mounting plane. The origin is the underside of the housing on the probe axis. Positive Y points toward the carriage and positive Z points up.

1. Check the mating face and six Ø4.2 holes at X ±50.25 and Z 112.8, 127.9 and 143.
2. Verify the sensor against the nominal 58 × 34 × 76.6 pocket. Check the force post through the Ø12 passage and confirm USB and power-key alignment.
3. Review the shell and screw covers in the assembled STEP before developing the retention features.

**Experimental geometry.** The shell joint, sensor restraint, button linkage, cable path and weight reduction still need engineering. The meshes are for shape review. Printing, fit, gantry travel and force response have not been tested.

The [Pebble pipetter](../pebble_pipetter/) adapts the same rounded face to the Cub XL V2 Sartorius clamp.

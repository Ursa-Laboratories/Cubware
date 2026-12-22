# Pebble Pipetter Direct

![Short direct mount with the camera inside the base](Mounted.png)

**Cub XL V2 · Sartorius Picus 2 single-channel 5 mL · Experimental.** The rounded white jaw and blue spine hold the pipette directly. They replace the previous clamp, camera cap and [clip-on cover](../pebble_pipetter/). This 61 mm version exposes the handle. The [90 mm enclosed version](../pebble_pipetter_enclosed/) hides it.

[Three-part STEP](PebbleDirect.step) · [Assembly with hardware](FitReference.step) · [Exploded view](Exploded.png)

| Part | Preview | Files |
| --- | --- | --- |
| Carriage spine | ![Spine](Spine.png) | [STEP](Spine.step) · [STL](Spine.stl) |
| Front jaw with internal camera seat | ![Jaw](Jaw.png) | [STEP](Jaw.step) · [STL](Jaw.stl) |
| Decorative inlay | ![Dot](Dot.png) | [STEP](Dot.step) · [STL](Dot.stl) |

## Geometry shared by both designs

All dimensions are in mm. X is lateral, +Y points toward the carriage and Z points up. The body is centered on the pipette axis. The rear saddle retains the offset of the [XL V2 Revision 1 mount](../../../../CubXL%20V2/Instrument%20Mounts/). In this frame its raw STL coordinates (a, b, c) map to (c, −b, a). The saddle dimensions come from the mount mesh. Check against the bare machine before manufacture.

- The vertical face has equal left and right radii. The dot sits 0.02 below the face. The base ends at Z −86.05 around the tip opening.
- The camera sits wholly inside the jaw. The nominal lens face is 2.3 above the base. All four camera screw heads are recessed. The camera center moved 3.5 forward to Y −33.5 for shaft clearance. **Recalibrate camera position and focus.**
- The assumed camera board is 38.3 square × 1.5 with a 27.8 square hole pattern and a Ø20 × 14 barrel. Check components, cable and lens against the actual module. The rear cable slot measures 8 × 4.4.
- The rear channel is 36 wide from X −20.5 to +15.5. Its floor is at Y 19 with R5 inside corners. Four side-entering Ø5 bores lie at Y 23.9 and Z −52.25 and −26.75. Their inner pockets are 7.1 across flats. Match the machine's fasteners and confirm driver access.

## Proposed hardware

| Location | Quantity and size |
| --- | --- |
| Grip | Four M4 × 25 socket screws and four M4 inserts, nominal Ø5.6 × 8 |
| Lower closure | Two M3 × 20 socket screws and two M3 inserts, nominal Ø4.1 × 5.6 |
| Camera | Four M3 × 20 low heads, two threaded bars 6.4 × 35 × 6 with M3 holes 27.8 apart |
| Pads | Eight compliant 5 × 6 × 1 pads including adhesive |
| Inlay | Ø11.48 × 1 with a 0.08 nominal bonding gap |

## Trial assembly

1. Fit-check the bare spine, fastener access and inserts. Verify printed pilot sizes and pad compression on test pieces before loading the instrument.
2. Install the camera **before** closing the jaw. With the board 3.8 above its seated height, slide it and the bars through the rear of the white jaw. Lower the board onto the four internal posts. Secure from underneath, keeping the lens behind the bottom surface. Check the cable exit beside the shaft.
3. Use the fit assembly to position the four pads on each jaw. Their X/Z centers are (−8.5, 1.5), (−12, 13.5), (7.2, 1.5) and (8.1, 13). Keep pads clear of the display and moving shaft.
4. With the pipette supported off the machine, engage the two alignment pins and close the jaws evenly from the rear. Check grip, rotation and axial slip under tip pickup and ejection loads. Verify the tip, ejector and controls move freely.
5. Attach the spine to the carriage. Confirm cable routing, full travel, load capacity and optical alignment before operating the gantry. Remove the assembly for service.

## Rebuild and checks

Use FreeCAD 1.0.2 Python for [build.py](build.py) and [fit.py](fit.py). Both default to the part folder and accept a separate output directory. The first exports the three parts. The second adds generic hardware, board, lens and uncompressed pad envelopes. Vendor CAD is excluded. Rendered gantry and tip geometry are illustrative.

To repeat the optional mesh checks, run fit.py with `--meshes /path/to/meshes`. From this folder, use Blender 5.1 with a millimetre binary STL tessellated from the native Picus 2 5 mL STEP. It maps into the assembly as (−Y, −Z, X).

```sh
blender --background --factory-startup --python-exit-code 1 --python check_body.py -- /path/to/picus.stl /path/to/meshes
```

Both designs passed rigid interference checks in CAD. The grip pads contact the illustrated housing in their free state. The jaws cleared the reference at rest and at twelve sampled positions per half. The board, bars and barrel cleared 61 entry and six lowering positions. A 216-ray check of a nominal 90° cone cleared the jaw opening. These geometric checks do not validate retention, printed fit, optics, cable routing, moving clearance or other pipette volumes.

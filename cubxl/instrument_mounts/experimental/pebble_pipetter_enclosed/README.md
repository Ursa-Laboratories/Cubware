# Pebble Pipetter Enclosed

![Enclosed Picus 2 on the Cub XL V2](Mounted.png)

**Experimental · Cub XL V2 · Picus 2 single-channel 5 mL.** The two structural halves meet around the complete pipette, including the finger hook, display, wheel and shaft. The front face is vertical. The blue dot and tip share the centerline. There is no exterior camera pod.

[Front](Front.png) · [Underside](Underside.png) · [Exploded view](Exploded.png) · [Three-part STEP](PebbleEnclosed.step) · [Fit assembly](FitReference.step)

| Part | Preview | Files |
| --- | --- | --- |
| Enclosed rear spine | ![Spine](Spine.png) | [STEP](Spine.step) · [STL](Spine.stl) |
| Enclosed front jaw | ![Jaw](Jaw.png) | [STEP](Jaw.step) · [STL](Jaw.stl) |
| Decorative inlay | ![Dot](Dot.png) | [STEP](Dot.step) · [STL](Dot.stl) |

## Fit and access

The housing is 90 wide × 86 deep × 197.55 high. The front is symmetric around the pipette axis. The rear saddle follows the original machine offset. The bottom recess places the lens 2.3 mm inside the housing. The camera axis sits 33.5 mm forward of the pipette, 3.5 mm farther forward than on the prior XL mount. Recalibrate vision and focus before use.

The pipette controls, display and charging connection are inside. Opening the housing requires removing the assembly from the carriage. Confirm the intended control, power and charging workflow before printing. The dot has no electrical function. The enclosure is not liquid-tight.

## Assembly and validation

Follow the [direct mount hardware list, assembly sequence and checks](../pebble_pipetter_direct/). Use the enclosed jaw and spine together. Add two M3 × 25 screws with two nominal Ø4.1 × 5.6 M3 inserts at the crown. Verify head and insert dimensions against actual hardware. Check clearance above the carriage, grip under tip loads and shaft travel inside the base.

[build.py](build.py) and [fit.py](fit.py) use the shared generator in the adjacent direct-mount folder. Run them with FreeCAD 1.0.2 Python. For the optional Blender check, supply the enclosed mesh directory and this part directory as the third argument after the separator.

```sh
blender --background --factory-startup --python-exit-code 1 --python ../pebble_pipetter_direct/check_body.py -- /path/to/picus.stl /path/to/enclosed-meshes .
```

The three solids and 35-solid fit assembly reopened successfully. The rigid surfaces cleared the local reference body, and the uncompressed pads met the grip. The camera, bars and lens passed the sampled insertion and aperture checks. Physical fit, load response, camera coverage and access still need bench validation.

# Pebble Pipetter

![Pebble cover on a Cub XL V2 pipetter](Mounted.png)

**Experimental cover for the Cub XL V2 Sartorius mount.** The rounded front shell covers the six screw recesses. The original clamp still supports the pipette. The camera looks through the open underside. The blue dot is a decorative inlay. The pipette retains its own controls.

[Open the two-part STEP](PebblePipetter.step) · [See the parts separated](Exploded.png) · [Compare the Pebble nanoindenter](../pebble_nanoindenter/)

| Part | Preview | Geometry |
| --- | --- | --- |
| Cover with integral side clips | ![Shell](Shell.png) | [STEP](Shell.step) · [STL](Shell.stl) |
| Blue inlay | ![Dot](Dot.png) | [STEP](Dot.step) · [STL](Dot.stl) |

## Hardware and fit

This cover fits around the geometry of the [Cub XL V2 instrument mounts](../../../../CubXL%20V2/Instrument%20Mounts/). It uses the Revision 1 front and back of the Sartorius mount and the Revision 0 camera cap. The renders use a single-channel Sartorius Picus 2 5 mL body. The tip, fasteners, camera lens and gantry in the illustrations are representative. Other volumes, multichannel heads and the compact Cub are unverified.

- The cover is 75 mm wide with a nominal 2.4 mm wall. Two integral tabs catch behind the existing outer ears. Four internal stops register on their front margins.
- The Ø11.48 mm inlay sits in a Ø11.98 mm blind recess with 0.17 mm nominal space for bonding film.
- The coordinate origin follows the existing clamp. For a raw mount point (a, b, c), the model uses (c, −b, a) in mm. The camera hole spacing is 27.8 mm. The cap pose assumes a 1.5 mm board stack below the projecting bosses.
- The existing clamp follows the 5 mL housing closely. The original clamp and pipette showed up to 0.34 mm of local overlap in a sampled surface comparison. Check their fit separately before fitting the cover.

## Trial assembly

1. Check the existing clamp and camera assembly first. Keep the camera cable clear of the tabs and verify access to the display, wheel and buttons.
2. With the pipette supported independently, align the open rear of the cover with the clamp ears. Spread the two tabs and slide the cover straight toward the carriage. Stop if it binds. Check engagement and release before bonding the inlay.
3. Check cable routing, lens field of view, tip clearance, retained grip and full carriage travel before powered use. For removal, spread the tabs and pull straight forward.

## Rebuild and checks

[build.py](build.py) uses FreeCAD 1.0.2 Python. It exports the shell, inlay and assembled STEP to the part directory by default. Pass a directory to generate a separate set. The assembly contains the new parts only.

Run [check.py](check.py) with Blender 5.1 from this directory. The default test reads the three existing Cubware meshes. An optional binary STL of the Picus 2 5 mL body in its native CAD frame can follow the argument separator.

```sh
blender --background --factory-startup --python-exit-code 1 --python check.py
```

Both meshes passed edge checks. The cover cleared the seated reference meshes, including the local pipette model. The release check found no surface intersections in 53 sampled positions with 1.8 mm of prescribed outward motion per tab. This checks available space only. Clip stiffness, durability, print tolerances, optics and physical fit still require testing.

For a complete replacement, see the [direct mount](../pebble_pipetter_direct/).

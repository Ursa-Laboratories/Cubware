# CUB pipetting station

[Download the complete two-plate slicer project](https://github.com/Ursa-Laboratories/Cubware/raw/refs/heads/main/cub/pipetting_station/CubPipettingStation.3mf) · [Download all 22 STLs (.zip)](https://github.com/Ursa-Laboratories/Cubware/raw/refs/heads/main/cub/pipetting_station/CubPipettingStationSTLs.zip) · [Illustrated build guide](https://www.ursalabs.ai/assets/docs/cub-pipetting-station.pdf)

For one Genmitsu 3018-PROVer V2 with an extended Z carriage, a single-channel Sartorius Picus 2 and the required four-slot modular deck. The project opens in Bambu Studio with 22 parts. Plate 1 contains all 13 deck dividers and pucks. Plate 2 contains nine labware, calibration and gantry parts. For another printer, select its profile, arrange the parts to fit its bed and preview each plate.

## Print inventory

The STL ZIP contains one file per printed piece. Unzip it, select all 22 STLs, and import them into your slicer as separate objects at 100% scale in millimeters. Files ending in `-01`, `-02`, etc. already include the required copies.

| STL filename(s) | Qty | Placement or use | Source mesh |
| --- | ---: | --- | --- |
| `DeckCorner14-01.stl`, `DeckCorner14-02.stl` | 2 | Rear left and front right (photo 18) | [CAD source](https://github.com/Ursa-Laboratories/Cubware/blob/0d9e2db638fa7eec6f5097e1e85c195a9205a3a8/cub/Labware/Cub%20-%20Deck%20Dividers/Cub%20-%20Deck%20Divider%20%28corner%201%2C%204%29_REV.%202.stl) |
| `DeckCorner23-01.stl`, `DeckCorner23-02.stl` | 2 | Rear right and front left (17) | [CAD source](https://github.com/Ursa-Laboratories/Cubware/blob/0d9e2db638fa7eec6f5097e1e85c195a9205a3a8/cub/Labware/Cub%20-%20Deck%20Dividers/Cub%20-%20Deck%20Divider%20%28corner%202%2C%203%29_REV.%202.stl) |
| `DeckEdgeX-01.stl`, `DeckEdgeX-02.stl` | 2 | Front and rear centers (20) | [CAD source](https://github.com/Ursa-Laboratories/Cubware/blob/0d9e2db638fa7eec6f5097e1e85c195a9205a3a8/cub/Labware/Cub%20-%20Deck%20Dividers/Cub%20-%20Deck%20Divider%20%28X%20edge%29_REV.%202.stl) |
| `DeckEdgeY-01.stl`, `DeckEdgeY-02.stl` | 2 | Left and right centers (21) | [CAD source](https://github.com/Ursa-Laboratories/Cubware/blob/0d9e2db638fa7eec6f5097e1e85c195a9205a3a8/cub/Labware/Cub%20-%20Deck%20Dividers/Cub%20-%20Deck%20Divider%20%28Y%20edge%29_REV.%202.stl) |
| `DeckCenter.stl` | 1 | Intersection of the four slots (19) | [CAD source](https://github.com/Ursa-Laboratories/Cubware/blob/0d9e2db638fa7eec6f5097e1e85c195a9205a3a8/cub/Labware/Cub%20-%20Deck%20Dividers/Cub%20-%20Deck%20Divider%20%28center%29_REV.%202.stl) |
| `DeckSupportPuck-01.stl`, `DeckSupportPuck-02.stl`, `DeckSupportPuck-03.stl`, `DeckSupportPuck-04.stl` | 4 | One support under each slot (22) | [CAD source](https://github.com/Ursa-Laboratories/Cubware/blob/0d9e2db638fa7eec6f5097e1e85c195a9205a3a8/cub/Labware/Cub%20-%20Deck%20Dividers/Cub%20-%20Deck%20Divider%20%28support%20puck%29_REV.%200.stl) |
| `TipTrayCarrier.stl` | 1 | Holds a removable populated tip insert | [CAD source](https://github.com/Ursa-Laboratories/Cubware/blob/0d9e2db638fa7eec6f5097e1e85c195a9205a3a8/cub/Labware/Cub%20-%20300uL%20Pipette%20Tip%20Rack/Cub%20-%20300uL%20Pipette%20Tip%20Rack_REV.%203.stl) |
| `TubeRackBase.stl` | 1 | Locates the tube rack in a slot | [CAD source](https://github.com/Ursa-Laboratories/Cubware/blob/0d9e2db638fa7eec6f5097e1e85c195a9205a3a8/cub/Labware/Cub%20-%20Tube%20Rack/Tube%20Rack%20Mounting%20Base_REV.%203.stl) |
| `TubeRack.stl` | 1 | Holds up to ten source tubes | [CAD source](https://github.com/Ursa-Laboratories/Cubware/blob/0d9e2db638fa7eec6f5097e1e85c195a9205a3a8/cub/Labware/Cub%20-%20Tube%20Rack/Tube%20Rack_REV.%200.stl) |
| `TipDiscardBin.stl` | 1 | Long waste bin, secured separately | [CAD source](https://github.com/Ursa-Laboratories/Cubware/blob/0d9e2db638fa7eec6f5097e1e85c195a9205a3a8/cub/Labware/Cub%20-%20Pipette%20Discard%20Bin/Pipette%20Tip%20Discard%20Bin_REV.%203.stl) |
| `CalibrationBlock.stl` | 1 | Removable reference for teaching the tool | [CAD source](https://github.com/Ursa-Laboratories/website/blob/506f3fffd4199b3d861f5bdb901d5b9351706402/assets/docs/cub-calibration-block.stl) |
| `XLimitSwitchRiser-01.stl`, `XLimitSwitchRiser-02.stl` | 2 | One per motor-side X-switch screw | [CAD source](https://github.com/Ursa-Laboratories/Cubware/blob/0d9e2db638fa7eec6f5097e1e85c195a9205a3a8/cub/Upgrades/Cub%20-%20X-Limit%20Switch%20Riser%20%28extended%20Z%29/Cub%20-%20X-Limit%20Switch%20Riser%20%28extended%20Z%29_REV.%200.stl) |
| `PipetteMountFront.stl` | 1 | Front half of the Picus 2 mount | [CAD source](https://github.com/Ursa-Laboratories/Cubware/blob/0d9e2db638fa7eec6f5097e1e85c195a9205a3a8/cub/Instrument%20Mounts/Cub%20Sartorius%20Pipette%20Mount/Cub%20-%20Sartorius%20Pipette%20Mount%20%28front%29_REV.%200.stl) |
| `PipetteMountBack.stl` | 1 | Back half of the Picus 2 mount | [CAD source](https://github.com/Ursa-Laboratories/Cubware/blob/0d9e2db638fa7eec6f5097e1e85c195a9205a3a8/cub/Instrument%20Mounts/Cub%20Sartorius%20Pipette%20Mount/Cub%20-%20Sartorius%20Pipette%20Mount%20%28back%29_REV.%200.stl) |

## Fit and assembly

- Confirm the metal bed has the matching M6 hole pattern for all 16 fasteners. Supply sixteen M6 × 10 mm flat-head socket screws and a 4 mm hex key. Face the front Y handwheel when matching corners to the guide photo.
- The slot footprint takes a skirted receiving plate directly. Seat the tip insert in its carrier and the source tubes in their rack and base. The 200 mm discard bin needs its own restraint within pipette reach. Check the full bed travel before teaching the disposal location.
- Supply the receiving plate, a matching populated tip insert, fresh tips, a source vial and water separately. The reference build uses a 5–120 µL Picus 2. Confirm insert fit and withdrawal clearance for your pipette.
- Plate 1 preserves the original H2S divider arrangement (0.4 mm nozzle, 0.20 mm layers, Bambu PLA Matte, 2 walls, 15% grid, 5 top and 3 bottom layers, supports off). Plate 2 enables supports on the front mount. Select material, support and strength settings appropriate for your machine, especially for the pipette mount. The two risers print with vertical holes and finish 16.5 mm high.

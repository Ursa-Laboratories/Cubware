"""Build the experimental five-part Cub XL Pebble nanoindenter. Millimetres."""

import argparse
import sys
from pathlib import Path

import FreeCAD as A
import MeshPart
import Part

V = A.Vector
Y = V(0, 1, 0)
M4X = 50.25
M4Z = (112.8, 127.9, 143.0)


def box(x1, x2, y1, y2, z1, z2):
    return Part.makeBox(x2 - x1, y2 - y1, z2 - z1, V(x1, y1, z1))


def cyl(r, z0, z1, x=0, y=0):
    return Part.makeCylinder(r, z1 - z0, V(x, y, z0))


def yc(r, y0, y1, x=0, z=0):
    return Part.makeCylinder(r, y1 - y0, V(x, y0, z), Y)


def fil(shape, radius, predicate):
    edges = [edge for edge in shape.Edges if predicate(edge.BoundBox)]
    assert edges, "No matching edges for R" + str(radius)
    shape = shape.makeFillet(radius, edges)
    assert shape.isValid(), "Fillet error " + str(radius)
    return shape


def yp(y):
    return lambda bounds: abs(bounds.YMin - y) < 0.0001 and abs(bounds.YMax - y) < 0.0001


def one(shape):
    shape = shape.removeSplitter()
    assert shape.isValid() and len(shape.Solids) == 1 and shape.Volume > 0, (
        shape.isValid(), len(shape.Solids), shape.Volume
    )
    return shape.Solids[0]


def mountface():
    return fil(box(-54.5, 54.5, 6.5, 22, 107.8, 148), 5, lambda b: b.YLength > 15)


def holepattern(shape):
    for x in (-M4X, M4X):
        for z in M4Z:
            shape = shape.cut(yc(2.1, 3, 25, x, z)).cut(yc(3.62, 4, 11, x, z))
    return shape


def cavity(shape):
    pocket = box(-29, 29, -17.05, 16.95, 3, 79.6)
    pocket = fil(pocket, 2.85, lambda b: b.ZLength > 76)
    pocket = fil(pocket, 1.3, lambda b: b.ZMax < 3.01 or b.ZMin > 79.59)
    plug = fil(box(-68, -26, -12.6, 0.6, 49.8, 70.7), 3.2, lambda b: b.XLength > 38)
    return shape.cut(pocket).cut(plug).cut(cyl(6, -5, 98)).removeSplitter()


def key(front, z=38.5):
    cap = yc(5.74, front + 0.04, front + 2.62, 0, z)
    cap = fil(cap, 0.48, yp(front + 0.04))
    ring = yc(2.63, front - 0.4, front + 0.265, 0, z).cut(
        yc(2.20, front - 0.5, front + 1, 0, z)
    )
    ring = ring.cut(box(-1.07, 1.07, front - 0.6, front + 1, z, z + 4))
    bar = box(-0.225, 0.225, front - 0.5, front + 0.265, z + 0.15, z + 3)
    for q in (0.15, 3):
        bar = bar.fuse(yc(0.225, front - 0.5, front + 0.265, 0, z + q))
    return one(cap.cut(ring).cut(bar))


def seat(shape, front, z=38.5):
    shape = shape.cut(yc(6.04, front - 4, front + 2.93, 0, z))
    return fil(
        shape,
        0.25,
        lambda b: b.ZMin > z - 7 and b.ZMax < z + 7 and b.YMax < front + 0.2 and b.XLength > 10,
    )


def round_xz(width, base, top, y0, y1, upper_radius, lower_radius):
    shape = box(-width / 2, width / 2, y0, y1, base, top)
    shape = fil(
        shape,
        upper_radius,
        lambda b: b.YLength > (y1 - y0) * 0.99 and b.ZMin > top - 0.1,
    )
    shape = fil(
        shape,
        lower_radius,
        lambda b: b.YLength > (y1 - y0) * 0.99 and b.ZMax < base + 0.1,
    )
    return shape


def pebble():
    """Return the components in their installed positions."""
    front = -30.5
    outer = round_xz(78, 0, 147, front, 21.35, 37, 14.5)
    outer = fil(outer, 13.75, yp(front))
    outer = fil(outer, 5.1, yp(21.35))
    face = outer.common(box(-62, 62, -40, 11.0, -1, 151))
    face = fil(face, 0.7, yp(11))
    back = outer.common(box(-62, 62, 11.35, 23, -1, 151))
    back = fil(back, 1.15, yp(11.35))
    web = fil(mountface(), 1.35, yp(6.5))
    web = fil(web, 0.5, yp(22))
    web = web.cut(outer.common(box(-62, 62, -40, 11.35, -1, 151)))
    back = holepattern(back.fuse(web).removeSplitter())
    back = back.fuse(round_xz(74, 2, 144, 11, 12, 35, 13)).removeSplitter()
    face = seat(cavity(face), front)
    tab = round_xz(109, 107.8, 148, 3.65, 6.30, 5, 5)
    tab = fil(tab, 1.2, yp(3.65)).cut(outer)
    left = tab.common(box(-57, -5, 0, 10, 100, 152))
    right = tab.common(box(5, 57, 0, 10, 100, 152))
    return {
        "Backplate": cavity(back),
        "Shell": face,
        "LeftCap": left,
        "RightCap": right,
        "Dot": key(front),
    }


def build(target):
    target = Path(target).expanduser().resolve()
    target.mkdir(parents=True, exist_ok=True)
    shapes = {name: one(shape) for name, shape in pebble().items()}
    doc = A.newDocument("PebbleNanoindenter")
    objects = []
    try:
        for name, shape in shapes.items():
            shape.exportStep(str(target / (name + ".step")))
            mesh = MeshPart.meshFromShape(
                Shape=shape, LinearDeflection=0.038, AngularDeflection=0.135, Relative=False
            )
            mesh.write(str(target / (name + ".stl")))
            obj = doc.addObject("Part::Feature", name)
            obj.Shape = shape
            objects.append(obj)
            bounds = mesh.BoundBox
            print(
                f"{name}: solids={len(shape.Solids)} volume_mm3={shape.Volume:.3f} "
                f"bounds=({bounds.XLength:.3f}, {bounds.YLength:.3f}, {bounds.ZLength:.3f})",
                flush=True,
            )
        doc.recompute()
        assembly = target / "PebbleNanoindenter.step"
        Part.export(objects, str(assembly))
        print(f"assembly: parts={len(objects)} file={assembly}", flush=True)
        reopened = Part.read(str(assembly))
        assert reopened.isValid() and len(reopened.Solids) == len(objects) == 5
        print("Reopened all five STEP solids.")
    finally:
        A.closeDocument(doc.Name)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "target",
        nargs="?",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="output folder (default: script directory)",
    )
    args = parser.parse_args(argv)
    build(args.target)


if __name__ == "__main__":
    main(sys.argv[1:])

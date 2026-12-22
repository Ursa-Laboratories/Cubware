"""Experimental Pebble cover for the Cub XL V2 Sartorius clamp. All values in mm.

World coordinates for Cubware mount STL points (a,b,c) are (c,-b,a).
+Z points toward the pipette wheel, +Y toward the carriage.
"""
from pathlib import Path
import argparse
import FreeCAD as App
import MeshPart
import Part

V = App.Vector
X, Y, Z = V(1, 0, 0), V(0, 1, 0), V(0, 0, 1)
CENTER = -1.42             # Midpoint of the existing clamp ears
HALF = 37.5
FRONT = -60.0
TOP, BOTTOM = 40.5, -65.0
WALL = 2.4
BROW, HEEL, ROLL = 30.0, 15.0, 13.0
DOT_Z = -30.0
ROOT_Y = -20.0
TAB_HALF = 8.0
REAR = 12.0
CATCH = 32.05              # Radial distance from the housing midplane
SEAT = 12.90               # Back of clamp is at 12.5


def block(x0, x1, y0, y1, z0, z1):
    return Part.makeBox(x1-x0, y1-y0, z1-z0, V(x0, y0, z0))


def rounded(s, r, select):
    edges = [e for e in s.Edges if select(e.BoundBox)]
    assert edges
    return s.makeFillet(r, edges)


def flat_y(y):
    return lambda b: abs(b.YMin-y) < 1e-4 and abs(b.YMax-y) < 1e-4


def housing(offset):
    w, y = HALF-offset, FRONT+offset
    top, base = TOP-offset, BOTTOM+offset
    s = block(-w, w, y, REAR + offset, base, top)
    s = rounded(s, BROW-offset, lambda b: b.YLength>50 and b.ZMin>top-.01)
    s = rounded(s, HEEL-offset, lambda b: b.YLength>50 and b.ZMax<base+.01)
    return rounded(s, ROLL-offset, flat_y(y))


def tab():
    # Spring tongue on the right. A ramp leads over the outside of the ear.
    pts = [(HALF-WALL, 10), (HALF, 10), (HALF, 18.4), (HALF-WALL, 18.4),
           (CATCH, 14.35), (CATCH, SEAT), (HALF-WALL, SEAT)]
    poly = [V(x, y, -TAB_HALF) for x, y in pts]
    s = Part.Face(Part.makePolygon(poly+[poly[0]])).extrude(V(0, 0, 2*TAB_HALF))
    return rounded(s, .42, lambda b: b.ZLength>15 and b.YMin>12.6)


def one(s):
    s = s.removeSplitter()
    assert s.isValid() and len(s.Solids)==1 and s.Volume>0
    return s.Solids[0]


def shapes():
    s = housing(0).cut(housing(WALL))
    # Drop the rear roof to clear the grip and side display. Leave a rolled brow.
    notch = block(-48, 48, -19.25, 22, 22.55, 50)
    notch = rounded(notch, 5.2, lambda b: b.XLength>90 and b.YMin<-19 and b.ZMax<23)
    s = s.cut(notch)
    # Open underside for the shaft and downward camera, including the cap.
    cut = block(-25.5, 28.4, -55.65, 24, -74, -45)
    cut = rounded(cut, 4.0, lambda b: b.ZLength>25 and b.YMin<-55)
    s = s.cut(cut)
    # Integral clips and four stops on the untouched margins outside the screw bores.
    slot = block(33, 40, ROOT_Y, 23, TAB_HALF, TAB_HALF+1.3)
    slot = slot.fuse(Part.makeCylinder(.95,7,V(33,ROOT_Y,TAB_HALF+.65),X))
    pair = slot.fuse(slot.mirror(V(),Z))
    stops = [block(31.64, 35.7, -27.0, -12.85, z, z+4.0)
             for z in (-15.1, 11.1)]
    latch = tab()
    for mirror in (False, True):
        def side(o):
            return o.mirror(V(), X) if mirror else o
        s = s.cut(side(pair))
        s = s.fuse(side(latch))
        for stop in stops:
            s = s.fuse(side(stop))
    # Shallow blind seat. The blue inlay has no electrical function.
    seat = Part.makeCylinder(5.99, 3.15, V(0, FRONT-2, DOT_Z),Y)
    s = s.cut(seat)
    s = rounded(s, .23, lambda b: b.YMax<FRONT+.01 and b.ZMin>DOT_Z-7 and b.ZMax<DOT_Z+7)
    dot = Part.makeCylinder(5.74, 1.08, V(0,FRONT-.10,DOT_Z),Y)
    dot = rounded(dot,.28,flat_y(FRONT-.10))
    for part in (s,dot):
        part.translate(V(CENTER,0,0))
    return {'Shell':one(s), 'Dot':one(dot)}


def export(folder):
    folder.mkdir(parents=True, exist_ok=True)
    elements = shapes()
    assert abs(elements['Shell'].common(elements['Dot']).Volume)<1e-6
    doc = App.newDocument('PebblePipetter')
    objects = []
    try:
        for name, shape in elements.items():
            shape.exportStep(str(folder/(name+'.step')))
            mesh = MeshPart.meshFromShape(Shape=shape, LinearDeflection=.025,
                                          AngularDeflection=.10, Relative=False)
            assert mesh.isSolid(), name
            mesh.write(str(folder/(name+'.stl')))
            print(name, mesh.BoundBox, round(shape.Volume,2), 'mm^3')
            item=doc.addObject('Part::Feature',name)
            item.Shape=shape
            objects.append(item)
        doc.recompute()
        target=folder/'PebblePipetter.step'
        Part.export(objects,str(target))
        checked=Part.read(str(target))
        assert checked.isValid() and len(checked.Solids)==2
    finally:
        App.closeDocument(doc.Name)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder',type=Path,nargs='?',default=Path(__file__).resolve().parent)
    export(parser.parse_args().folder)

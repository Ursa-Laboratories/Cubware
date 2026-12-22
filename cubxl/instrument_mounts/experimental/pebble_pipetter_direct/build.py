"""Direct Pebble pipetter for the Cub XL V2. FreeCAD 1.0.2, millimetres.

The two rigid jaws close at Y=0. The pipette points down along Z at X=Y=0.
No original mount meshes are used to build the parts.
"""
from pathlib import Path
from math import sqrt, sin, cos, pi
from itertools import product, combinations
import argparse
import FreeCAD as App
import Part
import MeshPart

V = App.Vector
X, Y, Z = V(1,0,0), V(0,1,0), V(0,0,1)
JOINT = list(product((-23.1, 20.7), (-12.8, 7.2)))
CAMERA_Y = -33.5
BOARD = list(product((-13.9,13.9), (CAMERA_Y-13.9, CAMERA_Y+13.9)))
BASE = -57.5
FACE_Y = -42.4
SLOPE = .262
# Tangent seats derived from sections of the Picus 2 grip.
# Each plane is |Y| = sx*X + sz*Z + intercept + pad allowance.
SEATS = ((.37,.149,13.78,.85),(-.58,.033,13.59,.89))
POST = 15.35


def box(x0,x1,y0,y1,z0,z1):
    return Part.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))


def bore(r,length,p,d=Z):
    return Part.makeCylinder(r,length,V(*p),d)


def prism(points,delta):
    v=[V(*p) for p in points]
    return Part.Face(Part.makePolygon(v+[v[0]])).extrude(delta)


def fil(s,r,pick):
    edges=[e for e in s.Edges if pick(e.BoundBox)]
    assert edges, ('No matching edge',r)
    result=s.makeFillet(r,edges)
    assert result.isValid(), ('Invalid fillet',r)
    return result


def flat(z):
    return lambda b: abs(b.ZMin-z)<1e-4 and abs(b.ZMax-z)<1e-4


def at_y(y):
    return lambda b: abs(b.YMin-y)<1e-4 and abs(b.YMax-y)<1e-4


def solid(s):
    s=s.removeSplitter()
    assert len(s.Solids)==1 and s.isValid() and s.Volume>0
    return s.Solids[0]


def rounded_rect(x0,x1,y0,y1,z0,z1,r):
    s=box(x0,x1,y0,y1,z0,z1)
    return fil(s,r,lambda b:b.ZLength>z1-z0-.01)


def hex_channel(x0,x1,z):
    # Same 7.10 AF, 4 mm deep inward pockets as the V2 carriage ears.
    radius=7.10/sqrt(3)
    pts=[(x0,23.9+radius*cos(i*pi/3),z+radius*sin(i*pi/3)) for i in range(6)]
    return prism(pts,X*(x1-x0))


def carriage():
    stock=box(-30.5,25.5,0,29,BASE,-21.5)
    stock=fil(stock,5,lambda b:b.XLength>55 and b.YMin>28)
    channel=box(-20.5,15.5,19,34,BASE-2,-19)
    channel=fil(channel,5,lambda b:b.ZLength>39 and b.YMax<19.01)
    stock=stock.cut(channel)
    for z in (-52.25,-26.75):
        for x,d,a,b in [(-30.5,X,-24.5,-18.8),(25.5,-X,13.8,19.5)]:
            stock=stock.cut(bore(2.5,14,(x,23.9,z),d))
            stock=stock.cut(Part.makeCone(3,2.5,.5,V(x,23.9,z),d))
            stock=stock.cut(hex_channel(a,b,z))
    return stock


def grip_tool():
    # The opening is widest at the split. The left edge clears the display.
    s=box(-19.0,16.2,-14.6,14.6,-6,20.6)
    for sx,sz,d,gap in SEATS:
        k=sqrt(1+sx*sx+sz*sz)
        def p(x,z):
            return (x,sx*x+sz*z+d+gap*k,z)
        plane=prism([p(-25,-10),p(25,-10),p(25,25),p(-25,25)],V(0,40,0))
        s=s.cut(plane).cut(plane.mirror(V(),Y))
    post=bore(POST,60,(0,0,-65.85))
    exit_slot=box(-24,24,-17,18.95,20.45,41)
    return s.fuse(post).fuse(exit_slot).removeSplitter()


def spine(tool):
    block=box(-30.5,26.5,0,18.4,-23.2,19.5)
    block=fil(block,6.8,lambda b:b.YLength>18 and b.ZMin>19)
    block=fil(block,1,at_y(18.4))
    rear=block.fuse(carriage()).removeSplitter().cut(tool)
    for x,z in JOINT:
        rear=rear.cut(bore(2.25,24,(x,-1,z),Y))
        rear=rear.cut(bore(4.05,12,(x,13.25,z),Y))
    for x in (-23.1,20.7):
        rear=rear.cut(bore(2.75,3.1,(x,-.2,-2.8),Y))
    return solid(rear)


def wedge(offset):
    # Front surface rolls into the shoulders. Its section grows towards the camera.
    low=BASE-1 if offset else BASE
    high=31.5-offset
    x0,x1=-30.5+offset,27.5-offset
    y0=FACE_Y+offset*sqrt(1+SLOPE**2)
    ymax=-19.1 if offset else 0
    pts=[(x0,y0+SLOPE*z,z) for z in (low,high)]
    s=prism(pts+[(x0,ymax,high),(x0,ymax,low)],X*(x1-x0))
    s=fil(s,21-offset,lambda b:b.YLength>10 and b.ZMin>high-.01)
    s=fil(s,9.8-offset,lambda b:b.ZLength>40 and b.YMax<-25)
    s=fil(s,2.75 if not offset else 1.25,flat(low))
    return s


def front(tool):
    outer=wedge(0)
    jaw=outer.cut(wedge(3.2))
    # Open lower pocket. Four integral bosses connect the board to the jaw.
    for x,y in BOARD:
        boss=bore(4.65,13.0,(x,y,BASE))
        outside=-28.4 if x<0 else 25.5
        rib=box(min(outside,x),max(outside,x),y-1.6,y+1.6,BASE,-45.5)
        boss=boss.fuse(rib)
        jaw=jaw.fuse(boss.common(outer))
        jaw=jaw.fuse(bore(3.40,1.5,(x,y,BASE-1.25)))
        jaw=jaw.cut(bore(1.7,14.8,(x,y,BASE-2)))
        jaw=jaw.cut(bore(2.075,7.45,(x,y,BASE-1.3)))
    jaw=jaw.cut(tool)
    for x,z in JOINT:
        jaw=jaw.cut(bore(2.28,15.2,(x,.1,z),-Y))
        jaw=jaw.cut(bore(2.82,8.8,(x,.1,z),-Y))
    for x in (-23.1,20.7):
        jaw=jaw.fuse(bore(2.48,2.4,(x,-.2,-2.8),Y))
        jaw=jaw.fuse(Part.makeCone(2.48,2.16,.35,V(x,2.2,-2.8),Y))
    # A blind pocket holds the inlay. It never bears on the pipette.
    origin=V(-1.5,FACE_Y+SLOPE*(-26),-26)
    axis=V(0,1,-SLOPE)
    axis.normalize()
    jaw=jaw.cut(Part.makeCylinder(5.95,2.1,origin-axis,axis))
    dot=Part.makeCylinder(5.74,1.02,origin-axis*.1,axis)
    dot=dot.makeFillet(.23,[e for e in dot.Edges if e.Length>30])
    return solid(jaw),solid(dot)


def lower():
    # Camera board is clamped between four posts and the lens bezel.
    cy=CAMERA_Y
    shell=rounded_rect(-22.25,22.25,cy-22.25,cy+22.25,-66.25,BASE-.2,5)
    shell=fil(shell,2.85,flat(-66.25))
    pocket=rounded_rect(-19.65,19.65,cy-19.65,cy+19.65,-62.55,-55,1.5)
    shell=shell.cut(pocket).cut(bore(11.95,20,(0,cy,-70)))
    # Side lead exit and a rear scallop for the full-diameter moving shaft.
    shell=shell.cut(box(-24,-18,cy-5.5,cy+5.5,-62.55,-55))
    notch=box(-8.75,8.75,-15.75,2,-68,-55)
    notch=fil(notch,2.2,lambda b:b.ZLength>12.9 and b.YMax<-15)
    shell=shell.cut(notch)
    for x,y in BOARD:
        shell=shell.fuse(bore(2.65,2.7,(x,y,-62.95)))
        shell=shell.cut(bore(1.72,13,(x,y,-68)))
        shell=shell.cut(bore(3.2,4.0,(x,y,-68)))
    return solid(shell)


def parts():
    tool=grip_tool()
    back=spine(tool)
    face,dot=front(tool)
    return dict(Spine=back,Jaw=face,Bezel=lower(),Dot=dot)


def build(folder):
    folder.mkdir(exist_ok=True,parents=True)
    shapes=parts()
    doc=App.newDocument('PebbleDirect')
    try:
        for name,q in shapes.items():
            q.exportStep(str(folder/(name+'.step')))
            mesh=MeshPart.meshFromShape(Shape=q,LinearDeflection=.025,AngularDeflection=.11,Relative=False)
            print(name,round(q.Volume*.001,3),mesh.BoundBox,mesh.isSolid(),flush=True)
            assert mesh.isSolid(),name
            mesh.write(str(folder/(name+'.stl')))
            doc.addObject('Part::Feature',name).Shape=q
        for a,b in combinations(shapes,2):
            vol=abs(shapes[a].common(shapes[b]).Volume)
            assert vol<1e-5,(a,b,vol)
        doc.recompute()
        target=folder/'PebbleDirect.step'
        Part.export(doc.Objects,str(target))
        s=Part.read(str(target))
        assert len(s.Solids)==4 and s.isValid()
    finally:
        App.closeDocument(doc.Name)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path,nargs='?',default=Path(__file__).resolve().parent)
    build(p.parse_args().folder)

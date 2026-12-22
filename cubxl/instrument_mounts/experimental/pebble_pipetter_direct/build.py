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
FACE_Y = -57.0
SOLE = -86.05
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
    return s.fuse(post).removeSplitter()


# Pairs of rear closure screws keep the faces aligned away from the grip.
BOTTOM_SCREWS = ((-24.35,-69),(24.35,-69))
TOP_SCREWS = ((-9,105.9),(9,105.9))


def blank(width, top, y0, y1, inset=0):
    # Equal left/right radii. The front silhouette has no taper or offset.
    h = width/2-inset
    r = (36 if width>80 else 22)-inset
    s=box(-h,h,y0,y1,SOLE+inset,top-inset)
    s=fil(s,r,lambda b:b.YLength>1 and b.ZMin>top-inset-.01)
    s=fil(s,16-inset,lambda b:b.YLength>1 and b.ZMax<SOLE+inset+.01)
    if y0< -20:
        s=fil(s,9.5-inset,at_y(y0))
    else:
        s=fil(s,5-inset,at_y(y1))
    return s


def camera_bay(jaw):
    # The camera loads through the open split before the jaws are joined.
    # Bosses sit inside the lower cavity. The lens and heads are above the sole.
    cy=CAMERA_Y
    jaw=jaw.cut(Part.makeCone(13.75,11.7,5.61,V(0,cy,SOLE-.05)))
    jaw=jaw.cut(bore(11.7,22,(0,cy,SOLE+5.5)))
    for x,y in BOARD:
        foot=bore(3.35,11.8,(x,y,-81.55))
        jaw=jaw.fuse(foot)
        jaw=jaw.cut(bore(1.68,20,(x,y,SOLE-1)))
        jaw=jaw.cut(bore(3.15,3.80,(x,y,SOLE-1)))
    return jaw


def parts(full=False):
    width,top=(90,111.5) if full else (61,30)
    w=2.8
    # A continuous rounded sole surrounds both openings. Recess the cable
    # into the rear wall above the underside so it exits toward the carriage.
    outer=blank(width,top,FACE_Y,0)
    inner=blank(width,top,FACE_Y+w,1,w)
    low=box(-49,49,-60,30,SOLE+5.5,BASE)
    mid=box(-49,49,-60,-19.1,BASE-1,top-6)
    void=low.fuse(mid)
    high=box(-49,49,-60,30,19.5,102.3 if full else 40)
    if full:
        void=void.fuse(high)
    if full:
        crown=box(-48,48,-60,-10.5,101,113)
        void=void.fuse(crown)
        # Hollow the shoulders beyond the contact block.
        for x0,x1 in ((-48,-29.5),(29.5,48)):
            void=void.fuse(box(x0,x1,-40,-3.4,-59,22))
    jaw=outer.cut(inner.common(void.removeSplitter()))
    if not full:
        # Keep the grip and controls above the clamp accessible.
        notch=box(-52,52,-17,25,19.5,46)
        notch=fil(notch,4.5,lambda b:b.XLength>95 and b.YMin<-16.9 and b.ZMax<20)
        jaw=jaw.cut(notch)
    back_top=top if full else 19.5
    y_back=24.75 if full else 18.4
    rear=blank(width,back_top,0,y_back)
    if full:
        rear=rear.cut(box(-51,51,18.4,36,-92,19.5))
    # Original machine-facing channel with lateral access for its fasteners.
    rear=rear.fuse(carriage()).removeSplitter()
    cavity=blank(width,back_top,-1,y_back-w,w).common(low)
    cavity=cavity.common(box(-49,49,-2,15.6,-90,-50))
    if full:
        cavity=cavity.fuse(blank(width,back_top,-1,y_back-w,w).common(high))
    rear=rear.cut(cavity)
    if full:
        # Side cavities leave a web beside each load-bearing boss.
        for side in (-1,1):
            relief=rounded_rect(30.9,42.2,3.4,26,-55.5,17.4,2.4)
            if side<0:
                relief=relief.mirror(V(),X)
            rear=rear.cut(relief)
    # Route camera lead rearward beside the shaft.
    rear=rear.cut(box(11,19,12,24,-65.2,-60.8))
    # Closure posts have no role in setting the pipette preload.
    for x,z in BOTTOM_SCREWS:
        rear=rear.fuse(bore(5.25,17.7,(x,0,z),Y))
        # Tie both post ends to the structural webs above and below the bay.
        web=box(x-2.1,x+2.1,-10,15,-81,-56.75)
        rear=rear.fuse(web.common(box(-48,48,0,18,-84,-55)))
        jaw=jaw.fuse(web.common(box(-48,48,-11,0,-84,-55)))
        jaw=jaw.fuse(bore(4.25,10,(x,-10,z),Y))
    tool=grip_tool()
    tool=tool.fuse(bore(13.6,18,(0,0,-81)))
    tool=tool.fuse(bore(10.25,16,(0,0,SOLE-1)))
    jaw=jaw.cut(tool)
    rear=rear.cut(tool)
    for x,z in JOINT:
        rear=rear.cut(bore(2.25,24,(x,-1,z),Y))
        rear=rear.cut(bore(4.05,12,(x,13.25,z),Y))
        jaw=jaw.cut(bore(2.28,15.2,(x,.1,z),-Y))
        jaw=jaw.cut(bore(2.82,8.8,(x,.1,z),-Y))
    for x in (-23.1,20.7):
        rear=rear.cut(bore(2.75,3.1,(x,-.2,-2.8),Y))
        jaw=jaw.fuse(bore(2.48,2.4,(x,-.2,-2.8),Y))
        jaw=jaw.fuse(Part.makeCone(2.48,2.16,.35,V(x,2.2,-2.8),Y))
    for x,z in BOTTOM_SCREWS+(TOP_SCREWS if full else ()):
        seat=19 if z>0 else 14
        rear=rear.cut(bore(1.7,30,(x,-1,z),Y)).cut(bore(3.12,11,(x,seat,z),Y))
        jaw=jaw.cut(bore(2.08,6.6,(x,.1,z),-Y)).cut(bore(1.70,9,(x,.1,z),-Y))
    jaw=camera_bay(jaw)
    key_z=-28 if full else -40
    jaw=jaw.cut(bore(5.95,2.10,(0,FACE_Y-1,key_z),Y))
    dot=bore(5.74,1.0,(0,FACE_Y+.02,key_z),Y)
    dot=dot.makeFillet(.23,[e for e in dot.Edges if e.Length>30])
    return dict(Spine=solid(rear),Jaw=solid(jaw),Dot=solid(dot))


def build(folder,full=False):
    folder.mkdir(exist_ok=True,parents=True)
    shapes=parts(full)
    doc=App.newDocument('Pebble')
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
        target=folder/('PebbleEnclosed.step' if full else 'PebbleDirect.step')
        Part.export(doc.Objects,str(target))
        s=Part.read(str(target))
        assert len(s.Solids)==3 and s.isValid()
    finally:
        App.closeDocument(doc.Name)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path,nargs='?',default=Path(__file__).resolve().parent)
    build(p.parse_args().folder)

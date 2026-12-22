"""Optional inspection assembly. Generate after build.py with the same FreeCAD Python.

All reference solids here are generic space reservations. Threads are omitted.
The uncompressed liners should touch the housing in a physical trial.
"""
from pathlib import Path
import sys
import argparse
import FreeCAD as App
import Part
import MeshPart

sys.path.insert(0,str(Path(__file__).resolve().parent))
from build import (JOINT, BOARD, SEATS, CAMERA_Y, V, Y, Z, bore, box,
                   rounded_rect, prism, solid, parts)

# (X, Z) centers on each of the two sloped grip planes.
PADS = (((-8.5,1.5),(-12,13.5)), ((7.2,1.5),(8.1,13)))


def liners(side):
    pads=[]
    for (sx,sz,d,gap), locations in zip(SEATS, PADS):
        normal=V(-sx,side,-sz)
        across=V(1,side*sx,0)
        across.normalize()
        k=normal.Length
        normal.normalize()
        up=across.cross(normal)*side
        for x,z in locations:
            center=V(x,side*(sx*x+sz*z+d+gap*k),z)
            corners=[tuple(center+across*u+up*v)
                     for u,v in [(-2.5,-3),(2.5,-3),(2.5,3),(-2.5,3)]]
            pads.append(prism(corners,-normal))
    return Part.makeCompound(pads)


def hardware():
    screws, bosses, feet, inserts = [], [], [], []
    for x,z in JOINT:
        screw=bore(3.48,4,(x,13.25,z),Y).fuse(bore(1.98,25,(x,13.25,z),-Y))
        screws.append(solid(screw))
        bosses.append(bore(2.8,8,(x,0,z),-Y).cut(bore(2,10,(x,1,z),-Y)))
    pcb=rounded_rect(-19.15,19.15,CAMERA_Y-19.15,CAMERA_Y+19.15,-60.25,-58.75,1.0)
    for x,y in BOARD:
        pcb=pcb.cut(bore(1.68,5,(x,y,-62)))
        feet.append(solid(bore(2.86,1.65,(x,y,-65.65)).fuse(bore(1.48,10,(x,y,-64)))))
        inserts.append(bore(2.06,5.6,(x,y,-58.75)).cut(bore(1.50,7,(x,y,-59))))
    barrel=bore(10,14,(0,CAMERA_Y,-74.25))
    return dict(RearPads=liners(1),FrontPads=liners(-1),
                RearBolts=Part.makeCompound(screws),JawInserts=Part.makeCompound(bosses),
                CameraBolts=Part.makeCompound(feet),CameraInserts=Part.makeCompound(inserts),
                Board=solid(pcb),Lens=barrel)


def run(folder, mesh_dir=None):
    folder.mkdir(parents=True, exist_ok=True)
    doc=App.newDocument('PebbleFit')
    try:
        shapes, refs = parts(), hardware()
        for name, shape in {**shapes,**refs}.items():
            assert shape.isValid(),name
            doc.addObject('Part::Feature',name).Shape=shape
            if mesh_dir and name in refs:
                mesh_dir.mkdir(exist_ok=True,parents=True)
                mesh=MeshPart.meshFromShape(Shape=shape,LinearDeflection=.03,
                                              AngularDeflection=.16,Relative=False)
                mesh.write(str(mesh_dir/(name+'.stl')))
        # Check every rigid part and reference. The pipette is checked separately.
        from itertools import combinations
        for (a,A),(b,B) in combinations({**shapes,**refs}.items(),2):
            if A.BoundBox.intersect(B.BoundBox):
                overlap=abs(A.common(B).Volume)
                assert overlap<1e-4,(a,b,overlap)
        doc.recompute()
        path=folder/'FitReference.step'
        Part.export(doc.Objects,str(path))
        assembly=Part.read(str(path))
        assert assembly.isValid()
        print('Fit check passed.',len(assembly.Solids),'solids')
    finally:
        App.closeDocument(doc.Name)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('folder',type=Path,nargs='?',default=Path(__file__).resolve().parent)
    ap.add_argument('--meshes',type=Path)
    ns=ap.parse_args()
    run(ns.folder,ns.meshes)

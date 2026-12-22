"""Optional comparison with the native, millimetre Picus 2 5 mL body mesh.

Use Blender in background mode with an argument after -- pointing to a binary
STL tessellated in the STEP frame. Also pass fit.py's --meshes directory. An optional third argument selects
the variant folder containing the printed meshes.
No vendor geometry is distributed with the design.
"""
import sys
from pathlib import Path

import numpy as np
from mathutils.bvhtree import BVHTree

ROOT = Path(__file__).resolve().parent
TRI = np.dtype([('n','<f4',3),('v','<f4',(3,3)),('i','<u2')])


def vertices(path):
    xyz=np.fromfile(path,offset=84,dtype=TRI)['v'].reshape(-1,3)
    assert len(xyz) and np.isfinite(xyz).all()
    return xyz


def tree(v):
    return BVHTree.FromPolygons(v,np.arange(len(v)).reshape(-1,3),all_triangles=True)


def run(picus, fixtures, folder=ROOT):
    body=tree(vertices(picus)[:,[1,2,0]]*[-1,-1,1])
    parts={k:vertices(folder/(k+'.stl')) for k in ('Spine','Jaw','Dot')}
    for k in ('RearBolts','JawInserts','Board','Lens','CameraBolts','CameraBars'):
        parts[k]=vertices(fixtures/(k+'.stl'))
    for name,v in parts.items():
        assert not body.overlap(tree(v)), ('Rigid reference conflict',name)
    # The two halves approach from opposite sides. Install the camera through the rear of the front jaw first.
    offsets=(.5,1,2,3,5,8,12,16,24,32,48,64)
    for k,axis in [('Jaw',(0,-1,0)),('Spine',(0,1,0))]:
        for d in offsets:
            assert not body.overlap(tree(parts[k]+np.array(axis)*d)), (k,d)
    jaw=tree(parts['Jaw'])
    module=np.vstack([parts[n] for n in ('Board','Lens','CameraBars')])
    for dy in range(61):
        assert not jaw.overlap(tree(module+[0,dy,3.8])), ('Camera entry',dy)
    for dz in (3.8,3,2,1,.5,.1):
        assert not jaw.overlap(tree(module+[0,0,dz])), ('Lowering camera',dz)
    print('Camera entry clear at 61 slide and six lowering positions.')
    print('Rigid geometry clear at rest and at',len(offsets),'additional poses per part.')
    # Keep the complete optical path clear of the printed base. Check a
    # 90-degree cone through the aperture from the modelled barrel perimeter.
    for theta in np.linspace(0,2*np.pi,72,endpoint=False):
        dx,dy=np.cos(theta),np.sin(theta)
        for radius in (0,5,10):
            org=(radius*dx,-33.5+radius*dy,-83.75)
            assert jaw.ray_cast(org,(dx,dy,-1),5)[0] is None, ('Lens aperture',theta,radius)
    print('216 sampled rays clear the aperture.')
    for k in ('FrontPads','RearPads'):
        v=vertices(fixtures/(k+'.stl'))
        for x,z in [(-8.5,1.5),(-12,13.5),(7.2,1.5),(8.1,13)]:
            pad=v[(abs(v[:,0]-x)<3.0)&(abs(v[:,2]-z)<3.7)]
            assert len(pad)==36 and tree(pad).overlap(body), ('No liner contact',k,x,z)
    print('All eight uncompressed pad envelopes meet the body.')


if __name__=='__main__':
    files=sys.argv[sys.argv.index('--')+1:]
    run(*(Path(x) for x in files))

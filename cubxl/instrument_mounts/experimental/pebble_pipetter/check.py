"""Seated and removal checks using Blender's triangle BVH. Dimensions in mm.

Optional argument after -- is a binary STL tessellated in the native frame of
the Picus 2 5 mL STEP. The prescribed clip motion only tests space. It cannot
predict spring force, fatigue resistance or print tolerances.
"""
from pathlib import Path
import sys

from mathutils.bvhtree import BVHTree
import numpy as np

HERE = Path(__file__).resolve().parent
REF = HERE.parents[3] / 'CubXL V2' / 'Instrument Mounts'
CAP_Z = -60.25  # Axial board stack assumed. Four hole centers fix X and Y.
TRI = np.dtype([('normal','<f4',3),('points','<f4',(3,3)),('attribute','<u2')])
TRAVEL = sorted(set(range(0,90,2)) | {.5,1,3,7,19,25,27,75})


def read(path):
    points = np.fromfile(path, dtype=TRI, offset=84)['points'].reshape(-1,3)
    assert len(points)>0 and np.isfinite(points).all()
    return points


def tree(vertices):
    indices = np.arange(len(vertices)).reshape(-1,3)
    return BVHTree.FromPolygons(vertices, indices, all_triangles=True)


def solid_mesh(vertices):
    _, faces = np.unique(vertices, axis=0, return_inverse=True)
    faces = faces.reshape(-1,3)
    edges = np.stack((faces, np.roll(faces,1,axis=1)), axis=-1).reshape(-1,2)
    assert (edges[:,0]!=edges[:,1]).all()
    _, counts = np.unique(np.sort(edges, axis=1),axis=0,return_counts=True)
    assert (counts==2).all()


def check(picus=None):
    references = {}
    for side in ['front','back']:
        v = read(next(REF.glob('*Sartorius*('+side+')*1.stl')))
        references[side] = tree(v[:,[2,1,0]] * [1,-1,1])
    v = read(next(REF.glob('*Sartorius*Camera Cap*0.stl')))
    references['camera'] = tree(v[:,[0,2,1]] * [-1,1,1] + [19.15,-10.85,CAP_Z])
    if picus:
        v = read(picus)
        references['pipette'] = tree(v[:,[1,2,0]] * [-1,-1,1])
    shell, dot = read(HERE/'Shell.stl'), read(HERE/'Dot.stl')
    for part in (shell,dot):
        solid_mesh(part)
    assert not tree(dot).overlap(tree(shell))
    xyz = np.concatenate((shell,dot))
    # Idealized cantilever bending, tip displacement at the catch shoulder.
    tab = (abs(xyz[:,2])<8.01) & (abs(xyz[:,0]+1.42)>31.9) & (xyz[:,1]>-20)
    u = (xyz[tab,1]+20)/32.9
    offset = np.sign(xyz[tab,0]+1.42) * u**2 * (1.5-.5*u)

    def collisions(travel, spread):
        v = xyz.copy()
        v[:,1] -= travel
        v[tab,0] += offset*spread
        cover = tree(v)
        return [name for name, ref in references.items() if cover.overlap(ref)]

    print('References:', ', '.join(references))
    assert not collisions(0,0), 'Overlap at rest'
    assert 'back' in collisions(9,0), 'Rigid hook interference expected'
    for travel in TRAVEL:
        hits = collisions(travel,1.8)
        assert not hits, (travel,hits)
    print('Closed meshes. No seated contacts. Checked',len(TRAVEL),'flexed poses.')


if __name__ == '__main__':
    args = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    check(args[0] if args else None)

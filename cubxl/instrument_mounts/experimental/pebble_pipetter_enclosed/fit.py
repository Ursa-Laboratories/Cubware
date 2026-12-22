"""Check the assembled full-height variant and its reference hardware."""
from pathlib import Path
import sys
import argparse

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'pebble_pipetter_direct'))
from fit import run

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('folder',type=Path,nargs='?',default=HERE)
    ap.add_argument('--meshes',type=Path)
    ns=ap.parse_args()
    run(ns.folder,ns.meshes,full=True)

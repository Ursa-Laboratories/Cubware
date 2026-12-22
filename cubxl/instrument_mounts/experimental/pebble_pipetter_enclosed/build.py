"""Full-height, symmetrical Pebble housing with recessed camera."""
from pathlib import Path
import sys
import argparse

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'pebble_pipetter_direct'))
from build import build

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path,nargs='?',default=HERE)
    build(p.parse_args().folder,full=True)

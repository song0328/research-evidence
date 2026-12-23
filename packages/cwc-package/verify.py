"""Run with python -S verify.py (quick), or python verify.py --full."""
import argparse
import json
import sys
from pathlib import Path
from proofcheck import verify_package

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true',help='Enumerate every fixed-weight word; requires NumPy/Numba')
    parser.add_argument('--max-seconds',type=float,default=300)
    args=parser.parse_args()
    try:
        if not 0<args.max_seconds<86400:raise ValueError('Use a time limit between 0 and 86400 seconds')
        result=verify_package(Path(__file__).resolve().parent,args.full,args.max_seconds)
        print(json.dumps({'status':'passed',**result},indent=2))
    except Exception as error:
        print(json.dumps({'status':'failed','error':str(error)},indent=2),file=sys.stderr)
        sys.exit(1)

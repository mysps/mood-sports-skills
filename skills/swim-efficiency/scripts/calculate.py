import argparse
import math

parser = argparse.ArgumentParser(description="Score one pool length.")
parser.add_argument("seconds", type=float)
parser.add_argument("strokes", type=int)
args = parser.parse_args()
if not math.isfinite(args.seconds) or args.seconds <= 0 or args.strokes <= 0:
    parser.error("Enter positive seconds and a positive stroke count.")
print(f"SWOLF {args.seconds + args.strokes:g}")

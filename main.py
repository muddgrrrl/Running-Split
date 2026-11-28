import argparse
import sys
from pathlib import Path
import math

parser = argparse.ArgumentParser(description='Calculate per-kilometer pace from lines containing a distance in kilometers and elapsed whole seconds.')
parser.add_argument("file", nargs="?", help="Input file (default: standard input)")
args = parser.parse_args()
try:
    data = Path(args.file).read_text(encoding='utf-8-sig') if args.file else sys.stdin.read()
    for line in data.splitlines():
        if not line.strip():
            continue
        km, seconds = line.split()
        distance, duration = float(km), int(seconds)
        if not math.isfinite(distance) or distance <= 0 or duration < 0:
            raise ValueError('Expected positive distance and nonnegative duration')
        minutes, remainder = divmod(round(duration / distance), 60)
        print(f'{minutes}:{remainder:02d} /km')
except (ValueError, OSError, ArithmeticError) as error:
    parser.exit(2, f"{error}\n")

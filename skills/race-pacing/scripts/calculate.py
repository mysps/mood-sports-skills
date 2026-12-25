import argparse
import math

def positive(value):
    number = float(value)
    if not math.isfinite(number) or number <= 0:
        raise argparse.ArgumentTypeError("Enter a positive finite number.")
    return number

def clock(seconds):
    minutes, seconds = divmod(math.floor(seconds + 0.5), 60)
    hours, minutes = divmod(minutes, 60)
    if hours:
        return f"{hours}:{minutes:02}:{seconds:02}"
    return f"{minutes}:{seconds:02}"

parser = argparse.ArgumentParser(description="Calculate cumulative even-pace splits.")
parser.add_argument("sport", choices=["run", "swim"])
parser.add_argument("metres", type=positive)
source = parser.add_mutually_exclusive_group(required=True)
source.add_argument("--seconds", type=positive)
source.add_argument("--pace", type=positive)
args = parser.parse_args()
unit = 1000 if args.sport == "run" else 100
pace = args.pace or args.seconds * unit / args.metres
print(f"Pace {clock(pace)} per {unit} m")
for mark in range(unit, math.ceil(args.metres), unit):
    print(f"{mark} m   {clock(mark * pace / unit)}")
print(f"{args.metres:g} m   {clock(args.metres * pace / unit)}")

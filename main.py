from app.engine import run
import argparse

def parse_args():
    parser = argparse.ArgumentParser(
        description="Math trainer"
    )

    parser.add_argument(
        "-lvl", "--level",
        type=int,
        default=2,
        help="Difficulty level"
    )
    return parser.parse_args()

try:
    args = parse_args()
    print(f"😄 Starting math trainer at level {args.level}\n\n")
    run(args.level)
    
except KeyboardInterrupt:
    print("\n\nShutting down...")
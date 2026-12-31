"""Print a greeting from two command-line arguments."""
import sys


def main(args=None):
    args = sys.argv[1:] if args is None else args
    if len(args) != 2:
        print("Usage: python sysmodule.py NAME CHALLENGE", file=sys.stderr)
        return 2
    print(f"Welcome {args[0]}. Enjoy {args[1]} challenge!")
    return 0


if __name__ == "__main__":
    sys.exit(main())

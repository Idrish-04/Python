"""Examples of os and sys attributes and command-line arguments."""
import os
import sys


def main(args=None):
    args = sys.argv[1:] if args is None else args
    if len(args) != 2:
        print("Usage: python builtinmodule.py NAME CHALLENGE", file=sys.stderr)
        return 2
    print(f"Welcome {args[0]}. Enjoy {args[1]} challenge!")
    # These expressions can be inspected in an interactive session.
    print("Working directory:", os.getcwd())
    print("Python version:", sys.version)
    return 0


if __name__ == "__main__":
    sys.exit(main())

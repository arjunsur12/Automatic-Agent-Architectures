"""Entry point for `python -m todo`. To be implemented."""

import sys


def main(argv=None):
    raise NotImplementedError("Implement the CLI per README.md")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]) or 0)

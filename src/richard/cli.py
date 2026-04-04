import argparse
import sys
from pathlib import Path

from richard import __version__
from richard.generator import generate


def main():
    parser = argparse.ArgumentParser(
        prog="richard",
        description="A simple static website generator for podcast websites.",
    )
    parser.add_argument(
        "input_dir",
        type=Path,
        help="Directory containing MP3 files and site.md",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("./output"),
        help="Output directory (default: ./output)",
    )
    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=f"richard {__version__}",
    )

    args = parser.parse_args()

    if not args.input_dir.is_dir():
        print(f"Error: '{args.input_dir}' is not a directory.", file=sys.stderr)
        sys.exit(1)

    if not (args.input_dir / "site.md").exists():
        print(
            f"Error: '{args.input_dir}' does not contain a site.md file.",
            file=sys.stderr,
        )
        sys.exit(1)

    generate(args.input_dir, args.output)

    mp3_count = len(list(args.input_dir.glob("*.mp3")))
    print(f"Generated site with {mp3_count} episode(s) in '{args.output}'")


if __name__ == "__main__":
    main()

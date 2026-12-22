"""Fail if a built GitHub Pages artifact contains editorial source files."""

import argparse
from pathlib import Path, PurePosixPath
import tarfile


EDITORIAL_DIRECTORIES = frozenset({"incoming-guides", "reports"})


def inspect_artifact(archive: Path) -> tuple[int, list[str]]:
    """Return total file count and editorial paths in a Pages artifact.tar."""
    with tarfile.open(archive, "r:*") as artifact:
        files = [member for member in artifact if member.isfile()]
    editorial = []
    for member in files:
        path = PurePosixPath(member.name)
        parts = tuple(part for part in path.parts if part != ".")
        if parts and parts[0] in EDITORIAL_DIRECTORIES:
            editorial.append("/".join(parts))
    return len(files), sorted(editorial)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artifact", type=Path, help="artifact.tar from a Pages build")
    args = parser.parse_args()
    total, editorial = inspect_artifact(args.artifact)
    print(f"Pages artifact: {total} files; {len(editorial)} editorial files")
    if editorial:
        for path in editorial[:10]:
            print(f"  unexpected: {path}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

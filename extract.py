#!/usr/bin/env python3
"""Unpack the exact Kwrt TR3600 v1 image documented in this project."""

import argparse
import hashlib
import shutil
import subprocess
import tarfile
from pathlib import Path

FIRMWARE_SHA256 = "36be9384ec5d3b2adf2bf6dafad792bdb55f29e3557e380699c8ab30ae6818a3"
ARCHIVE_PREFIX = "sysupgrade-cudy_tr3600-v1"
MEMBERS = ("CONTROL", "kernel", "root")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    unsquashfs = shutil.which("unsquashfs")
    if unsquashfs is None:
        parser.error("Install squashfs-tools and put unsquashfs on your PATH.")

    with args.image.open("rb") as firmware:
        actual = hashlib.file_digest(firmware, "sha256").hexdigest()
    if actual != FIRMWARE_SHA256:
        parser.error(f"Unexpected firmware SHA-256: {actual}")

    args.output.mkdir(parents=True, exist_ok=False)
    with tarfile.open(args.image, "r:") as archive:
        for name in MEMBERS:
            member = archive.getmember(f"{ARCHIVE_PREFIX}/{name}")
            if not member.isfile():
                raise ValueError(f"Unexpected archive entry: {member.name}")
            with archive.extractfile(member) as source, (args.output / name).open("wb") as target:
                shutil.copyfileobj(source, target)

    subprocess.run(
        [
            unsquashfs,
            "-no-progress",
            "-no-exit-code",
            "-dest",
            str(args.output / "rootfs"),
            str(args.output / "root"),
        ],
        check=True,
    )


if __name__ == "__main__":
    main()

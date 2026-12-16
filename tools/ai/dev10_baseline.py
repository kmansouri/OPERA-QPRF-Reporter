"""Verify or reproduce the published dev.10 workflow archive from this checkout."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "workflow/OPERA_QPRF_Reporter"
PROVENANCE = ROOT / "release-notes/ai/dev10-baseline.json"

def checkout_files():
    return {p.relative_to(SOURCE).as_posix(): p for p in SOURCE.rglob("*") if p.is_file()}

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def verify(archive, meta):
    if digest(archive) != meta["archive_sha256"]:
        raise ValueError("Archive SHA-256 differs from the published dev.10 build")
    files = checkout_files()
    prefix = meta["archive_root"] + "/"
    with ZipFile(archive) as source:
        if len(source.namelist()) != meta["file_count"] or set(source.namelist()) != {prefix + n for n in files}:
            raise ValueError("Archive and checkout have different file inventories")
        for name, path in files.items():
            if source.read(prefix + name) != path.read_bytes():
                raise ValueError(f"Checkout bytes differ for {name}")
    return len(files)

def reproduce(output, meta):
    files = checkout_files()
    recipe = meta["zip_recipe"]
    suffix = recipe["appended_members"]
    names = sorted(files.keys() - set(suffix)) + suffix
    times = recipe["member_times"]
    if output.exists():
        raise FileExistsError(output)
    with tempfile.TemporaryDirectory(dir=output.parent) as temporary:
        candidate = Path(temporary) / "candidate.knwf"
        with ZipFile(candidate, "x", compression=ZIP_DEFLATED) as built:
            for i, name in enumerate(names):
                timestamp = next(t["time"] for t in times if i < t["end_exclusive"])
                info = ZipInfo(meta["archive_root"] + "/" + name, tuple(timestamp))
                info.compress_type = ZIP_DEFLATED
                info.create_system = recipe["create_system"]
                info.external_attr = recipe["external_attr"]
                built.writestr(info, files[name].read_bytes())
        verify(candidate, meta)
        # Expose only a verified complete archive and preserve an existing destination.
        os.link(candidate, output)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("verify", "reproduce"))
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    meta = json.loads(PROVENANCE.read_text(encoding="utf-8"))
    if args.action == "reproduce":
        reproduce(args.archive, meta)
    count = verify(args.archive, meta)
    print(f"{count} workflow files match. SHA-256 {meta['archive_sha256']}")

if __name__ == "__main__":
    main()


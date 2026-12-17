"""Verify or reproduce the published dev.10 workflow archive from the dev.10 sources."""
import argparse
import hashlib
import io
import json
import os
import subprocess
from pathlib import Path
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "workflow/OPERA_QPRF_Reporter"
PROVENANCE = ROOT / "release-notes/ai/dev10-baseline.json"

BASELINE_COMMIT = "4e8f2689d290723a8c06c130e0379b808c009515"


def baseline_files(meta):
    manifest = json.loads((SOURCE / "data/build_manifest.json").read_bytes())
    if manifest["package_version"] == meta["package_version"]:
        print("Using dev.10 workflow files from the checkout")
        return {p.relative_to(SOURCE).as_posix(): p.read_bytes() for p in SOURCE.rglob("*") if p.is_file()}
    # Later editions edit the same workflow directory. Use the frozen sources for this command.
    print(f"Using dev.10 workflow files from Git commit {BASELINE_COMMIT}")
    directory = SOURCE.relative_to(ROOT).as_posix()
    archive = subprocess.check_output(["git", "archive", "--format=zip", BASELINE_COMMIT, "--", directory], cwd=ROOT)
    with ZipFile(io.BytesIO(archive)) as snapshot:
        return {item.filename.removeprefix(directory + "/"): snapshot.read(item)
                for item in snapshot.infolist() if not item.is_dir()}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def verify(archive, meta, files=None):
    if digest(archive) != meta["archive_sha256"]:
        raise ValueError("Archive SHA-256 differs from the published dev.10 build")
    if files is None:
        files = baseline_files(meta)
    prefix = meta["archive_root"] + "/"
    with ZipFile(archive) as source:
        if len(source.namelist()) != meta["file_count"] or set(source.namelist()) != {prefix + n for n in files}:
            raise ValueError("Archive and dev.10 sources have different file inventories")
        for name, data in files.items():
            if source.read(prefix + name) != data:
                raise ValueError(f"Source bytes differ for {name}")
    return len(files)

def reproduce(output, meta, files=None):
    if files is None:
        files = baseline_files(meta)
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
                built.writestr(info, files[name])
        verify(candidate, meta, files)
        # Expose only a verified complete archive and preserve an existing destination.
        os.link(candidate, output)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("verify", "reproduce"))
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    meta = json.loads(PROVENANCE.read_text(encoding="utf-8"))
    files = baseline_files(meta)
    if args.action == "reproduce":
        reproduce(args.archive, meta, files)
    count = verify(args.archive, meta, files)
    print(f"{count} workflow files match. SHA-256 {meta['archive_sha256']}")

if __name__ == "__main__":
    main()


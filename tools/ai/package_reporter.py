from pathlib import Path
import argparse
import hashlib
import json
import os
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

WORKFLOW = Path(__file__).resolve().parents[2] / "workflow" / "OPERA_QPRF_Reporter"
MANIFEST = "data/build_manifest.json"


def refresh_manifest(path, original, updated):
    if original == updated:
        return
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        staged = Path(temp.name)
    try:
        staged.write_bytes(updated)
        if path.read_bytes() != original:
            raise ValueError("Workflow manifest changed during packaging")
        os.replace(staged, path)
    finally:
        staged.unlink(missing_ok=True)


def build(output):
    manifest_path = WORKFLOW / MANIFEST
    original = manifest_path.read_bytes()
    manifest = json.loads(original)
    version = manifest["package_version"]
    prefix = f"OPERA_QPRF_Reporter_v{version}/"
    names = sorted(p.relative_to(WORKFLOW).as_posix() for p in WORKFLOW.rglob("*") if p.is_file())
    if set(names) != set(manifest["files"]) | {MANIFEST}:
        raise ValueError("Workflow inventory differs from data/build_manifest.json")

    contents = {name: (WORKFLOW / name).read_bytes() for name in names if name != MANIFEST}
    manifest["files"] = {name: hashlib.sha256(data).hexdigest() for name, data in contents.items()}
    contents[MANIFEST] = (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=output.parent, suffix=".knwf", delete=False) as tmp:
        temporary = Path(tmp.name)
    try:
        with ZipFile(temporary, "w") as archive:
            for name in names:
                info = ZipInfo(prefix + name, (1980, 1, 1, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                archive.writestr(info, contents[name], compress_type=ZIP_DEFLATED, compresslevel=6)
        with ZipFile(temporary) as archive:
            if any(archive.read(prefix + name) != data for name, data in contents.items()):
                raise ValueError("Packaged workflow differs from the source")
        digest = hashlib.sha256(temporary.read_bytes()).hexdigest()
        if output.exists() and hashlib.sha256(output.read_bytes()).hexdigest() != digest:
            raise FileExistsError(f"A different build already exists at {output}")
        refresh_manifest(manifest_path, original, contents[MANIFEST])
        try:
            os.link(temporary, output)
        except FileExistsError:
            if hashlib.sha256(output.read_bytes()).hexdigest() != digest:
                raise FileExistsError(f"A different build already exists at {output}") from None
        print(f"{version}  {len(names)} files  SHA-256 {digest}  {output}")
    finally:
        temporary.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description="Package the editable AI reporter and refresh its manifest hashes.")
    parser.add_argument("output", type=Path, help="Destination .knwf outside the workflow directory")
    output = parser.parse_args().output.resolve()
    if output.suffix.lower() != ".knwf" or output.is_relative_to(WORKFLOW):
        parser.error("Choose a .knwf destination outside the workflow directory")
    build(output)


if __name__ == "__main__":
    main()

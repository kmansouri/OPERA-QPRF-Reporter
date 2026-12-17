"""Package the current Core workflow and refresh its file checksums."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile
import xml.etree.ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = ROOT / "workflow" / "OPERA_QPRF_Core"
MANIFEST = "data/build_manifest.json"


def cover_source_cases():
    """Use the workflow's field maps for every source name printed on a cover."""
    import csv
    from collections import defaultdict

    def read_fields(name):
        fields = defaultdict(lambda: defaultdict(list))
        with (WORKFLOW / "data" / "assets" / name).open(encoding="utf-8-sig", newline="") as source:
            for row in csv.DictReader(source):
                fields[row["endpoint"]][row["field"]].append(row["source_column"])
        return fields

    targets = read_fields("query_field_map.csv")
    neighbors = read_fields("neighbor_field_map.csv")
    roles = ("prediction", "experiment", "range", "global_ad", "local_ad", "confidence", "vt", "nt", "epa", "ghs")
    lines = []
    for endpoint, columns in targets.items():
        target_names = [name for role in roles for name in columns.get(role, ())]
        rank_fields = neighbors[endpoint]
        def rank_names(role):
            return " or ".join(name + "N" for name in rank_fields[role])
        values = [", ".join(target_names), rank_names("experiment"), rank_names("prediction"), rank_names("smiles")]
        arguments = ", ".join(json.dumps(value) for value in values)
        lines.append(f"        case {json.dumps(endpoint)}: return new CoverSource({arguments});")
    return "\n".join(lines)


def sync_cover_sources():
    """Keep the native snippet self-contained when generating an offline package."""
    from xml.sax.saxutils import escape

    path = WORKFLOW / "n10015" / "n16001" / "settings.xml"
    original = path.read_bytes()
    start = b"// BEGIN COVER SOURCE MAPPINGS"
    end = b"// END COVER SOURCE MAPPINGS"
    if original.count(start) != 1 or original.count(end) != 1:
        raise ValueError("Expected one pair of cover source mapping markers")
    before, remainder = original.split(start)
    _, after = remainder.split(end)
    content = escape("\n" + cover_source_cases() + "\n        ", {'"': "&quot;", "\n": "&#10;"})
    updated = before + start + content.encode("utf-8") + end + after
    if original != updated:
        path.write_bytes(updated)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Destination .knwf archive")
    output = parser.parse_args().output.resolve()
    if output.suffix.lower() != ".knwf" or output.is_relative_to(WORKFLOW):
        parser.error("Choose a .knwf destination outside the workflow directory.")
    sync_cover_sources()
    # Preserve the native Windows archive order on case-sensitive filesystems too.
    paths = (path.relative_to(WORKFLOW) for path in WORKFLOW.rglob("*") if path.is_file())
    ordered = sorted(paths, key=lambda path: tuple(part.lower() for part in path.parts))
    files = {path.as_posix(): WORKFLOW / path for path in ordered}
    if any(p.name in {".knimeLock", ".savedWithData", ".artifacts"} for p in WORKFLOW.rglob("*")):
        parser.error("Package a reset workflow from the source checkout.")
    version = (ROOT / "VERSION").read_text().strip()
    manifest = json.loads(files[MANIFEST].read_bytes())
    if manifest["package_version"] != version:
        parser.error("VERSION and the package manifest must match.")
    counts = {"graphs": 0, "native_nodes": 0, "connections": 0}
    for name, path in files.items():
        if path.name != "workflow.knime":
            continue
        graph = ET.parse(path).getroot()
        counts["graphs"] += 1
        nodes = graph.find("./*[@key='nodes']")
        if nodes is not None:
            for node in nodes:
                kind = node.find("./*[@key='node_type']")
                if kind is not None and kind.get("value") == "NativeNode":
                    counts["native_nodes"] += 1
        edges = graph.find("./*[@key='connections']")
        if edges is not None:
            counts["connections"] += len(edges)
    manifest.update(counts)
    manifest["files"] = {
        name: hashlib.sha256(path.read_bytes()).hexdigest()
        for name, path in files.items() if name != MANIFEST
    }
    files[MANIFEST].write_bytes((json.dumps(manifest, indent=2) + "\n").encode())
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=output.parent, suffix=".knwf", delete=False) as tmp:
        temporary = Path(tmp.name)
    try:
        with ZipFile(temporary, "w", compression=ZIP_DEFLATED) as archive:
            for name, path in files.items():
                info = ZipInfo("OPERA_QPRF_Core/" + name, (1980, 1, 1, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                data = path.read_bytes()
                if name != MANIFEST and hashlib.sha256(data).hexdigest() != manifest["files"][name]:
                    raise ValueError("Workflow changed during packaging: " + name)
                archive.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=6)
        if output.exists() and output.read_bytes() != temporary.read_bytes():
            raise FileExistsError(f"Choose a new name for the changed build: {output}")
        os.replace(temporary, output)
    finally:
        temporary.unlink(missing_ok=True)
    print(version, len(files), hashlib.sha256(output.read_bytes()).hexdigest(), output)


if __name__ == "__main__":
    main()

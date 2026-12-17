"""Build the optional two-node KNIME 5.4 companion from the AI baseline and Java source."""
import argparse
import copy
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import zipfile

NAME = "QPRF_AI_Document_Investigation_Pilot_KNIME54_v0.2.0"
ROOT = Path(__file__).resolve().parents[4]
DEV10_COMMIT = "4e8f2689d290723a8c06c130e0379b808c009515"
DEV10_WORKFLOW = "workflow/OPERA_QPRF_Reporter"
PACKAGE = "org.opera.qprf.investigation"
NS = "{http://www.knime.org/2008/09/XMLConfig}"
ET.register_namespace("", NS[1:-1])
ET.register_namespace("xsi", "http://www.w3.org/2001/XMLSchema-instance")

def part(parent, key):
    return next(el for el in parent if el.get("key") == key)

def set_value(parent, key, value):
    part(parent, key).set("value", str(value))

def empty(parent):
    for item in list(parent):
        parent.remove(item)

def xml(root):
    ET.indent(root)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)

def archive_bytes(files):
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w") as z:
        for name, content in sorted(files.items()):
            item = zipfile.ZipInfo(name, (1980,1,1,0,0,0))
            item.compress_type = zipfile.ZIP_DEFLATED
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            z.writestr(item, content)
    return out.getvalue()

def digest(content):
    return hashlib.sha256(content).hexdigest()

def adapter_jar(source, javac):
    # The CLI uses the default package. Add a namespace so KNIME can import its public API.
    if "public static String run(String[] args) throws Exception" not in source:
        raise ValueError("The canonical source is missing its public investigation API")
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)
        java = path / "DocumentInvestigation.java"
        java.write_text("package " + PACKAGE + ";\n" + source, encoding="utf-8")
        subprocess.run([javac, "-encoding", "UTF-8", "--release", "17", "-g:none", "-d", str(path), str(java)], check=True)
        return archive_bytes({f.relative_to(path).as_posix(): f.read_bytes() for f in path.rglob("*.class")})

BODY = """String mode = getFlowVariable("operation", "");
String finding = getFlowVariable("finding_tsv", "");
String excerpts = getFlowVariable("excerpts_tsv", "");
String output = getFlowVariable("output_file", "");
try {
    String[] args;
    if ("project-core".equals(mode)) {
        args = new String[] {"project-core", finding, getFlowVariable("core_finding_id", ""), output};
    } else if ("prepare".equals(mode)) {
        args = new String[] {"prepare", finding, excerpts, output};
    } else if ("validate".equals(mode)) {
        args = new String[] {"validate", finding, excerpts, getFlowVariable("response_tsv", ""), output};
    } else {
        throw new IllegalArgumentException("Choose project-core, prepare or validate.");
    }
    out_status = org.opera.qprf.investigation.DocumentInvestigation.run(args);
} catch (Exception ex) {
    throw new org.knime.base.node.jsnippet.expression.Abort("Document investigation: " + ex.getMessage());
}
"""

def template_bytes(baseline, name):
    if baseline is not None:
        return (baseline / name).read_bytes()
    return subprocess.check_output(
        ["git", "cat-file", "blob", f"{DEV10_COMMIT}:{DEV10_WORKFLOW}/{name}"], cwd=ROOT
    )

def build(baseline, source, target, javac):
    # Place stable provenance in the artifact only after checking the templates it consumes.
    baseline_blobs = {
        "workflow.knime": "22cc763418de17858d8a0905ec8f463e643ebedd9a1bde5503f0243346b2503e",
        "n10016/n455/settings.xml": "f45136b841bfaf778076f4bcf6521f31c07b4b0d178300d0519eff3260572e1f",
        "n10015/n47100/settings.xml": "5b63bf511776b365f8a9d09580800ee5bae5dc83359f5a041ee467d1dd7e8158",
    }
    templates = {path: template_bytes(baseline, path) for path in baseline_blobs}
    for path, expected in baseline_blobs.items():
        if digest(templates[path]) != expected:
            raise ValueError(f"Template differs from the verified AI baseline: {path}")
    baseline_manifest = template_bytes(baseline, "data/build_manifest.json")
    if digest(baseline_manifest) != "e16514ad3318f919fc0dae27ba936184a722be1cd2681a18b3502d41583f39ef":
        raise ValueError("Use the published QPRF AI dev.10 baseline for this companion")
    file_hashes = json.loads(baseline_manifest)["files"]
    for name, content in templates.items():
        if digest(content) != file_hashes[name]:
            raise ValueError(f"Baseline template differs from dev.10: {name}")
    workflow = ET.fromstring(templates["workflow.knime"])
    nodes = part(workflow, "nodes")
    proto = copy.deepcopy(part(nodes, "node_1"))
    empty(nodes)
    for i, x in [(1, 110), (2, 400)]:
        n = copy.deepcopy(proto)
        n.set("key", "node_" + str(i)); set_value(n, "id", i)
        set_value(n, "node_settings_file", f"n{i}/settings.xml")
        bounds = part(part(n, "ui_settings"), "extrainfo.node.bounds")
        set_value(bounds, "0", x); set_value(bounds, "1", 140)
        nodes.append(n)
    conns = part(workflow, "connections")
    connection = copy.deepcopy(part(conns, "connection_0")); empty(conns)
    for name, value in (("sourceID",1),("sourcePort",1),("destID",2),("destPort",1)):
        set_value(connection, name, value)
    conns.append(connection)
    variables=part(workflow, "workflow_variables")
    prototype=copy.deepcopy(variables[0]); empty(variables)
    for i,(name,val) in enumerate([("operation","prepare"),("finding_tsv",""),("core_finding_id",""),("excerpts_tsv",""),("response_tsv",""),("output_file","")]):
        item=copy.deepcopy(prototype); item.set("key", "Var_"+str(i))
        set_value(item,"name",name); set_value(item,"value",val); variables.append(item)
    empty(part(workflow,"annotations"))
    set_value(workflow, "state", "IDLE"); set_value(workflow,"name",NAME)
    set_value(workflow,"customDescription","Select one exported Core finding by its stable ID, prepare an offline request, or validate a supplied response. Configure absolute paths in workflow variables.")
    table = ET.fromstring(templates["n10016/n455/settings.xml"])
    snippet = ET.fromstring(templates["n10015/n47100/settings.xml"])
    for node,label in [(table,"One investigation"),(snippet,"Select finding, prepare request or validate response")]:
        annotation=part(node,"nodeAnnotation")
        set_value(annotation,"text",label)
        set_value(node,"customDescription",label)
    model = part(table,"model")
    set_value(part(model,"values"),"0","Document investigation")
    set_value(part(part(model,"columnProperties"),"0"),"ColumnName","Task")
    model = part(snippet,"model")
    set_value(model,"scriptImports",""); set_value(model,"scriptFields","")
    set_value(model,"scriptBody",BODY)
    bundles=part(model,"bundles"); empty(bundles)
    ET.SubElement(bundles,NS+"entry",key="array-size",type="xint",value="0")
    jars=part(model,"jarFiles");set_value(jars,"array-size",1)
    ET.SubElement(jars,NS+"entry",key="0",type="xstring",value="knime://knime.workflow/data/investigation.jar")
    col=part(part(model,"outCols"),"0")
    set_value(col,"Name","Investigation status");set_value(col,"JavaName","out_status")
    data=source.read_bytes()
    jar=adapter_jar(data.decode("utf-8-sig"),javac)
    files={"workflow.knime":xml(workflow),"n1/settings.xml":xml(table),"n2/settings.xml":xml(snippet),"data/investigation.jar":jar}
    manifest={
        "edition": "AI",
        "name": NAME,
        "core_baseline_revision": "4b65f5a02aaa1bb9716a5b72ee9285c6c63746f3",
        "ai_baseline_revision": DEV10_COMMIT,
        "ai_baseline_workflow": "4.7.0-dev.10",
        "tested_core_workflow": "4.7.0-core.2",
        "tested_core_source_revision": "da6f93a5dee39876d72b6c9058117f855665a21b",
        "tested_core_archive_sha256": "1866513cef47d5f748a3388d81ba4eb0f0bb553d581d8fec8390fa290a4fd690",
        "core_finding_schema": "qprf.selected_findings.1",
        "canonical_java_sha256": digest(data),
        "files": {k:digest(v) for k,v in sorted(files.items())},
    }
    files["data/manifest.json"]=(json.dumps(manifest, indent=2)+"\n").encode()
    container=archive_bytes({NAME+"/"+k:v for k,v in files.items()})
    target.parent.mkdir(parents=True,exist_ok=True)
    with target.open("xb") as out:out.write(container)
    print(target, digest(container))

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, help="Unpacked dev.10 directory. Defaults to the verified templates in Git.")
    parser.add_argument("--source",type=Path,required=True,help="Canonical DocumentInvestigation.java.")
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--javac",default="javac")
    opts=parser.parse_args()
    build(opts.baseline,opts.source,opts.output,opts.javac)

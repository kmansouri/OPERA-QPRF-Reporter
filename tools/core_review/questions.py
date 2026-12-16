"""Compile the editable question table into offline KNIME Java Snippet methods."""

import csv
import json
from pathlib import Path
from string import Formatter


# Each finding comes from the same retained-neighbor calculations as section 7.
# "other" is the member of the reversed pair other than the largest contributor.
_TRIGGERS = {
    "largest_with_reversal": ("overlap", {"endpoint", "largest", "other"}, "largestRank, reversalA, reversalB"),
    "largest_without_overlap": ("hasLargest && !overlap", {"endpoint", "largest"}, "largestRank, largestRank"),
    "reversal_without_overlap": ("hasReversal && !overlap", {"endpoint", "first", "second"}, "0, reversalA, reversalB"),
    "target_identity_with_observations": ("hasTarget", {"endpoint", "target"}, "0, 0, targetRank"),
}

_METHOD = r'''String reviewNeighbor(String[] casByRank, int rank) {
    String label = "neighbor rank " + rank;
    if (casByRank != null && rank < casByRank.length && casByRank[rank] != null) {
        String cas = casByRank[rank].trim();
        if (cas.matches("[0-9]{2,7}-[0-9]{2}-[0-9]")) {
            label += " (CAS " + cas + ")";
        }
    }
    return label;
}

java.util.List<Finding> priorityQuestions(String endpoint, String[] casByRank, int largestRank,
        int reversalA, int reversalB, int targetRank) {
    if (endpoint == null || endpoint.trim().isEmpty()) return java.util.Collections.emptyList();
    boolean hasLargest = largestRank >= 1 && largestRank <= 5;
    boolean hasReversal = reversalA >= 1 && reversalA <= 5 && reversalB >= 1
        && reversalB <= 5 && reversalA != reversalB;
    boolean hasTarget = targetRank >= 1 && targetRank <= 5;
    boolean overlap = hasLargest && hasReversal
        && (largestRank == reversalA || largestRank == reversalB);
    String largest = hasLargest ? reviewNeighbor(casByRank, largestRank) : "";
    String first = hasReversal ? reviewNeighbor(casByRank, reversalA) : "";
    String second = hasReversal ? reviewNeighbor(casByRank, reversalB) : "";
    String other = largestRank == reversalA ? second : first;
    String target = hasTarget ? reviewNeighbor(casByRank, targetRank) : "";
    java.util.List<Finding> questions = new java.util.ArrayList<Finding>();
'''


def question_methods():
    """Return Java methods for the section 7 snippet's header/custom methods."""
    source = Path(__file__).with_name("question_rules.csv")
    with source.open(encoding="utf-8-sig", newline="") as data:
        rules = sorted(csv.DictReader(data), key=lambda row: int(row["priority"]))

    methods = [_METHOD]
    class_methods = []
    catmos_methods = []
    catmos_calls = {f"catmos_{call.lower()}_class_review": call for call in ("VT", "NT", "EPA", "GHS")}
    seen = set()
    for rule in rules:
        trigger = rule["trigger"]
        is_class_rule = trigger == "readybiodeg_class_disagreement"
        catmos_call = catmos_calls.get(trigger)
        family = "CATMoS" if catmos_call else ("ReadyBiodeg" if is_class_rule else "continuous")
        if trigger in seen or rule["endpoint_family"] != family:
            raise ValueError(f"Duplicate trigger or unsupported endpoint family in {source}: {trigger}")
        seen.add(trigger)
        if catmos_call:
            allowed_fields = {"observation", "relation", "definition"}
        elif is_class_rule:
            allowed_fields = {"records"}
        else:
            condition, allowed_fields, ranks = _TRIGGERS[trigger]
        expression = []
        for literal, field, spec, conversion in Formatter().parse(rule["question_template"]):
            if literal:
                expression.append(json.dumps(literal, ensure_ascii=True))
            if field is not None:
                if field not in allowed_fields or spec or conversion:
                    raise ValueError(f"Invalid template field {field!r} for {trigger}")
                expression.append(field)
        if not expression:
            raise ValueError(f"Empty question for {trigger}")
        text = " + ".join(expression)
        if catmos_call:
            catmos_methods.append(
                f"        case {json.dumps(catmos_call)}:\n"
                f"            findings.add(new Finding({json.dumps(trigger)}, {text}, 0, 0));\n"
                "            break;\n"
            )
            continue
        if is_class_rule:
            class_methods.append(
                f"    findings.add(new Finding({json.dumps(trigger)}, {text}, 0, ranks));\n"
            )
            continue
        methods.append(
            f"    if ({condition}) {{\n"
            f"        questions.add(new Finding({json.dumps(trigger)}, {text}, {ranks}));\n"
            "    }\n"
        )
    methods.append("    return questions;\n}\n")
    methods.append("\nvoid addReadyBiodegQuestion(String records, int[] ranks, List<Finding> findings) {\n")
    methods.extend(class_methods)
    methods.append("}\n")
    methods.append("\nvoid addCatmosQuestion(String call, String observation, String relation, String definition, List<Finding> findings) {\n    switch (call) {\n")
    methods.extend(catmos_methods)
    methods.append("    }\n}\n")
    return "".join(methods)

def update_snippet(check=False):
    """Update only the XML attribute fragment between the snippet's two markers."""
    from xml.etree import ElementTree as ET
    from xml.sax.saxutils import escape

    repo = Path(__file__).resolve().parents[2]
    settings = repo / "workflow/OPERA_QPRF_Core/n10015/n16001/settings.xml"
    begin = b"// BEGIN RECORD QUESTIONS"
    end = b"// END RECORD QUESTIONS"
    original = settings.read_bytes()
    if original.count(begin) != 1 or original.count(end) != 1:
        raise ValueError(f"Expected one pair of question markers in {settings}")
    before, existing = original.split(begin)
    _, after = existing.split(end)
    methods = question_methods().rstrip("\n")
    encoded = escape("\n" + methods + "\n", {'"': "&quot;", "\n": "&#10;"})
    updated = before + begin + encoded.encode("utf-8") + end + after

    def decoded_methods(data):
        fields = [
            entry.get("value", "") for entry in ET.fromstring(data).iter()
            if entry.get("key") == "scriptFields" and begin.decode() in entry.get("value", "")
        ]
        if len(fields) != 1:
            raise ValueError("Expected question methods in the Java Snippet scriptFields attribute")
        return fields[0].split(begin.decode())[1].split(end.decode())[0].strip("\n")

    if decoded_methods(original) == methods:
        return
    if check:
        raise SystemExit("Question rules differ from the KNIME snippet. Run questions.py to update it.")
    if decoded_methods(updated) != methods:
        raise ValueError("Question methods failed the XML round-trip check")
    settings.write_bytes(updated)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Embed the record-check questions in the Core KNIME workflow.")
    parser.add_argument("--check", action="store_true", help="verify the embedded rules without updating them")
    update_snippet(check=parser.parse_args().check)

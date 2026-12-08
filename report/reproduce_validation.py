from pathlib import Path
import json
from rdflib import Graph, RDF, Namespace
from pyshacl import validate

ROOT = Path(__file__).resolve().parents[1]
SH = Namespace("http://www.w3.org/ns/shacl#")
shapes = Graph().parse(ROOT / "shapes/bioitda_shapes.ttl", format="turtle")
inputs = {
    "project": "ontology/bioitda_ext.ttl",
    "valid": "shapes/test/bioitda_valid.ttl",
    "invalid": "shapes/test/bioitda_violations.ttl",
    "ped-valid": "shapes/test/bioitda_ped_valid.ttl",
    "ped-invalid": "shapes/test/bioitda_ped_violations.ttl",
}
expected = {"project": (True, 0), "valid": (True, 0), "invalid": (False, 1), "ped-valid": (True, 0), "ped-invalid": (False, 2)}
results = []
for name, filename in inputs.items():
    data = Graph().parse(ROOT / filename, format="turtle")
    conforms, report, text = validate(data, shacl_graph=shapes, inference="none")
    count = len(set(report.subjects(RDF.type, SH.ValidationResult)))
    targets = {str(c): len(set(data.subjects(RDF.type, c))) for c in shapes.objects(None, SH.targetClass)}
    assert (bool(conforms), count) == expected[name], (name, text)
    results.append({"case": name, "conforms": bool(conforms), "results": count, "targets_by_class": targets})
print(json.dumps(results, ensure_ascii=False, indent=2))
# This reproduction prints current results and does not overwrite archived evidence.

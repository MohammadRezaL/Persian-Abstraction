#!/usr/bin/env python3
"""Validate the release with Python's standard library. Does not modify files."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import hashlib
import json
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
STEM = "Persian_AI_Abstract_Dataset_All_Models_Deduplicated"
DATA = ROOT / "data"
LABELS = {"Human", "AI_Generated", "AI_Humanized"}
TRANS = str.maketrans({"ي":"ی","ى":"ی","ك":"ک","ۀ":"هٔ","ة":"ه",
                       "أ":"ا","إ":"ا","ٱ":"ا","ـ":""})

def normalized(text):
    text = unicodedata.normalize("NFKC", text).casefold().translate(TRANS)
    return "".join(str(unicodedata.decimal(c)) if unicodedata.category(c) == "Nd"
                   else c for c in text if unicodedata.category(c)[0] in ("L", "N"))

def require(condition, message):
    if not condition:
        raise ValueError(message)

def main():
    rows = json.loads((DATA / (STEM + ".json")).read_text(encoding="utf-8"))
    require(len(rows) == 4872, "Unexpected record count")
    schema = list(rows[0])
    require(len(schema) == 13 and all(list(r) == schema for r in rows), "Schema mismatch")
    ids = {r["ID"] for r in rows}
    require(len(ids) == len(rows), "Duplicate IDs")
    labels = Counter(r["version_label"] for r in rows)
    require(labels == {label: 1624 for label in LABELS}, "Unbalanced classes")
    groups = defaultdict(list)
    for r in rows:
        groups[r["ID"].rsplit("-", 1)[0]].append(r["version_label"])
    require(len(groups) == 1624 and all(len(v) == 3 and set(v) == LABELS
                                       for v in groups.values()), "Incomplete triplets")
    texts = [r["abstract_fa"] for r in rows]
    require(all(isinstance(t, str) and t.strip() for t in texts), "Missing abstracts")
    require(len(set(texts)) == len(texts), "Raw duplicate abstracts")
    require(len({normalized(t) for t in texts}) == len(texts), "Normalized duplicates")
    with (DATA / (STEM + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        require(reader.fieldnames == schema, "CSV schema mismatch")
        csv_rows = list(reader)
    require(len(csv_rows) == len(rows), "CSV row count mismatch")
    for a,b in zip(rows,csv_rows):
        require(all(b[k] == ("" if v is None else str(v)) for k,v in a.items()),
                "CSV differs from JSON")
    manifest = ROOT / "SHA256SUMS.txt"
    if manifest.exists():
        for line in manifest.read_text(encoding="utf-8").splitlines():
            expected, path = line.split("  ", 1)
            require(hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == expected,
                    f"Checksum differs: {path}")
    print("PASS: 4,872 records, 1,624 complete triplets, 1,624 per class, "
          "13 fields, zero raw or normalized duplicates, CSV/JSON equivalent, checksums valid.")

if __name__ == "__main__":
    main()

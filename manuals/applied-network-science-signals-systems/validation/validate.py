"""Structural checks for the source and claim registers.

These checks do not verify source identity, link reachability, quotations,
technical claims, equations, or legal applicability.
"""
from pathlib import Path
import csv
import re

ROOT = Path(__file__).parent


def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


foundations = read("sources.tsv")
aviation = read("aviation-sources.tsv")
sources = foundations + aviation
ids = [r["id"] for r in sources]
assert len(set(ids)) == len(ids), "Duplicate source IDs across registers"
assert all(re.fullmatch(r"ANS-(?:S|AV)\d{3}", source_id) for source_id in ids)

dois = [r["doi"].lower() for r in foundations if r["doi"]]
assert len(set(dois)) == len(dois), "Duplicate DOI in foundation register"

chapters = {}
for row in sources:
    chapter_ids = {int(c) for c in row["chapters"].split(",") if c}
    assert chapter_ids, f"Source has no chapter mapping: {row['id']}"
    assert chapter_ids <= set(range(1, 20)), f"Invalid chapter mapping: {row['id']}"
    chapters[row["id"]] = chapter_ids

source_ids = set(ids)
for name, key, ref in [
    ("chapter-crosswalk.tsv", "claim_id", "source_id"),
    ("equation-queue.tsv", "id", "candidate_source"),
]:
    rows = read(name)
    row_ids = [r[key] for r in rows]
    assert len(set(row_ids)) == len(row_ids), f"Duplicate IDs in {name}"
    for row in rows:
        assert row[ref] in source_ids, f"Unknown source in {name}: {row[ref]}"
        chapter = int(row["chapter"])
        assert chapter in chapters[row[ref]], (
            f"Chapter {chapter} is not mapped to {row[ref]} in {name}"
        )

print(
    f"Structural validation passed: {len(foundations)} foundation sources, "
    f"{len(aviation)} aviation sources, {len(ids)} unique IDs. "
    "Scientific validation is separate."
)

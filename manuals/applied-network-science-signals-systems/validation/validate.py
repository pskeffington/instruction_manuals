from pathlib import Path
import csv
ROOT = Path(__file__).parent
def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))
sources = read("sources.tsv")
ids = {r["id"] for r in sources}
assert len(ids) == len(sources)
assert len({r["doi"] for r in sources}) == len(sources)
for name, key, ref in [("chapter-crosswalk.tsv","claim_id","source_id"),("equation-queue.tsv","id","candidate_source")]:
    rows = read(name)
    assert len({r[key] for r in rows}) == len(rows)
    assert all(r[ref] in ids and 1 <= int(r["chapter"]) <= 19 for r in rows)
assert all(1 <= int(c) <= 19 for r in sources for c in r["chapters"].split(","))
print("Structural validation passed; scientific validation is separate.")

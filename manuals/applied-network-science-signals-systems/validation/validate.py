from pathlib import Path
import csv
ROOT = Path(__file__).parent
def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))
foundations = read("sources.tsv")
aviation = read("aviation-sources.tsv")
sources = foundations + aviation
ids = {r["id"] for r in sources}
assert len(ids) == len(sources)
dois = [r["doi"] for r in foundations if r["doi"]]
assert len(set(dois)) == len(dois)
chapters = {r["id"]: {int(c) for c in r["chapters"].split(",")} for r in sources}
assert all(c and c <= set(range(1,20)) for c in chapters.values())
for name, key, ref in [("chapter-crosswalk.tsv","claim_id","source_id"),("equation-queue.tsv","id","candidate_source")]:
    rows = read(name)
    assert len({r[key] for r in rows}) == len(rows)
    assert all(r[ref] in ids and int(r["chapter"]) in chapters[r[ref]] for r in rows)
print("Structural validation passed; scientific validation is separate.")

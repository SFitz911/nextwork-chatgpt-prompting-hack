"""Sanity checks on the saved outputs (structure, not quality)."""
import pathlib, sys
outs = sorted(pathlib.Path("outputs").glob("*.md"))
prompts = sorted(pathlib.Path("prompts").glob("*.md"))
assert len(outs) == len(prompts), (len(outs), len(prompts))
for o in outs:
    t = o.read_text()
    assert "response" in t and len(t) > 400, o
    print(f"OK {o.name}: {len(t.split())} words")
for need in sys.argv[1:]:
    hit = [o.name for o in outs if need.lower() in o.read_text().lower()]
    assert hit, f"no output mentions {need!r}"
    print(f"OK some output mentions {need!r}: {hit[0]}")

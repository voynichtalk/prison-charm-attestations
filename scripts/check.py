"""Checks data/attestations.csv and data/passages.json. It cannot tell whether a reading is right."""
import csv, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
COLS = "id group type text shelfmark folio date year_sort language dialect reading name_form features use status read_by human_checked url clip clip_rights found_by notes".split()
ALLOWED = {
    "group": {"The couplet", "Prose charms", "Joshua’s name", "Other uses of the name"},
    "type": {"source text", "manuscript", "print"},
    "language": {"German", "Dutch", "Latin", "French", "Greek", "Czech", "English", "Italian", "Spanish", "Other"},
    "status": {"page", "text", "forum"},
}
LISTS = {
    "features": {"couplet line 1", "couplet line 2", "prison", "unbeaten", "Joshua", "court", "crosses", "healing", "name only"},
    "use": {"carried", "ring", "swallowed", "not stated"},
}
def check(path=ROOT / "data/attestations.csv"):
    errors, ids, marks = [], {}, {}
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != COLS:
            return ["The column names changed. Expected: " + ", ".join(COLS)]
        for n, r in enumerate(reader, 1):
            def bad(msg): errors.append(f"Entry {n} ({r['id'] or 'no id'}): {msg}")
            if None in r or None in r.values():
                bad("wrong number of columns; quote any field that holds a comma"); continue
            if not re.fullmatch(r"[a-z0-9-]+", r["id"]): bad("id may hold only a-z, 0-9 and hyphens")
            if r["id"] in ids: bad("id is used twice")
            ids[r["id"]] = n
            for k, ok in ALLOWED.items():
                if r[k] not in ok: bad(f"{k} is '{r[k]}', expected one of: {', '.join(sorted(ok))}")
            for k, ok in LISTS.items():
                for v in r[k].split("; "):
                    if v not in ok: bad(f"{k} has '{v}', expected: {', '.join(sorted(ok))}")
            for v in filter(None, r["read_by"].split("; ")):
                q = v.split("|")
                if len(q) != 4 or q[1] not in ("all", "name", "parts") or not q[3].startswith("https://"):
                    bad(f"read_by has '{v}', expected: name|all, name or parts|link text|https://...")
            for k in ("text", "reading", "name_form", "found_by"):
                if not r[k].strip(): bad(f"{k} is empty")
            if r["type"] == "manuscript":
                for k in ("shelfmark", "folio", "url"):
                    if not r[k].strip(): bad(f"a manuscript needs a {k}")
                key = re.sub(r"\W", "", r["shelfmark"] + r["folio"]).lower()
                if key in marks: bad(f"shelfmark and folio are already in entry {marks[key]}")
                marks[key] = n
            if r["status"] == "page" and not r["url"]: bad("status 'page' needs a link")
            if r["url"] and not re.match(r"https?://\S+$", r["url"]): bad("url must be a full web address")
            if r["name_form"] and r["name_form"] not in r["reading"]: bad("name_form does not occur in the reading")
            if r["year_sort"] and not re.fullmatch(r"\d{2,4}", r["year_sort"]): bad("year_sort must be a year")
            if r["clip"]:
                if not re.fullmatch(r"clips/[a-z0-9-]+\.jpg", r["clip"]) or not (ROOT / r["clip"]).is_file(): bad("clip file not found")
                if not r["clip_rights"]: bad("a clip needs clip_rights")
    return errors
CATS = ("name", "multos", "carcere", "portas", "cross")
def jpeg_size(path):
    b, i = path.read_bytes(), 2
    while i < len(b) - 9:
        if b[i] == 0xFF and b[i + 1] in (0xC0, 0xC1, 0xC2):
            return [int.from_bytes(b[i + 7:i + 9], "big"), int.from_bytes(b[i + 5:i + 7], "big")]
        i += 2 + int.from_bytes(b[i + 2:i + 4], "big")
def check_passages(path=ROOT / "data/passages.json", csv_path=ROOT / "data/attestations.csv"):
    errors = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as e:
        return [f"data/passages.json is not valid JSON: {e}"]
    with open(csv_path, encoding="utf-8-sig", newline="") as f:
        clips = {r["id"]: r["clip"] for r in csv.DictReader(f)}
    for id_, p in data.items():
        def bad(msg): errors.append(f"Passage {id_}: {msg}")
        if id_ not in clips: bad("there is no entry with this id"); continue
        try:
            clip = clips[id_]
            want = {"clip_size", "words", "parts", "show"} if clip else {"parts"}
            if set(p) != want: bad("expected " + ", ".join(sorted(want)) + (" (the entry has a clip)" if clip else " (the entry has no clip)")); continue
            if clip and (ROOT / clip).is_file() and jpeg_size(ROOT / clip) != p["clip_size"]:
                bad("clip_size does not match the clip; if the clip was cut again, the word boxes must change too")
            found = {}
            for part in p["parts"]:
                if set(part) != {"label", "lines", "translation"}: bad("a part needs label, lines and translation"); continue
                if not part["lines"] or not part["translation"].strip(): bad("a part has no lines or no translation")
                for line in part["lines"]:
                    for cat, word in re.findall(r"\{(\w+):([^{}]+)\}", line):
                        found[cat] = found.get(cat, 0) + 1
                    n = re.sub(r"\{[^{}]*\}|\[\+\]", "", line).count("+")
                    if n: found["cross"] = found.get("cross", 0) + n
                    if re.search(r"[{}]", re.sub(r"\{(\w+):([^{}]+)\}", "", line)): bad(f"unclosed or empty marking in: {line}")
            if not set(found) - {"cross"}: bad("no key word is marked")
            for cat in sorted(set(found) | set(p.get("words", {}))):
                if cat not in CATS: bad(f"unknown category '{cat}', expected one of: {', '.join(CATS)}")
                if clip and found.get(cat, 0) != len(p["words"].get(cat, [])): bad(f"'{cat}' is marked {found.get(cat, 0)} times in the transcription but has {len(p['words'].get(cat, []))} boxes")
            if not clip: continue
            W, H = p["clip_size"]
            total = sum(len(x["lines"]) for x in p["parts"])
            if not p["show"]: bad("show is empty")
            for o in p["show"]:
                x, y, w, h = o["box"]
                if min(x, y) < 0 or min(w, h) <= 0 or x + w > W or y + h > H: bad("a 'show' box falls outside the clip")
                if not o["lines"] or not all(0 <= i < total for i in o["lines"]): bad("'show' names a line that does not exist")
            for cat, boxes in p["words"].items():
                for x, y, w, h in boxes:
                    if min(x, y) < 0 or min(w, h) <= 0 or x + w > W or y + h > H: bad(f"a '{cat}' box falls outside the clip")
        except (TypeError, ValueError, KeyError, AttributeError) as e:
            bad(f"wrong structure ({type(e).__name__}: {e})")
    return errors
if __name__ == "__main__":
    e = check() + check_passages()
    print("\n".join(e) if e else "All checks passed.")
    sys.exit(bool(e))

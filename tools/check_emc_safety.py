"""Safety check for the generated Goety EMC JSON — run before every build.

    python3 tools/check_emc_safety.py

Exit 1 when a conversion ingredient uses an *aggregate* tag, i.e. a tag that
groups several materials whose no-add-on EMC values differ. ProjectE's
TagMapper links `tag <-> member` for every tag a conversion references, so such
a tag drags the cheapest member's value onto every other member. That is the
0.1.0 bug class that turned `netherite_ingot` into 1 EMC in the Theurgy add-on;
the Goety generator replaces those tags with one representative item
(`TAG_REPLACEMENT` in `tools/generate_emc.py`). This check guards the generated
JSON so a new wide tag cannot come back silently.

How a tag is judged
  - members are resolved from the cell's server jars (mods + libraries), so
    `c:ingots` expands to the real item list;
  - the no-add-on dump (`_work/emc-four-20261105/dumps-sisters/`) gives each
    member's baseline value. A tag is unsafe when two or more members have
    *different known* values: removing the tag is then observable.
  - an unresolved tag whose name is a known aggregate root (`forge:ingots`,
    `c:gems`, ...) is unsafe by name. This is also what the injected
    `forge:ingots` test exercises: the 1.21.1 cells spell it `c:ingots`, so the
    name rule must catch the 1.20.1 spelling too.

The dumps and server jars are optional. Without them the value comparison is
skipped, the name rule still runs, and the OK line says what was checked.
`--inject-tag forge:ingots` adds one synthetic conversion with that tag (the
brief's deliberate-mixing test) without touching the JSON on disk.

    python3 tools/check_emc_safety.py --inject-tag forge:ingots   # exit 1
"""

import argparse
import glob
import json
import os
import re
import sys
import zipfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))
WORK = os.path.join(ROOT, "..", "_work", "emc-four-20261105")
NS = "goety:"
MOD = "goety"
CELLS = {
    "nf": {
        "file": os.path.join(ROOT, "src", "main", "resources", "data",
                             "goety_emc", "pe_custom_conversions", "goety_emc.json"),
        "server": os.path.join(WORK, "server-goety-1211"),
        "baseline": os.path.join(WORK, "dumps-sisters", "goety-baseline-1211.json"),
    },
    "forge": {
        "file": os.path.join(ROOT, "forge-1.20.1", "src", "data",
                             "goety_emc", "pe_custom_conversions", "goety_emc.json"),
        "server": os.path.join(WORK, "server-goety-1201"),
        "baseline": os.path.join(WORK, "dumps-sisters", "goety-baseline-1201.json"),
    },
}
TAG_DIRS = ("tags/item", "tags/items")
# Root tags that group several materials. A leaf tag (`c:ingots/iron`) is one
# material and is allowed; these roots are not.
AGGREGATE = re.compile(
    r"^(?:forge|c):(?:ingots|nuggets|gems|ores|raw_materials|bones|glass|seeds|"
    r"mushrooms|dusts|storage_blocks|rods|dyes|crops|tools|armors|swords|axes|"
    r"pickaxes|shovels|hoes|shears|shields|bows|crossbows|fishing_rods|tridents|"
    r"maces)$")


def load_tags(jars):
    tags = {}
    for jar in jars:
        try:
            z = zipfile.ZipFile(jar)
        except Exception:
            continue
        with z:
            for name in z.namelist():
                if not name.startswith("data/") or not name.endswith(".json"):
                    continue
                parts = name.split("/")
                if len(parts) < 5 or parts[2] != "tags":
                    continue
                if "/".join(parts[2:4]) not in TAG_DIRS:
                    continue
                try:
                    doc = json.loads(z.read(name))
                except Exception:
                    continue
                tid = f"{parts[1]}:{'/'.join(parts[4:])[:-5]}"
                ent = tags.setdefault(tid, [])
                if doc.get("replace"):
                    ent.clear()
                for v in doc.get("values", []):
                    if isinstance(v, dict):
                        v = v.get("id")
                    if isinstance(v, str):
                        ent.append(v)
    return tags


def resolve(tid, tags, seen=None):
    seen = seen or set()
    if tid in seen:
        return set()
    seen.add(tid)
    out = set()
    for e in tags.get(tid, []):
        if e.startswith("#"):
            out |= resolve(e[1:], tags, seen)
        else:
            out.add(e)
    return out


def baseline_values(path):
    """plain item -> value from a no-add-on dump (1.21.1 list or 1.20.1 dict)."""
    if not os.path.exists(path):
        return None
    data = json.load(open(path, encoding="utf-8"))
    out = {}
    if isinstance(data, list):
        for r in data:
            if r.get("data") is None and "{" not in r["item"] and "[" not in r["item"]:
                out.setdefault(r["item"], int(r["emc"]))
    else:
        for k, v in data.items():
            if "{" not in k and "[" not in k:
                out.setdefault(k, int(v))
    return out


def tags_in(doc, cell):
    out = set()
    for group in doc.get("groups", {}).values():
        for conv in group.get("conversions", []):
            if cell == "nf":
                for ing in conv.get("ingredients", []):
                    if "tag" in ing:
                        out.add(ing["tag"])
            else:
                for key in conv.get("ingredients", {}):
                    if key.startswith("#"):
                        out.add(key[1:])
    return out


def fixed_values(doc, cell):
    before = doc["values"]["before"]
    if cell == "nf":
        return {e["id"]: int(e["emc_value"]) for e in before}
    return {k: int(v) for k, v in before.items()}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--inject-tag", action="append", default=[],
                    help="add a synthetic conversion using this tag (deliberate-mixing test)")
    ap.add_argument("--skip-tag-values", action="store_true",
                    help="only run the name rule (no dumps)")
    args = ap.parse_args()
    problems = []
    checked_tags = 0
    valued_tags = 0

    for cell, cfg in CELLS.items():
        if not os.path.exists(cfg["file"]):
            problems.append(f"{cell}: missing generated file {cfg['file']}")
            continue
        doc = json.load(open(cfg["file"], encoding="utf-8"))
        try:
            values = fixed_values(doc, cell)
        except (KeyError, TypeError):
            problems.append(f"{cell}: values.before is missing or malformed")
            values = {}
        for key, value in values.items():
            if not key.startswith(NS):
                problems.append(f"{cell}: fixed value {key!r} is outside the {NS} namespace")
            if "{" in key or "[" in key or key.count(":") != 1:
                problems.append(f"{cell}: fixed value key {key[:60]!r} is not addressable")
            if value <= 0:
                problems.append(f"{cell}: fixed value {key} must be a positive int")

        used = tags_in(doc, cell)
        used |= set(args.inject_tag)
        if not used:
            print(f"{cell}: {len(values)} fixed values, no conversion tag ingredients")
            continue
        srv = cfg["server"]
        jars = (sorted(glob.glob(os.path.join(srv, "mods", "*.jar")))
                + sorted(glob.glob(os.path.join(srv, "libraries", "**", "*.jar"),
                                  recursive=True)))
        tags = load_tags(jars) if jars else {}
        base = None if args.skip_tag_values else baseline_values(cfg["baseline"])
        for tag in sorted(used):
            checked_tags += 1
            members = resolve(tag, tags)
            if not members:
                if AGGREGATE.match(tag):
                    problems.append(f"{cell}: aggregate tag {tag} (unresolved name rule)")
                continue
            if base is None:
                continue
            known = {m: base[m] for m in members if m in base}
            if len(set(known.values())) > 1:
                valued_tags += 1
                sample = ", ".join(f"{m}={v}" for m, v in sorted(known.items())[:4])
                problems.append(
                    f"{cell}: aggregate tag {tag} has {len(known)} valued members "
                    f"with different values ({sample}); replace it with one representative")
        print(f"{cell}: {len(values)} fixed values, {len(used)} tag ingredients, "
              f"{len(tags)} tag files, "
              f"baseline {'present' if base is not None else 'missing'}")

    if problems:
        print("\nFAIL")
        for p in problems:
            print(" -", p)
        return 1
    print(f"\nOK: no aggregate tag in the conversion ingredients "
          f"({checked_tags} tags checked, {valued_tags} with differing member values)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Generate the ProjectE custom-conversion JSON for both cells.

    NeoForge 1.21.1 (ProjectE PE1.1.0):
        src/main/resources/data/biomes_o_plenty_emc/pe_custom_conversions/biomes_o_plenty_emc.json
    Forge 1.20.1 (ProjectE PE1.0.1):
        forge-1.20.1/src/data/biomes_o_plenty_emc/pe_custom_conversions/biomes_o_plenty_emc.json

The value table below is the single source for both cells. NF_ONLY ids are written to the
NeoForge file only; FORGE_ONLY ids to the Forge file only. Ids were taken from the release
jars (BiomesOPlenty-neoforge-1.21.1-21.1.0.14 and BiomesOPlenty-forge-1.20.1-19.0.0.96)
with kuronami-mods/tools/emc_survey.py.

Only primitives are written here: items with no recipe (loot, plants, structure stone).
Everything crafted from them -- planks, stairs, slabs, doors, boats, signs, the wood
families, the sandstone families, salt and brimstone blocks, tools and armour -- is derived
by ProjectE. Values follow the vanilla item each primitive stands in for, and every
primitive that a BoP recipe turns into a vanilla item is priced so that recipe cannot lower
the vanilla value (white_dye, magenta_dye, red_dye, brown_dye, green_dye, rabbit stew,
mossy stone bricks, tnt, wheat seeds).

Already valued by ProjectE through a vanilla tag, so NOT written here: the 24 log ids
(#minecraft:logs = 32; BoP adds its log types to #minecraft:logs_that_burn and
#minecraft:overworld_natural_logs), the leaves, the saplings, the flowers
(#minecraft:small_flowers = 16, #minecraft:tall_flowers = 32) and glowshroom / toadstool
(ProjectE's mushroom tag value 32; #c:mushrooms on 1.21.1). The baseline server dump
(add-on absent) shows each of them already carrying a value; the dump evidence is recorded
in VALUE_DECISION.md.

Deliberately NOT valued (no line below):
- webbing: drops only to shears, one item per covered face (like glow lichen), and has no
  vanilla item to price it against; hanging_cobweb (cobweb, 12) carries the web value.
- cattail: one cattail makes 2 brown_dye, so brown_dye (64) survives only if cattail is at
  least 128; a swamp plant at 128 is not defensible, so it is left without EMC.
- small_rose_quartz_bud / medium_rose_quartz_bud / large_rose_quartz_bud /
  rose_quartz_cluster: generated in the world only (BoP has no budding block for them).
  ProjectE leaves the matching vanilla amethyst buds and cluster unvalued, so these follow
  it; rose_quartz_chunk carries the value.
- glowshroom_block / toadstool_block: bone meal on a glowshroom or toadstool grows a huge
  mushroom of 8-9 cap blocks, and silk touch collects them, so any value prints EMC.
  ProjectE leaves the vanilla mushroom blocks unvalued for the same reason.
- bop_icon: creative-only logo item with no survival source in the jar.

Usage: python3 tools/generate_emc.py [--check]
"""

import argparse
import json
import os
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))
MODID = "biomes_o_plenty_emc"
REL = os.path.join("data", MODID, "pe_custom_conversions", f"{MODID}.json")
OUT_NF = os.path.join(ROOT, "src", "main", "resources", REL)
OUT_FORGE = os.path.join(ROOT, "forge-1.20.1", "src", REL)

NF_ONLY = "nf"  # written to the NeoForge 1.21.1 file only
FORGE_ONLY = "forge"  # written to the Forge 1.20.1 file only

# (suffix, emc, cells, reason). cells: None = both, NF_ONLY = 1.21.1 only,
# FORGE_ONLY = 1.20.1 only.
VALUES = [
    # Wood is NOT listed. On both cells Biomes O' Plenty adds its log types to
    # #minecraft:logs_that_burn and #minecraft:overworld_natural_logs, so ProjectE's
    # #minecraft:logs value (32) already reaches all 24 logs (12 types + stripped) and
    # derives planks/wood/stairs from them. The baseline server dump (add-on absent)
    # shows every one of them at 32. Writing them again would only restate tag values.
    # Sand. vanilla sand is 1; the BoP tnt recipe (5 gunpowder + 4 sand) then still derives
    # 964, the same value the vanilla recipe gives, so tnt never moves.
    ("black_sand", 1, None, "vanilla sand (1); tnt stays at 964"),
    ("orange_sand", 1, None, "vanilla sand (1); tnt stays at 964"),
    ("white_sand", 1, None, "vanilla sand (1); tnt stays at 964"),
    # Rock and structure stone
    ("brimstone", 4, None, "nether rock band (basalt/tuff 4); bricks, bud and cluster derive"),
    ("dried_salt", 4, None, "salt crust, gravel/flint band (4)"),
    ("thermal_calcite", 32, None, "calcite (32)"),
    ("thermal_calcite_vent", 32, None, "calcite (32); vent variant of the same stone"),
    ("unmapped_end_stone", 1, None, "end_stone (1); 4 end_stone + a null bucket -> 4 of these"),
    # Blocks
    ("origin_grass_block", 1, None,
     "vanilla grass_block (1); it spreads onto dirt like grass, so it must not sit above dirt"),
    ("glowing_moss_block", 12, None, "moss_block (12)"),
    ("glowing_moss_carpet", 8, None, "vanilla moss_carpet (8); no BoP recipe makes it"),
    ("flesh", 16, None,
     "4 rotten_flesh (32) + blood bucket -> 1 costs 128; 16 keeps the craft a loss and "
     "stays below rotten_flesh so the block never prints"),
    ("porous_flesh", 16, None, "flesh variant, mined only"),
    ("null_block", 16, None, "silk-touch only decorative block"),
    ("anomaly", 16, None, "silk-touch only decorative block"),
    ("spider_egg", 16, None, "silk-touch only decorative block"),
    ("wispjelly", 16, None, "silk-touch only decorative block"),
    ("barnacles", 16, None, "silk-touch only, pickaxe"),
    ("pus_bubble", 16, None, "silk-touch only decorative block"),
    ("hanging_cobweb", 12, None, "cobweb (12); always drops one"),
    ("rose_quartz_chunk", 32, None, "amethyst shard (32)"),
    # Plants. glowshroom and toadstool are NOT listed: ProjectE's mushroom tag value (32)
    # already covers both on 1.21.1 and 1.20.1 (verified in the baseline server dump).
    # Restating them adds nothing and risks a mapper-time warning.
    ("clover", 4, None, "vanilla pink_petals (4); the same 1-4 petal shears loot"),
    ("white_petals", 16, None,
     "one white_petals makes one white_dye (16), so the flower cannot be cheaper"),
    ("wildflower", 10, None, "one wildflower makes one magenta_dye (10)"),
    ("waterlily", 16, None, "one waterlily makes one red_dye (16); lily pad band"),
    ("huge_lily_pad", 16, None, "vanilla lily pad (16)"),
    ("sprout", 16, None, "without silk drops wheat_seeds (16)"),
    ("tiny_cactus", 8, None, "smelts into green_dye (8)"),
    ("enderphyte", 1, None, "plant band (1); algal_end_stone input"),
    ("eyebulb", 8, None, "two-block plant, drops one"),
    ("huge_clover_petal", 2, None, "grass/petal band; BoP compost chance 0.5 would otherwise make bone meal"
     " cheaper than the vanilla leaf/grass route (1 x 21 = 21), so 2 x 13 = 26)"),
    ("dead_branch", 8, None, "without shears drops up to 2 sticks (4 each)"),
    ("barley", 2, None, "grass/petal band; BoP compost chance 0.5 would otherwise make bone meal"
     " cheaper than the vanilla leaf/grass route (1 x 21 = 21), so 2 x 13 = 26)"),
    ("bramble", 1, None, "bush band (1)"),
    ("bramble_leaves", 1, None, "leaves (1)"),
    ("bush", 2, None, "grass/petal band; BoP compost chance 0.5 would otherwise make bone meal"
     " cheaper than the vanilla leaf/grass route (1 x 21 = 21), so 2 x 13 = 26)"),
    ("dead_grass", 2, None, "grass/petal band; BoP compost chance 0.5 would otherwise make bone meal"
     " cheaper than the vanilla leaf/grass route (1 x 21 = 21), so 2 x 13 = 26)"),
    ("desert_grass", 2, None, "grass/petal band; BoP compost chance 0.5 would otherwise make bone meal"
     " cheaper than the vanilla leaf/grass route (1 x 21 = 21), so 2 x 13 = 26)"),
    ("dune_grass", 2, None, "grass/petal band; BoP compost chance 0.5 would otherwise make bone meal"
     " cheaper than the vanilla leaf/grass route (1 x 21 = 21), so 2 x 13 = 26)"),
    ("high_grass", 2, None, "grass/petal band; BoP compost chance 0.5 would otherwise make bone meal"
     " cheaper than the vanilla leaf/grass route (1 x 21 = 21), so 2 x 13 = 26)"),
    ("hair", 1, None, "grass band (1)"),
    ("null_leaves", 1, None, "leaves (1)"),
    ("null_plant", 1, None, "grass band (1)"),
    ("reed", 2, None, "grass/petal band; BoP compost chance 0.5 would otherwise make bone meal"
     " cheaper than the vanilla leaf/grass route (1 x 21 = 21), so 2 x 13 = 26)"),
    ("sea_oats", 1, None, "grass band (1)"),
    ("tundra_shrub", 2, None, "grass/petal band; BoP compost chance 0.5 would otherwise make bone meal"
     " cheaper than the vanilla leaf/grass route (1 x 21 = 21), so 2 x 13 = 26)"),
    ("watergrass", 2, None, "grass/petal band; BoP compost chance 0.5 would otherwise make bone meal"
     " cheaper than the vanilla leaf/grass route (1 x 21 = 21), so 2 x 13 = 26)"),
    # Vines
    ("flesh_tendons", 8, None, "vine (8)"),
    ("glowworm_silk", 32, None,
     "hanging silk strand; also a BoP armour trim material, so it prices like the"
     " plant-fibre trim tier (sugar cane 32) rather than a plain vine (8)"),
    ("lumaloop", 8, None, "hanging vine (8)"),
    ("spanish_moss", 8, None, "vine (8)"),
    ("willow_vine", 8, None, "vine (8); mossy stone bricks from stone bricks stay 9"),
    # Music disc: the all-biomes advancement reward, so it is obtainable in survival.
    # PE1.1.0 has no #minecraft:music_discs value; PE1.0.1 has (2048), hence NeoForge only.
    ("music_disc_wanderer", 2048, NF_ONLY, "ProjectE disc band (2048)"),
    # 1.20.1 only: the recipe is 3 piles -> 3 piles (self-referential), so ProjectE cannot
    # derive it. 1.21.1 reads 3 leaves -> 3 piles and derives 1 on its own.
    ("orange_maple_leaf_pile", 1, FORGE_ONLY,
     "3 leaves -> 3 piles cannot be derived from the 1.20.1 self-referential recipe"),
    ("red_maple_leaf_pile", 1, FORGE_ONLY,
     "3 leaves -> 3 piles cannot be derived from the 1.20.1 self-referential recipe"),
    ("yellow_maple_leaf_pile", 1, FORGE_ONLY,
     "3 leaves -> 3 piles cannot be derived from the 1.20.1 self-referential recipe"),
]

# Forge 1.20.1 values that differ from the table, with the reason.
FORGE_OVERRIDES = {}


def entries(cell: str) -> list[tuple[str, int]]:
    rows = [(s, v) for s, v, c, _ in VALUES if c is None or c == cell]
    if cell == "forge":
        rows = [(s, FORGE_OVERRIDES.get(s, (v,))[0]) for s, v in rows]
    return rows


def nf_doc() -> dict:
    return {
        "comment": "EMC for Biomes O' Plenty (NeoForge 1.21.1, ProjectE PE1.1.0). "
                   "Hand-set primitives only; ProjectE derives the rest from recipes.",
        "values": {
            "before": [
                {"type": "projecte:item", "emc_value": v, "id": f"biomesoplenty:{s}"}
                for s, v in entries("nf")
            ]
        },
    }


def forge_doc() -> dict:
    return {
        "comment": "EMC for Biomes O' Plenty (Forge 1.20.1, ProjectE PE1.0.1). "
                   "Hand-set primitives only; ProjectE derives the rest from recipes.",
        "values": {"before": {f"biomesoplenty:{s}": v for s, v in entries("forge")}},
    }


def check() -> list[str]:
    errors = []
    names = [s for s, *_ in VALUES]
    if len(names) != len(set(names)):
        errors.append("duplicate id in VALUES")
    for s, v, c, why in VALUES:
        if type(v) is not int or v <= 0:
            errors.append(f"{s}: value must be a positive int")
        if c not in (None, NF_ONLY, FORGE_ONLY) or not why:
            errors.append(f"{s}: bad cell marker or missing reason")
    forbidden = {
        "webbing", "cattail", "bop_icon",
        "small_rose_quartz_bud", "medium_rose_quartz_bud", "large_rose_quartz_bud",
        "rose_quartz_cluster",
    }
    if forbidden & set(names):
        errors.append(f"excluded ids were valued: {sorted(forbidden & set(names))}")
    return errors


def write(path: str, doc: dict) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, indent=2)
        f.write("\n")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="validate the table, write nothing")
    args = ap.parse_args()
    errors = check()
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    if args.check:
        print(f"ok: {len(entries('nf'))} NeoForge ids, {len(entries('forge'))} Forge ids")
        return
    write(OUT_NF, nf_doc())
    write(OUT_FORGE, forge_doc())
    for path in (OUT_NF, OUT_FORGE):
        with open(path, encoding="utf-8") as f:
            json.load(f)
    print(f"wrote {len(entries('nf'))} ids -> {os.path.relpath(OUT_NF, ROOT)}")
    print(f"wrote {len(entries('forge'))} ids -> {os.path.relpath(OUT_FORGE, ROOT)}")


if __name__ == "__main__":
    main()

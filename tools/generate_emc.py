"""Generate the ProjectE custom-conversion JSON for both cells.

    NeoForge 1.21.1 (ProjectE PE1.1.0):
        src/main/resources/data/goety_emc/pe_custom_conversions/goety_emc.json
    Forge 1.20.1 (ProjectE PE1.0.1):
        forge-1.20.1/src/data/goety_emc/pe_custom_conversions/goety_emc.json

Ids were taken from the release jars (goety-3.2.2, goety-2.5.60.3) with
kuronami-mods/tools/emc_survey.py (goety_1211: PRIM 126 / INFUSE 223 / ? 74;
goety_1201: PRIM 131 / INFUSE 216 / ? 63).

Only primitives + needed seeds are written as values.before: items with no
(non-vanilla) recipe whose value ProjectE cannot derive. Everything crafted
from them via vanilla recipes is derived by ProjectE. Non-vanilla products
(goety:ritual / goety:cursed_infuser_recipes / goety:cauldron / goety:brazier)
are transcribed as groups conversions from the jars' recipe files (Powah model:
every output equals the sum of its ingredients, so no route can print).

Already-valued ids (60 on 1.21.1, 69 on 1.20.1) are left unwritten: they
already carry a value via vanilla tags (#minecraft:logs etc.). The full list
is recorded in VALUE_DECISION.md.

Deliberately NOT valued:
- GEAR (39/41 ids: tools/weapons/armour incl. cursed knight/paladin, dark,
  black iron sets): stateful items; skipped like Hexerei's witch armour.
  If the player can craft them from EMC materials via vanilla recipes
  ProjectE derives the value automatically.
- ORE_BLOCK goety:jade_ore: the drop (goety:jade) carries the value instead.
- SKIP (spawn eggs, buckets, technical): no survival EMC.
- '?' ids that are never an ingredient/activation of any transcription
  (doors, lanterns, directed blocks, unused discs, bottles etc.): evidence-
  free, unvalued per the Hexerei rule.
- The 4 alternate recipes requiring another mod
  (bosses_of_mass_destruction:void_thorn / ancient_anima,
  twilightforest:fortification_scepter, cataclysm:monstrous_horn):
  not transcribed whole (their base recipes produce the same output). The
  output still gets a conversion from its base recipe.

Usage: python3 tools/generate_emc.py [--check]
Requires: /tmp/emc_four_jars/goety-3.2.2.jar (re-fetch per BRIEF_goety.md if missing)
"""

import argparse
import json
import os
import sys
import zipfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))
MODID = "goety_emc"
REL = os.path.join("data", MODID, "pe_custom_conversions", f"{MODID}.json")
OUT_NF = os.path.join(ROOT, "src", "main", "resources", REL)
OUT_FORGE = os.path.join(ROOT, "forge-1.20.1", "src", REL)

JAR_NF = "/tmp/emc_four_jars/goety-3.2.2.jar"
JAR_FORGE = "/tmp/emc_four_jars/goety-2.5.60.3.jar"

NF_ONLY = "nf"  # written to the NeoForge 1.21.1 file only
FORGE_ONLY = "forge"  # written to the Forge 1.20.1 file only

# (suffix, emc, cells, reason). cells: None = both, NF_ONLY = 1.21.1 only,
# FORGE_ONLY = 1.20.1 only. First-pass coarse values on vanilla anchors
# (ProjectE defaults.json: coin/stone 1, basalt 4, clay 16, vine 8, stone
# block 32, emerald/diamond derived high, disc/nametag 192). Estimate
# reasons are marked ESTIMATE in VALUE_DECISION.md.
VALUES = [
    # Plants, grasses and fungus (loot / mined self-drop).
    ("berserk_fungus", 16, None, "barter loot food (16) ESTIMATE"),
    ("chorus_blossom_vines", 8, None, "vine band (8)"),
    ("chorus_blossom_vines_pruned", 8, None, "vine band (8)"),
    ("chorus_fern", 1, None, "plant band (1)"),
    ("chorus_fern_sprout", 1, None, "plant band (1)"),
    ("chorus_sprout", 1, None, "plant band (1)"),
    ("chorus_stalk", 8, None, "bamboo/stalk band (8) ESTIMATE"),
    ("chorus_tall_grass", 1, None, "plant band (1)"),
    ("chorus_vine", 8, None, "vine band (8)"),
    ("end_grass", 1, None, "plant band (1)"),
    ("end_grass_sprout", 1, None, "plant band (1)"),
    ("end_growth_vines", 8, None, "vine band (8)"),
    ("henbane_flower", 16, None, "small flower band (16)"),
    ("henbane_seeds", 16, None, "wheat seed band (16)"),
    ("large_chorus_fern", 1, None, "plant band (1)"),
    ("large_chorus_stalk", 8, None, "bamboo/stalk band (8) ESTIMATE"),
    ("nightshade_blossom", 16, None, "small flower band (16)"),
    ("nightshade_seeds", 16, None, "wheat seed band (16)"),
    ("sienna_fern", 1, None, "plant band (1)"),
    ("sienna_grass", 1, None, "plant band (1)"),
    ("tall_end_grass", 1, None, "plant band (1)"),
    ("windswept_dead_bush", 1, None, "dead bush band (1)"),
    # snap_fungus is deliberately not written: the host recipe snap_warts_fungus
    # (1 snap_fungus -> 4 snap_warts) would make ProjectE lower snap_warts from
    # its baseline 280 (4 crimson + 4 warped fungus + nether wart) to 4, taking
    # an existing value away. The baseline leaves snap_fungus itself unvalued,
    # so the add-on keeps it that way.
    ("firethorn_berries", 16, None, "berries band (16)"),
    ("spider_egg", 16, None, "egg band (16) ESTIMATE"),
    # End stone family.
    ("cobbled_end_stone", 1, None, "cobble band (1)"),
    ("cobbled_siltstone", 1, None, "cobble band (1)"),
    ("end_basalt", 4, None, "basalt band (4)"),
    ("end_limestone_growth", 4, None, "basalt/stone band (4) ESTIMATE"),
    ("end_mud", 1, None, "mud/dirt band (1)"),
    ("end_rock", 1, None, "stone band (1)"),
    ("end_soil", 1, None, "dirt band (1)"),
    ("void_major_spread", 4, None, "basalt/stone band (4) ESTIMATE"),
    # Mined blocks / chests / anvils (self-drops).
    ("chipped_dark_anvil", 1024, None, "anvil band chipped ESTIMATE"),
    ("damaged_dark_anvil", 512, None, "anvil band damaged ESTIMATE"),
    ("crypt_chest", 64, None, "chest band (8 planks = 64)"),
    ("lofty_chest", 64, None, "chest band (64)"),
    ("crypt_bookshelf", 128, None, "bookshelf band (128) ESTIMATE"),
    ("crypt_urn", 16, None, "pot/flowerpot band (16) ESTIMATE"),
    ("crystal_ball", 256, None, "prismarine shard band (256)"),
    ("gold_trapdoor", 256, None, "iron trapdoor band (256) ESTIMATE"),
    ("night_beacon", 4096, None, "beacon band (4096) ESTIMATE"),
    ("pithos", 16, None, "pot band (16) ESTIMATE"),
    ("sculptured_statue", 32, None, "stone block band (32)"),
    ("sculptured_statue_1", 32, None, "stone block band (32)"),
    ("sculptured_statue_2", 32, None, "stone block band (32)"),
    ("sculptured_statue_3", 32, None, "stone block band (32)"),
    ("sculptured_statue_4", 32, None, "stone block band (32)"),
    ("sculptured_statue_5", 32, None, "stone block band (32)"),
    ("sculptured_statue_6", 32, None, "stone block band (32)"),
    ("sculptured_statue_7", 32, None, "stone block band (32)"),
    ("sculptured_statue_8", 32, None, "stone block band (32)"),
    ("tall_skull", 256, None, "skull band (256): goety:skulls tag member, anchor minecraft:skeleton_skull 256"),
    ("weathered_dark_oak_fence", 32, None, "fence band (32) ESTIMATE"),
    ("weathered_oak_fence", 32, None, "fence band (32) ESTIMATE"),
    ("spider_sac", 16, None, "string band raises (16) ESTIMATE"),
    # Drops / trinkets / loot.
    # 1 scroll -> 3 paper (host recipe paper_from_research_scroll, priced at
    # the cheapest #goety:research_scrolls member). At 16 that recipe made
    # vanilla paper 5; 96 = 3 x paper 32 keeps the vanilla value.
    ("buried_scroll", 96, None, "3 paper band (96)"),
    ("floral_scroll", 96, None, "3 paper band (96)"),
    ("front_scroll", 96, None, "3 paper band (96)"),
    ("haunting_scroll", 96, None, "3 paper band (96)"),
    ("mistral_scroll", 96, None, "3 paper band (96)"),
    ("ravaging_scroll", 96, None, "3 paper band (96)"),
    ("warred_scroll", 96, None, "3 paper band (96)"),
    ("refuse_bottle", 16, None, "bottle band (16)"),
    ("grave_dust", 16, None, "clay ball band (16) ESTIMATE; ingredient"),
    ("raging_matter", 64, None, "barter material band (64) ESTIMATE"),
    ("feet_of_frog", 32, None, "rotten flesh band (32)"),
    ("venomous_fang", 32, None, "fang/bone fragment (32) ESTIMATE"),
    ("treasure_pouch", 128, None, "apple band (128) ESTIMATE"),
    ("withered_manuscript", 32, None, "book band (32)"),
    ("crypt_key", 128, NF_ONLY, "key band (128) ESTIMATE; 1.21.1 only"),
    ("gale_key", 128, NF_ONLY, "key band (128) ESTIMATE; 1.21.1 only"),
    ("ominous_crypt_key", 128, NF_ONLY, "key band (128) ESTIMATE; 1.21.1 only"),
    ("ominous_gale_key", 128, NF_ONLY, "key band (128) ESTIMATE; 1.21.1 only"),
    ("void_key", 128, None, "key band (128) ESTIMATE"),
    ("plushie", 128, None, "apple band (128) ESTIMATE; loot reward"),
    ("plushie_1", 128, None, "apple band (128) ESTIMATE"),
    ("plushie_2", 128, None, "apple band (128) ESTIMATE"),
    ("plushie_3", 128, None, "apple band (128) ESTIMATE"),
    ("plushie_4", 128, None, "apple band (128) ESTIMATE"),
    ("plushie_5", 128, None, "apple band (128) ESTIMATE"),
    ("plushie_6", 128, None, "apple band (128) ESTIMATE"),
    ("plushie_7", 128, None, "apple band (128) ESTIMATE"),
    ("plushie_8", 128, None, "apple band (128) ESTIMATE"),
    ("plushie_9", 128, None, "apple band (128) ESTIMATE"),
    ("plushie_10", 128, None, "apple band (128) ESTIMATE"),
    ("plushie_11", 128, None, "apple band (128) ESTIMATE"),
    ("plushie_12", 128, None, "apple band (128) ESTIMATE"),
    ("plushie_13", 128, None, "apple band (128) ESTIMATE"),
    ("plushie_14", 128, None, "apple band (128) ESTIMATE"),
    ("plushie_15", 128, None, "apple band (128) ESTIMATE"),
    # Music discs. 1.20.1 Forge: host adds all 9 to #minecraft:music_discs,
    # which PE1.0.1 values at 2048, so no hand value (double definition).
    # 1.21.1 NeoForge: host adds them to #c:music_discs only, and PE1.1.0
    # has no #minecraft:music_discs / #c:music_discs entry, so they are left
    # unvalued without a hand value; see VERIFY.md for the 1211-only gap.
    ("music_disc_apostle", 2048, NF_ONLY, "boss disc drop; 1.21.1 c:music_discs unvalued by PE1.1.0, priced at 1.20.1 tag 2048"),
    ("music_disc_crone", 2048, NF_ONLY, "boss disc drop; 1.21.1 c:music_discs unvalued by PE1.1.0, priced at 1.20.1 tag 2048"),
    ("music_disc_enderman", 2048, NF_ONLY, "boss disc drop; 1.21.1 c:music_discs unvalued by PE1.1.0, priced at 1.20.1 tag 2048"),
    ("music_disc_heresiarch", 2048, NF_ONLY, "boss disc drop; 1.21.1 c:music_discs unvalued by PE1.1.0, priced at 1.20.1 tag 2048"),
    ("music_disc_keeper", 2048, NF_ONLY, "boss disc drop; 1.21.1 c:music_discs unvalued by PE1.1.0, priced at 1.20.1 tag 2048"),
    ("music_disc_rm", 2048, NF_ONLY, "boss disc drop; 1.21.1 c:music_discs unvalued by PE1.1.0, priced at 1.20.1 tag 2048"),
    ("music_disc_skull_lord", 2048, NF_ONLY, "boss disc drop; 1.21.1 c:music_discs unvalued by PE1.1.0, priced at 1.20.1 tag 2048"),
    ("music_disc_vizier", 2048, NF_ONLY, "boss disc drop; 1.21.1 c:music_discs unvalued by PE1.1.0, priced at 1.20.1 tag 2048"),
    ("music_disc_wither_necromancer", 2048, NF_ONLY, "boss disc drop; 1.21.1 c:music_discs unvalued by PE1.1.0, priced at 1.20.1 tag 2048"),
    # '?' seeds: items that appear as an INFUSE ingredient or activation.
    # First-pass coarse values; every number here is an estimate.
    ("ectoplasm", 256, None, "core ritual reagent ESTIMATE"),
    ("shadow_essence", 256, None, "core ritual reagent ESTIMATE"),
    ("spirit_fabric", 64, None, "wool band raises (64) ESTIMATE"),
    ("unholy_blood", 128, None, "blood band (128) ESTIMATE"),
    ("void_echo", 1024, None, "echo shard band (1024) ESTIMATE"),
    ("void_block", 32, None, "stone block band (32) ESTIMATE"),
    ("void_eye", 512, None, "eye of ender band (512) ESTIMATE"),
    ("soul_ruby", 256, None, "gem band (256) ESTIMATE"),
    ("soul_bolt_focus", 256, None, "focus band (256) ESTIMATE"),
    ("ominous_orb", 128, None, "orb band (128) ESTIMATE"),
    ("redstone_golem_skull", 32, None, "skull band (32) ESTIMATE"),
    ("shrouded_blueprint", 128, None, "blueprint band (128) ESTIMATE"),
    ("crone_hat", 128, None, "witch hat band (128) ESTIMATE"),
    ("cryptic_eye", 128, None, "eye band (128) ESTIMATE"),
    ("freezing_lamp", 128, None, "lamp band (128) ESTIMATE"),
    ("malefic_helm", 512, FORGE_ONLY, "helm band (512) ESTIMATE; 1.20.1 '?'"),
    ("jade", 512, None, "ore gem band (512) ESTIMATE"),
]

GEAR = {
    "black_iron_boots", "black_iron_chestplate", "black_iron_helmet",
    "black_iron_leggings", "blade_of_ender", "bonehead_hammer",
    "cursed_knight_boots", "cursed_knight_chestplate", "cursed_knight_helmet",
    "cursed_knight_leggings", "cursed_paladin_boots", "cursed_paladin_chestplate",
    "cursed_paladin_helmet", "cursed_paladin_leggings", "dark_axe",
    "dark_boots", "dark_chestplate", "dark_helmet", "dark_hoe",
    "dark_leggings", "death_scythe", "eerie_pickaxe",
    "graverobber_shovel", "great_hammer", "hungry_dagger",
    "hunters_bow", "philosophers_mace", "rampaging_axe",
}

GROUP_NAME = "goety_ritual"
GROUP_COMMENT = (
    "Goety's ritual, cursed infuser, cauldron and brazier recipes, which ProjectE "
    "cannot derive. Each conversion is transcribed at the sum of its ingredients "
    "(activation item included, take_with container excluded), so no route here is "
    "a source of EMC. Alternate recipes requiring another mod are not transcribed."
)

INFUSE_TYPES = {
    "goety:ritual", "goety:cursed_infuser_recipes", "goety:cauldron",
    "goety:brazier",
}

# Cheapest valued goat horn instrument (PE pregenerated 96 on both cells:
# feel/seek/ponder/sing are 96, others 192). Bare ``minecraft:goat_horn``
# (no instrument component) has no value in ``pregenerated_emc.json`` on
# either cell, so recipes that ask for it cannot derive unless the
# cheapest instrument variant is named. PE prices at the cheapest
# route, so naming one 96 variant is the price, not an estimate.
GOAT_HORN_INSTRUMENT = "minecraft:feel_goat_horn"

# Multi-item tags are never used as conversion ingredients. ProjectE's
# TagMapper links a tag to its members in both directions, so one conversion
# asking for #c:stone / #forge:tools/bows lowers every member to the tag's
# cheapest value (measured 2026-11-05: polished_granite 16 -> 1,
# mekanism:electric_bow 7492 -> 48, candles 33 -> 28). Each wide tag is
# replaced by the member with the lowest no-add-on value (tie: vanilla item
# first), measured from the cell's own test-server jars and baseline dump by
# _work/emc-four-20261105/tagrep.py. Tags absent from this map are
# single-member, entirely unvalued, or goety-only with no valued member, so
# they cannot move a non-Goety value.
TAG_REPLACEMENT = {
    "nf": {
        "c:bookshelves": "minecraft:bookshelf",
        "c:gems/emerald": "minecraft:emerald",
        "c:mushrooms": "minecraft:brown_mushroom",
        "c:raw_meat": "minecraft:beef",
        "c:sand": "minecraft:red_sand",
        "c:sandstone": "minecraft:red_sandstone",
        "c:seeds": "minecraft:beetroot_seeds",
        "c:stone": "minecraft:stone",
        "c:tools/bow": "minecraft:bow",
        "goety:ancient_plants": "minecraft:torchflower",
        "goety:boats": "minecraft:acacia_boat",
        "goety:full_blackstone_craft": "minecraft:blackstone",
        "goety:full_crag_craft": "goety:crag_bricks",
        "goety:full_highrock_craft": "goety:highrock",
        "goety:haunted_logs": "goety:haunted_log",
        "goety:hoglin_meat": "minecraft:porkchop",
        "goety:meat": "minecraft:beef",
        "goety:slab_blackstone_craft": "minecraft:blackstone_slab",
        "goety:slab_deepslate_craft": "minecraft:deepslate_brick_slab",
        "goety:slab_highrock_craft": "goety:highrock_brick_slab",
        "goety:slab_ominous_stone_craft": "goety:ominous_stone_brick_slab",
        "goety:steepable_wood": "goety:pine_wood",
        "goety:wildfire_ingredient": "minecraft:netherite_scrap",
        "minecraft:banners": "minecraft:black_banner",
        "minecraft:beds": "minecraft:black_bed",
        "minecraft:candles": "minecraft:candle",
        "minecraft:coals": "minecraft:charcoal",
        "minecraft:decorated_pot_sherds": "minecraft:angler_pottery_sherd",
        "minecraft:fishes": "minecraft:cod",
        "minecraft:leaves": "minecraft:acacia_leaves",
        "minecraft:logs": "minecraft:acacia_log",
        "minecraft:saplings": "minecraft:acacia_sapling",
        "minecraft:soul_fire_base_blocks": "minecraft:soul_sand",
        "minecraft:stone_bricks": "minecraft:chiseled_stone_bricks",
        "minecraft:terracotta": "minecraft:pink_terracotta",
        "minecraft:wart_blocks": "minecraft:nether_wart_block",
    },
    "forge": {
        "forge:bookshelves": "minecraft:bookshelf",
        "forge:gems/emerald": "minecraft:emerald",
        "forge:glass": "minecraft:black_stained_glass",
        "forge:mushrooms": "minecraft:brown_mushroom",
        "forge:raw_meat": "minecraft:beef",
        "forge:sand": "minecraft:red_sand",
        "forge:sandstone": "minecraft:chiseled_red_sandstone",
        "forge:seeds": "minecraft:beetroot_seeds",
        "forge:stone": "minecraft:stone",
        "forge:tools/bows": "minecraft:bow",
        "goety:ancient_plants": "minecraft:torchflower",
        "goety:boats": "minecraft:acacia_boat",
        "goety:full_blackstone_craft": "minecraft:blackstone",
        "goety:full_crag_craft": "goety:crag_bricks",
        "goety:full_highrock_craft": "goety:highrock",
        "goety:haunted_logs": "goety:haunted_log",
        "goety:hoglin_meat": "minecraft:porkchop",
        "goety:meat": "minecraft:beef",
        "goety:slab_blackstone_craft": "minecraft:blackstone_slab",
        "goety:slab_deepslate_craft": "minecraft:deepslate_brick_slab",
        "goety:slab_highrock_craft": "goety:highrock_brick_slab",
        "goety:slab_ominous_stone_craft": "goety:ominous_stone_brick_slab",
        "goety:steepable_wood": "goety:pine_wood",
        "goety:wildfire_ingredient": "minecraft:netherite_scrap",
        "minecraft:banners": "minecraft:black_banner",
        "minecraft:beds": "minecraft:black_bed",
        "minecraft:candles": "minecraft:candle",
        "minecraft:coals": "minecraft:charcoal",
        "minecraft:decorated_pot_sherds": "minecraft:angler_pottery_sherd",
        "minecraft:fishes": "minecraft:cod",
        "minecraft:leaves": "minecraft:acacia_leaves",
        "minecraft:logs": "minecraft:acacia_log",
        "minecraft:saplings": "minecraft:acacia_sapling",
        "minecraft:soul_fire_base_blocks": "minecraft:soul_sand",
        "minecraft:stone_bricks": "minecraft:chiseled_stone_bricks",
        "minecraft:terracotta": "minecraft:black_terracotta",
        "minecraft:wart_blocks": "minecraft:nether_wart_block",
    },
}


def _ingredient_from_doc(x: dict, repl: dict | None = None) -> tuple | None:
    """Translate one host ``ingredients`` entry to (kind, id, data).

    ``kind`` is ``item`` / ``tag`` / ``item_data``. ``data`` is the
    PE component / NBT payload for component-aware items, else ``None``.
    Returns ``None`` for entries that must be ignored.

    ``repl`` maps a wide tag to the concrete item that stands in for it
    (see ``TAG_REPLACEMENT``); a tag outside the map stays a tag.
    """
    if not isinstance(x, dict):
        return None
    if "items" in x or "components" in x:
        # NeoForge component ingredient: {"type":"neoforge:components",
        # "items":["..."], "components":{...}}.
        items = x.get("items")
        comps = x.get("components") or {}
        if isinstance(items, list) and len(items) == 1 and isinstance(comps, dict):
            potion = ((comps.get("minecraft:potion_contents") or {}).get("potion")
                      if isinstance(comps.get("minecraft:potion_contents"), dict)
                      else None)
            if isinstance(potion, str):
                return ("item_data", items[0],
                        {"minecraft:potion_contents": {"potion": potion}})
            if comps:
                return ("item_data", items[0], comps)
            return ("item", items[0], None)
        return None
    if "item" in x:
        ident = x["item"]
        nbt = x.get("nbt")
        if nbt:
            try:
                nbt_doc = json.loads(nbt)
            except Exception:
                nbt_doc = {}
            if isinstance(nbt_doc.get("Potion"), str):
                return ("item_data", ident, {"Potion": nbt_doc["Potion"]})
            return ("item", ident, None)
        if ident == "minecraft:goat_horn":
            # Bare horn is unvalued in pregenerated (only instrument
            # variants carry values); name the cheapest variant so the
            # conversion can resolve at the PE cheapest-route price.
            return ("item_data", ident,
                    {"minecraft:instrument": GOAT_HORN_INSTRUMENT})
        return ("item", ident, None)
    if "tag" in x:
        tag = x["tag"]
        if repl and tag in repl:
            return ("item", repl[tag], None)
        return ("tag", tag, None)
    return None


def load_conversions(jar: str, prefix: str, repl: dict) -> tuple[list[dict], list[str]]:
    """Read non-vanilla recipes from the host jar. Returns (conversions, skipped).

    prefix is "data/goety/recipe/" on NeoForge 1.21.1 (c: tags) and
    "data/goety/recipes/" on Forge 1.20.1 (forge: tags). The 1.21.1 jar
    ships both directories; each cell reads only its own one.
    """
    convs: list[dict] = []
    skipped: list[str] = []
    with zipfile.ZipFile(jar) as z:
        for name in z.namelist():
            if not (name.startswith(prefix) and name.endswith(".json")):
                continue
            try:
                doc = json.loads(z.read(name))
            except Exception:
                continue
            if doc.get("type") not in INFUSE_TYPES:
                continue
            res = doc.get("result")
            if not res:
                continue
            if isinstance(res, str):
                # Forge 1.20.1 cursed_infuser legacy form: "result": "goety:xxx".
                out_id = res
                count = 1
            elif isinstance(res, dict):
                out_id = res.get("id") or res.get("item")
                if not out_id:
                    continue
                count = res.get("count", 1)
            else:
                continue
            suffix = out_id.split(":", 1)[-1] if ":" in out_id else out_id
            if out_id.startswith("minecraft:") or suffix in GEAR or suffix == "jade_ore":
                continue
            if out_id.split(":", 1)[0] != "goety":
                # Cross-mod result (e.g. caverns_and_chasms:rocky_dirt):
                # ProjectE cannot be expected to price another mod's output
                # from a data-only add-on, and the id does not exist in the
                # host jar for verify-values purposes.
                continue
            ings: list[tuple] = []  # (kind, id, data, amount)
            raw = doc.get("ingredients", [])
            if isinstance(raw, dict):
                raw = [raw]
            for x in raw:
                if not isinstance(x, dict):
                    continue
                got = _ingredient_from_doc(x, repl)
                if got is not None:
                    ings.append((*got, 1))
            ing = doc.get("ingredient")
            if isinstance(ing, dict):
                got = _ingredient_from_doc(ing, repl)
                if got is not None:
                    ings.append((*got, 1))
            act = doc.get("activation_item")
            if isinstance(act, dict):
                got = _ingredient_from_doc(act, repl)
                if got is not None:
                    ings.append((*got, 1))
            # Skip alternate recipes that need another mod's item.
            ext = [i for k, i, _, _ in ings
                   if k in ("item", "item_data") and i.split(":", 1)[0]
                   not in ("goety", "minecraft")]
            if ext:
                skipped.append(f"{out_id} <- {name.split('/')[-1]} ({ext[0]})")
                continue
            agg: dict[tuple, int] = {}
            for k, i, data, n in ings:
                key = (k, i, json.dumps(data, sort_keys=True) if data is not None else "")
                agg[key] = agg.get(key, 0) + n
                agg.setdefault(key, 0)
            # keep the data payload for each aggregated key
            data_by_key: dict[tuple, dict | None] = {}
            for k, i, data, _ in ings:
                key = (k, i, json.dumps(data, sort_keys=True) if data is not None else "")
                data_by_key[key] = data
            ingredients = sorted(agg.keys())
            convs.append({
                "output": suffix,
                "count": int(count),
                "ingredients": [(k, i, data_by_key[(k, i, dkey)], agg[(k, i, dkey)])
                                for (k, i, dkey) in ingredients],
                "recipe": name,
                "type": doc.get("type"),
            })
    convs.sort(key=lambda c: (c["output"], c["recipe"]))
    return convs, skipped


def _forge_item_key(ident: str, data: dict | None) -> str:
    if data is None:
        return ident
    if "Potion" in data:
        return f'{ident}{{Potion:"{data["Potion"]}"}}'
    if "minecraft:instrument" in data:
        return f'{ident}{{instrument:"{data["minecraft:instrument"]}"}}'
    if "minecraft:potion_contents" in data:
        inner = data["minecraft:potion_contents"]
        return f'{ident}{{Potion:"{inner.get("potion", "")}"}}'
    # Unrecognized data payload: fall back to the bare id (must resolve
    # by itself) rather than emitting an unparseable key.
    return ident


def _goat_horn_data(forge: bool) -> tuple:
    if forge:
        return ("item_data", "minecraft:goat_horn",
                {"minecraft:instrument": GOAT_HORN_INSTRUMENT})
    return ("item_data", "minecraft:goat_horn",
            {"minecraft:instrument": GOAT_HORN_INSTRUMENT})


def extra_conversions(cell: str) -> list[dict]:
    """Hand-added vanilla-recipe-workaround conversions.

    These are vanilla ``crafting_shaped`` products whose value ProjectE
    cannot derive on its own (component mismatch / missing tag), added as
    explicit ``groups`` conversions at the recipe sum so the route cannot
    print. They are not transcribed ritual products.
    """
    forge = cell == "forge"
    horn = _goat_horn_data(forge)
    convs: list[dict] = [
        {
            "output": "blazing_horn",
            "count": 1,
            "ingredients": [
                ("item", "minecraft:blaze_powder", None, 4),
                (*horn, 1),
                ("item", "minecraft:netherite_scrap", None, 2),
                ("item", "minecraft:gold_ingot", None, 2),
            ],
            "recipe": "manual:blazing_horn.json",
            "type": "minecraft:crafting_shaped",
        },
        {
            "output": "command_horn",
            "count": 1,
            "ingredients": [
                ("item", "goety:order_focus", None, 1),
                ("item", "goety:cursed_ingot", None, 5),
                (*horn, 1),
            ],
            "recipe": "manual:command_horn.json",
            "type": "minecraft:crafting_shaped",
        },
        {
            "output": "raiding_horn",
            "count": 1,
            "ingredients": [
                ("item", "goety:pale_steel_ingot", None, 5),
                (*horn, 1),
                ("item", "goety:savage_tooth", None, 1),
            ],
            "recipe": "manual:raiding_horn.json",
            "type": "minecraft:crafting_shaped",
        },
    ]
    if forge:
        # Forge tag ``forge:ingots/brick`` is empty in the 1.20.1 host jar
        # (no ``data/forge/tags/item/ingots/brick.json``), so PE cannot
        # derive ``stash_urn`` even though ``minecraft:brick`` (16) is
        # valued. Name the item directly at the recipe sum (4 brick +
        # 1 emerald block = 147520, matching the 1.21.1 value).
        convs.append({
            "output": "stash_urn",
            "count": 1,
            "ingredients": [
                ("item", "minecraft:brick", None, 4),
                ("item", "minecraft:emerald_block", None, 1),
            ],
            "recipe": "manual:stash_urn.json",
            "type": "minecraft:crafting_shaped",
        })
    return convs


def nf_doc(convs: list[dict]) -> dict:
    conv = []
    for c in convs:
        ingredients = []
        for kind, ident, data, amount in c["ingredients"]:
            if kind == "item":
                ingredients.append({
                    "type": "projecte:item", "id": ident, "amount": amount,
                })
            elif kind == "item_data":
                ingredients.append({
                    "type": "projecte:item", "id": ident, "data": data,
                    "amount": amount,
                })
            else:
                ingredients.append({
                    "type": "projecte:item", "tag": ident, "amount": amount,
                })
        conv.append({
            "output": {"type": "projecte:item", "id": f"goety:{c['output']}"},
            "count": c["count"],
            "ingredients": ingredients,
        })
    return {
        "comment": "EMC for Goety (NeoForge 1.21.1, ProjectE PE1.1.0). "
                   "Hand-set primitives/seeds plus transcribed ritual conversions; "
                   "ProjectE derives the rest from vanilla recipes.",
        "values": {
            "before": [
                {"type": "projecte:item", "emc_value": v, "id": f"goety:{s}"}
                for s, v, cell, _ in nf_values()
            ],
        },
        "groups": {GROUP_NAME: {"comment": GROUP_COMMENT, "conversions": conv}},
    }


def forge_doc(convs: list[dict]) -> dict:
    conv = []
    for c in convs:
        ingredients = {}
        for kind, ident, data, amount in c["ingredients"]:
            key = f"#{ident}" if kind == "tag" else (
                _forge_item_key(ident, data) if kind == "item_data" else ident
            )
            ingredients[key] = ingredients.get(key, 0) + amount
        conv.append({
            "output": f"goety:{c['output']}",
            "count": c["count"],
            "ingredients": ingredients,
        })
    return {
        "comment": "EMC for Goety (Forge 1.20.1, ProjectE PE1.0.1). "
                   "Hand-set primitives/seeds plus transcribed ritual conversions; "
                   "ProjectE derives the rest from vanilla recipes.",
        "values": {
            "before": {f"goety:{s}": v for s, v, cell, _ in forge_values()},
        },
        "groups": {GROUP_NAME: {"comment": GROUP_COMMENT, "conversions": conv}},
    }


def nf_values() -> list[tuple]:
    return [(s, v, c, r) for s, v, c, r in VALUES
            if c is None or c == NF_ONLY]


def forge_values() -> list[tuple]:
    return [(s, v, c, r) for s, v, c, r in VALUES
            if c is None or c == FORGE_ONLY]


def check(convs_nf: list[dict], convs_forge: list[dict]) -> list[str]:
    errors = []
    for vals, cell in ((nf_values(), "nf"), (forge_values(), "forge")):
        names = [s for s, *_ in vals]
        if len(names) != len(set(names)):
            errors.append(f"duplicate id in VALUES ({cell})")
        for s, v, c, why in vals:
            if type(v) is not int or v <= 0:
                errors.append(f"{s}: value must be a positive int ({cell})")
            if not why:
                errors.append(f"{s}: missing reason ({cell})")
            if s in GEAR:
                errors.append(f"{s}: GEAR id valued ({cell})")
    for convs, vals, cell in ((convs_nf, nf_values(), "nf"),
                              (convs_forge, forge_values(), "forge")):
        seeds = {f"goety:{s}" for s, *_ in vals}
        outs = {f"goety:{c['output']}" for c in convs}
        overlap = seeds & outs
        if overlap:
            errors.append(f"seed also a conversion output ({cell}): {sorted(overlap)}")
    for convs, cell in ((convs_nf, "nf"), (convs_forge, "forge")):
        for c in convs:
            if not c["ingredients"]:
                errors.append(f"{c['output']}: no ingredients ({cell})")
            if type(c["count"]) is not int or c["count"] <= 0:
                errors.append(f"{c['output']}: count must be positive int ({cell})")
    return errors


def write(path: str, doc: dict) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, indent=2)
        f.write("\n")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true",
                    help="validate the table, write nothing")
    args = ap.parse_args()
    for jar in (JAR_NF, JAR_FORGE):
        if not os.path.isfile(jar):
            print(f"missing host jar {jar} (see BRIEF_goety.md)")
            sys.exit(1)
    convs_nf, skip_nf = load_conversions(JAR_NF, "data/goety/recipe/",
                                          TAG_REPLACEMENT["nf"])
    convs_forge, skip_forge = load_conversions(JAR_FORGE, "data/goety/recipes/",
                                              TAG_REPLACEMENT["forge"])
    convs_nf = convs_nf + extra_conversions("nf")
    convs_forge = convs_forge + extra_conversions("forge")
    errors = check(convs_nf, convs_forge)
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    if args.check:
        print(f"ok: {len(nf_values())} NeoForge ids, "
              f"{len(forge_values())} Forge ids, "
              f"{len(convs_nf)} NF + {len(convs_forge)} Forge conversions")
        for s in skip_nf:
            print(f" skipped NF: {s}")
        for s in skip_forge:
            print(f" skipped Forge: {s}")
        return
    write(OUT_NF, nf_doc(convs_nf))
    write(OUT_FORGE, forge_doc(convs_forge))
    for path in (OUT_NF, OUT_FORGE):
        with open(path, encoding="utf-8") as f:
            json.load(f)
    print(f"wrote {len(nf_values())} ids + {len(convs_nf)} conversions -> "
          f"{os.path.relpath(OUT_NF, ROOT)}")
    print(f"wrote {len(forge_values())} ids + {len(convs_forge)} conversions -> "
          f"{os.path.relpath(OUT_FORGE, ROOT)}")


if __name__ == "__main__":
    main()

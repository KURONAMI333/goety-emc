# Value decisions — EMC for Goety 0.1.0

The value table and the reason for every number live in `tools/generate_emc.py` (`VALUES`).
This file records the rules, how the ids were checked, and the rulings that are not visible
from a single line of the table. First-pass values marked ESTIMATE in `VALUES` are estimates:
they use the ProjectE defaults.json band a vanilla anchor implies, but the survey's `?`
confidence did not have a recipe or loot anchor for them. Follow-up work is to price the
seeds against actual drop tables (see `_work/emc-four-20261105/PROGRESS_goety.md`).

## Sources

- Ids and recipes: the release jars `goety-3.2.2.jar` (NeoForge 1.21.1) and
  `goety-2.5.60.3.jar` (Forge 1.20.1), read as jars (2026-11-05, `/tmp/emc_four_jars/`).
- Vanilla anchors: ProjectE jars `ProjectE-1.21.1-PE1.1.0.jar` and
  `ProjectE-1.20.1-PE1.0.1.jar`, file `data/projecte/pe_custom_conversions/defaults.json`
  (read as zip, 2026-11-05).
- Classification: `emc_survey.py` on the above jars against those ProjectE jars
  (1.21.1: PRIM 126 / INFUSE 223 / ? 74 / GEAR 39; 1.20.1: PRIM 131 / INFUSE 216 / ? 63 /
  GEAR 41; `pe_already_valued` 60 in 1.21.1, 69 in 1.20.1).

Anchors used (defaults.json `values.before`, both cells at the same numbers unless noted):
cobblestone/stone 1, basalt 4, moss_block 12, clay_ball 16, vine 8, string 12,
small_flowers 16, berries 16, plant 1/2, short_grass 1, chest (8 planks) 64,
anvil band, beacon 4096, prismarine_shard 256, bookshelf 128, apple 128,
rotten_flesh 32, nametag/disc 192, disc tag `minecraft:music_discs` 2048,
amethyst_gems 32 (c:gems/amethyst), ghast_tear 4096, echo/eye/varied gem bands.

## Rules

1. **Write only what the baseline leaves unvalued.** 115 ids on NeoForge 1.21.1 and 103 on Forge 1.20.1 are written as `values.before` (`snap_fungus` is not written: its host recipe would lower `snap_warts` 280 → 4, see rule 8). All 60/69 ids that
   `pe_already_valued` reports (chorus woods, log families, leaves, saplings, planks,
   pottery sherds, magic emerald) are left unwritten on both cells. They already carry
   a value through vanilla tags (`#minecraft:logs`/`#minecraft:planks`/`#minecraft:leaves`/
   `#minecraft:saplings`), so writing them again would be a double definition.

2. **Cell differences.**
   - Keys (`crypt_key` / `gale_key` / `ominous_*_key`, 1.21.1 only): the 1.20.1
     jar's loot does not include them as PRIM; 4 NF_ONLY ids.
   - Music discs: only on 1.20.1 they classify PRIM, but ProjectE values
     `#minecraft:music_discs` at 2048, so writing 192 was a double definition
      (emc_lint A). On 1.21.1 the Goety 3.2.2 host puts the same 9 discs in
      `#c:music_discs` (not `#minecraft:music_discs`), and PE1.1.0 has no
      `#c:music_discs` / `#minecraft:music_discs` entry (verified in the
      ProjectE jar `data/projecte/pe_custom_conversions/defaults.json`
      2026-11-05), so without a hand value they are left unvalued. The 9
      `goety:music_disc_*` ids are therefore NF_ONLY at 2048 (the 1.20.1 tag
      price); see VERIFY.md for the server check.
   - `malefic_helm` (1.20.1 `?`) is a Forge-only seed at 512 (ESTIMATE).
   - Everything else carries the same value on both cells.

3. **INFUSE conversions (Powah model).** Every non-vanilla recipe file in the cell's
   directory (`recipe/` on 1.21.1, `recipes/` on 1.20.1) with type
   `goety:ritual` / `goety:cursed_infuser_recipes` / `goety:cauldron` /
   `goety:brazier` and an item result was transcribed in `groups.goety_ritual`
   at the sum of its ingredients (activation item included, `take_with`
   container excluded, soul cost ignored because EMC has no soul). Result
   counts are respected (`count` preserved; 6 rituals produce 2 or 4 items).
   Tags were transcribed as tags (`{"type":"projecte:item","tag":"c:..."}` /
   `"#forge:..."`), not replaced by representatives. Alternate recipes whose
   ingredients include another mod's item (4 in each cell) are skipped whole;
   the same output still has its base conversion. Convert rituals that produce
   entities (no item result) are not conversions. The cursed infuser swap
   pairs (dark_robe <-> fancy, etc.) are 1:1 conversions.
   Counts: 322 conversions on 1.21.1, 313 on 1.20.1 (280 + 29 legacy string-result cursed_infuser_recipes; 2 cross-mod results skipped: cobbled_dirt->caverns_and_chasms:rocky_dirt, and its reverse).

4. **Seeds.** `?` items that appear as a conversion ingredient or activation
   (`ectoplasm`, `shadow_essence`, `spirit_fabric`, `unholy_blood`, `void_echo`,
   `void_block`, `void_eye`, `soul_ruby`, `soul_bolt_focus`, `ominous_orb`,
   `redstone_golem_skull`, `shrouded_blueprint`, `crone_hat`, `cryptic_eye`,
   `freezing_lamp`, `malefic_helm`) plus `grave_dust` and `jade` are seeded
   in `values.before` so the conversions can resolve. All seed numbers in this
   first pass are ESTIMATE (e.g. ectoplasm/shadow_essence 256, jade 512);
   they are candidates for the next tightening pass. Other PRIM seeds also
   use ESTIMATE where the survey reason gave no vanilla anchor.

5. **GEAR.** `black_iron_*`, `cursed_knight_*`, `cursed_paladin_*`, `dark_*`,
   `blade_of_ender`, `bonehead_hammer`, `death_scythe`, etc. are stateful items
   (the survey's `c:tools/*` wildcard matched them, and the GEAR list in
   `VALUES` is the survey's GEAR ids minus the subset that also have
   non-vanilla recipes whose outputs are transcribed). They are not written,
   like Hexerei's witch armour. If they are vanilla-craftable, ProjectE derives
   them from `ectoplasm`/fabric materials automatically.
   (`dark_scythe` / `dark_metal_scythe` appear as conversion outputs but their
   GEAR status was verified from the survey; they are transcribed because they
   are ritual products, not seeds.)

6. **ORE_BLOCK / SKIP.** `goety:jade_ore` is unvalued (the drop `goety:jade`
   carries the gem band). Spawn eggs / buckets / technical items are unvalued.

7. **Double definitions.** No hand-written id coincides with a conversion
   output (asserted in `check()`). Music discs were the one A-finding and
   were removed on Forge (rule 2).

8. **Component-aware ingredients and vanilla workarounds (2026-11-05 followup).**
   Three ritual recipes ask for a component-specific potion
   (`soul_heal_focus` = healing, `weakening_focus` = weakness,
   `wind_robe` = slow_falling). On NeoForge the host writes
   `neoforge:components` (``items: [minecraft:potion]`` + ``potion_contents``);
   the old generator dropped those entries entirely, so the NeoForge
   conversions were undervalued (missing the potion). On Forge the host
   writes `forge:nbt` (`Potion` in NBT); the old generator flattened them
   to bare `minecraft:potion`, which has no value, so the Forge
   conversions never derived (and chained `storm_robe` / `soul_healer`
   failed too). The generator now keeps the component/NBT: NeoForge
   emits `{"type":"projecte:item","id":"minecraft:potion","data":{"minecraft:potion_contents":{"potion":...}}}`,
   Forge emits `minecraft:potion{Potion:"..."}` keys (PE1.0.1's own
   format for mud, verified in its ``defaults.json``). No ESTIMATE: the
   potion values are ProjectE's own (healing 619, weakness 59,
   slow_falling 73 on both cells).
   Bare `minecraft:goat_horn` (used by `alarming_charm`, `trembling_focus`
   and the three horn crafting recipes) also has no value in
   ``pregenerated_emc.json`` on either cell: only the eight
   instrument-component variants are valued (feel/seek/ponder/sing 96,
   others 192). The generator therefore names the cheapest variant
   (`minecraft:feel_goat_horn`, 96) in those conversions; PE prices at
   the cheapest route, so the sum is exact, not an estimate. The
   remaining vanilla-crafting horns (`blazing_horn` 4/2/2/1,
   `command_horn` 5/1/1, `raiding_horn` 5/1/1 by pattern count) are
   added as explicit `groups` conversions (same treatment as Hexerei's
   boat workaround); they were derivable from valued ingredients except
   the bare horn, so they are "should be valued" fixes, not seed
   additions. On Forge only, `stash_urn` (4x `minecraft:brick` + 1x
   `minecraft:emerald_block` = 147520) is added the same way: the Forge
   tag `forge:ingots/brick` has no file in the 1.20.1 host jar
   (empty tag), so PE cannot derive it although `minecraft:brick` (16)
   is valued and the NeoForge cell derives 147520. `extra_conversions()`
   in `tools/generate_emc.py` is the source.

## Checks run

- `python3 tools/generate_emc.py --check` → `ok: 115 NeoForge ids, 103 Forge ids,
  322 NF + 313 Forge conversions`.
- `python3 tools/check_emc_safety.py` → exit 0; `--inject-tag forge:ingots` → exit 1.
- `emc_lint.py` both cells (survey + host + ProjectE jars):
  - 1.21.1: **A = 0**; B = 18 (split-recipe 5 + zero-floor slabs 13, see VERIFY).
  - 1.20.1: **A = 0**; B = 18 (split-recipe and zero-floor slabs).
- `emc_survey.py --verify-values`: 1.21.1「407 host id 参照中 0 件が不在」、
  1.20.1「233 host id 参照中 0 件が不在」.
- Server EXPL: see `_docs/VERIFY.md`.

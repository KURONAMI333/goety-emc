Gives Goety's dark arts materials, rituals and dark-arts gear ProjectE EMC, so a Goety world can be fed into the Transmutation Table.

Goety's treasures mostly come out of rituals, cursed infusers, cauldrons and braziers rather than vanilla crafting recipes, and ProjectE can only price what a recipe leads to. Without this mod, jade, end-growing plants, ectoplasm, scrolls, keys and the whole ritual product line read as 0.

## The wood and stone are already handled

Goety adds its wood types to vanilla's log tags, and ProjectE already prices `#minecraft:logs` at 32 and `#minecraft:planks` at 8. Logs, planks, saplings, leaves and the already-valued chorus/sherd families get a value without this mod, so they are not repeated here.

## How the values are set

**Plants and end stone.** Chorus plants, end grass and fungus are priced on the vanilla vine/plant bands (1–16). End stone variants follow basalt and cobble (1–4), so the slab fractions (3 per 2 blocks and 6 per 4) stay below 1 EMC and read as 0 in the table rather than printing.

**Ritual products.** Every ritual, cursed infuser, cauldron and brazier result is transcribed at the sum of its ingredients (activation item included), so no ritual route can become a generator. That is 319 conversions on NeoForge 1.21.1 and 280 on Forge 1.20.1. Cursed infuser swaps (dark robe / fancy, hedge witch gear, etc.) are 1:1.

**Seeds.** Ectoplasm, grave dust, shadow essence, spirit fabric and the other `?` materials that other rituals consume are seeded in `values.before` so the conversions can resolve. These first-pass numbers are estimates and are candidates for the next tightening pass.

## What is left out

- Tools, weapons and armour the survey classifies as GEAR — stateful items whose value is never hand-written.
- `jade_ore`, whose drop (jade) carries the value instead; spawn eggs and other technical items.
- The evidence-free `?` items that are never an ingredient or activation of any ritual — the doors, lanterns, directed blocks and unused items.
- Alternate recipes that require another mod (dungeon-boss / twilight-forest / cataclysm ingredients).

## Compatibility

Requires [ProjectE](https://www.curseforge.com/minecraft/mc-mods/projecte) and [Goety - The Dark Arts](https://www.curseforge.com/minecraft/mc-mods/goety) 3.2.2+ on NeoForge 1.21.1, or 2.5.60.3+ on Forge 1.20.1. This is an unofficial add-on that ships only EMC data and is not affiliated with either project.

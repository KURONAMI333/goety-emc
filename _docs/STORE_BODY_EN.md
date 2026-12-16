Gives Goety's dark arts materials, rituals and dark-arts gear ProjectE EMC, so a Goety world can be fed into the Transmutation Table.

Goety's treasures mostly come out of rituals, cursed infusers, cauldrons and braziers rather than vanilla crafting recipes, and ProjectE can only price what a recipe leads to. Without this mod, jade, end-growing plants, ectoplasm, scrolls, keys and the whole ritual product line read as 0.

## The wood and stone are already handled

Goety adds its wood types to vanilla's log tags, and ProjectE already prices `#minecraft:logs` at 32 and `#minecraft:planks` at 8. Logs, planks, saplings, leaves and the already-valued chorus/sherd families get a value without this mod, so they are not repeated here.

## How the values are set

**Plants and end stone.** Chorus plants, end grass and fungus are priced on the vanilla vine/plant bands (1–16). End stone variants follow basalt and cobble (1–4), so the slab fractions (3 per 2 blocks and 6 per 4) stay below 1 EMC and read as 0 in the table rather than printing.

**Ritual products.** Every ritual, cursed infuser, cauldron and brazier result is transcribed at the sum of its ingredients (activation item included), so no ritual route can become a generator. That is 322 conversions on NeoForge 1.21.1 and 313 on Forge 1.20.1. Cursed infuser swaps (dark robe / fancy, hedge witch gear, etc.) are 1:1.

**Seeds.** Ectoplasm, grave dust, shadow essence, spirit fabric and the other `?` materials that other rituals consume are seeded in `values.before` so the conversions can resolve. These first-pass numbers are estimates and are candidates for the next tightening pass.

## What is left out

- Tools, weapons and armour the survey classifies as GEAR — stateful items whose value is never hand-written.
- `jade_ore`, whose drop (jade) carries the value instead; spawn eggs and other technical items.
- The evidence-free `?` items that are never an ingredient or activation of any ritual — the doors, lanterns, directed blocks and unused items.
- Alternate recipes that require another mod (dungeon-boss / twilight-forest / cataclysm ingredients).

## Compatibility

Requires [ProjectE](https://www.curseforge.com/minecraft/mc-mods/projecte) and [Goety - The Dark Arts](https://www.curseforge.com/minecraft/mc-mods/goety) 3.2.2+ on NeoForge 1.21.1, or 2.5.60.3+ on Forge 1.20.1. This is an unofficial add-on that ships only EMC data and is not affiliated with either project.

<p><a href="https://www.patreon.com/KURONAMI333"><img src="https://media.forgecdn.net/attachments/description/1564253/description_0b5d69f3-bf0d-4a38-8894-6883abaa65e9.png" width="250" height="100" alt="Support my mods on Patreon"></a> <a href="https://x.com/kuronami333"><img src="https://media.forgecdn.net/attachments/description/1564253/description_0ed421f9-f6e1-4334-8e1e-fac25c804fe6.png" width="250" height="100" alt="Follow @kuronami333 on X"></a> <a href="https://www.youtube.com/channel/UCoimycJCVZmxNKyX9Vr7Apg"><img src="https://media.forgecdn.net/attachments/description/1564253/description_b953be14-e0c1-4290-b5d3-5ae75107ce90.png" width="250" height="100" alt="Watch KURONAMI on YouTube"></a></p>

<p><img src="https://media.forgecdn.net/attachments/description/1537959/description_582d8b5a-1840-40ee-b403-c361b7f74006.png" alt="Need a custom mod?" width="776" height="95"></p>

<p align="center" style="text-align: center;">Paid commissions for videos, streams and servers. Send me your idea: <a href="mailto:kuronami.mods@gmail.com">kuronami.mods@gmail.com</a></p>

<p><img src="https://media.forgecdn.net/attachments/description/1537959/description_a7712950-22d2-40cb-94f6-b8edc51870b9.png" alt="" width="776" height="56"></p>

All Rights Reserved. Free to include in any modpack, on any platform, monetised or not; no permission or credit needed. Redistributing this mod on its own or a modified copy needs written permission.
Goety is made by Polarice3 and contributors; ProjectE is made by sinkillerj and contributors.
Bugs and questions: comment on the CurseForge page, or DM [@kuronami333 on X](https://x.com/kuronami333).
Source code: https://github.com/KURONAMI333/goety-emc

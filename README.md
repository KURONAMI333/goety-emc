# EMC for Goety

ProjectE EMC values for Goety's dark arts materials, end plants, scrolls, keys,
jade and ectoplasm, plus every ritual, cursed infuser, cauldron and brazier
product. Goety's wood families already come through vanilla's log/plank tags,
so they need no entry; from the values this add-on writes, ProjectE derives
the crafted blocks, crafts, brews and converted gear on its own.

Requires ProjectE (1.1.0+ on 1.21.1, 1.0.1+ on 1.20.1) and Goety - The Dark
Arts (3.2.2+ on 1.21.1, 2.5.60.3+ on 1.20.1).
Download: CurseForge or the GitHub Releases page.
Bugs and questions: comment on the CurseForge page, or DM [@kuronami333 on X](https://x.com/kuronami333).

- Value table and reasons: `tools/generate_emc.py`; rules and checks: `VALUE_DECISION.md`.
- Store text: `_docs/STORE_BODY_EN.md`, `_docs/STORE_SUMMARY_EN.txt`.

## What it does

Most of what Goety adds is gathered from world plants and chamber loot, or
made in rituals and cauldrons rather than in the crafting grid. ProjectE
cannot price any of those, so they read as 0 EMC.

This mod writes the values that cannot be derived (107 items on 1.21.1, 104
on 1.20.1, plus 319 ritual conversions on 1.21.1 and 280 on 1.20.1); ProjectE
derives the items crafted from them. Ritual conversions are transcribed at
the sum of their ingredients, so no ritual route can become a generator.

Jade, end plants and debris get vanilla-band values, ectoplasm and grave dust
seed the rituals that consume them, and the tools/weapons/armour the survey
classifies as GEAR, `jade_ore` and evidence-free `?` items are left out.
See `VALUE_DECISION.md`.

## Build

```bash
python3 tools/generate_emc.py            # writes both cells' JSON from the table
python3 tools/build_forge_jar.py         # forge-1.20.1/build/emc-for-goety-0.1.0+forge-1.20.1.jar
_tools/gw mod-128-goety-emc build        # build/libs/emc-for-goety-0.1.0+neoforge-1.21.1.jar
```

## License

All Rights Reserved; free to include in any modpack. See `LICENSE`.
Goety is made by Polarice3 and contributors; ProjectE is made by sinkillerj and contributors.

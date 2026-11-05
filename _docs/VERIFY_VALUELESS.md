# 付録: 値なし全件の品ごと内訳 — EMC for Goety 0.1.0

2026-11-05 再抽出（修正後 jar）の `pregenerated_emc.json` に対する survey 照合。

確かめ方は各行に示す: レシピ JSON は配布 jar（`goety-3.2.2.jar` / `goety-2.5.60.3.jar`、`/tmp/emc_four_jars/`）の `data/goety/recipe/`（1.21.1）・`data/goety/recipes/`（1.20.1）から `zipfile` で直接読む。値の有無はサーバー複製 `_work/emc-four-20261105/server-goety-1211/config/ProjectE/pregenerated_emc.json`（1.21.1 リスト、2311 件）・`server-goety-1201/config/ProjectE/pregenerated_emc.json`（1.20.1 辞書、2653 キー）で確かめる。`values.before` 一致は `python3 tools/generate_emc.py --check`（116/104）で確認済み。

## 修正で値が付いた品（今回の変更分）

| id | 原因（修正前） | 修正 | 修正後実値（1211/1201） |
|---|---|---|---|
| `goety:blazing_horn` | バニラ作業台 `blazing_horn.json` が bare `goat_horn`（無値）を要求 | `extra_conversions()` に 4/1/2/2 の明示変換（feel 96 採用） | 31840 / 31840 |
| `goety:command_horn` | 同上（`command_horn.json`、bare `goat_horn`） | 同上 1/5/1 | 6004 / 4090 |
| `goety:raiding_horn` | 同上（`raiding_horn.json`） | 同上 5/1/1 | 4048 / 4048 |
| `goety:alarming_charm` | ritual が bare `goat_horn`（無値） | 生成器が feel（96）へ置換 | 31128 / 31128 |
| `goety:trembling_focus` | 同上 | 同上 | 707 / 483 |
| `goety:soul_heal_focus` | `neoforge:components` 落下（NF 値不足）／ `forge:nbt` 平坦化で Forge 未導出 | component/NBT を保持 | 8939 / 8939 |
| `goety:weakening_focus` | 同上 | 同上 | 2195 / 1971 |
| `goety:wind_robe` | 同上 | 同上 | 10697 / 10465 |
| `goety:shriek_obelisk` | `alarming_charm` 連鎖 | 上 | 66256 / 66256 |
| `goety:storm_robe` | `wind_robe` 連鎖（Forge のみ未値だった） | 上 | 34633 / 34401 |
| `goety:soul_healer`（AUTO） | `soul_heal_focus` 連鎖（Forge のみ） | 上 | 11755 / 11755 |
| `goety:stash_urn`（Forge） | `forge:ingots/brick` 空タグ（host jar に `data/forge/tags/item/ingots/brick.json` 無し） | Forge 限定の 4 brick + 1 emerald_block 変換（147520 = NF 値） | 147520 / 147520 |

## AUTO 値なし（両セル共通 41 件）

作業台・石切の産物。入力は全て実値あり。ProjectE が BigFraction を最後に long へ変換するため 1 未満は 0 に floor される（`UNDERGARDEN_EMC_SPEC.md §6-8`、 `emc_lint.py zero_floor` 13 件と一致）。floor は PE の通常挙動でありバグではない（Eternal Starlight の zero-floor slab/pane 5 件と同じ扱い）。

| id | 入力（実値） | なぜ無値か | 証拠 |
|---|---|---|---|
| `goety:cobbled_end_stone_slab` | goety:cobbled_end_stone (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:cobbled_siltstone_slab` | goety:cobbled_siltstone (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:cracked_crag_pavement_slab` | goety:cracked_crag_pavement (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:crag_brick_slab` | goety:crag_bricks (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:crag_pavement_slab` | goety:crag_pavement (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:crag_tile_slab` | goety:crag_tiles (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:cragrocks_slab` | goety:cragrocks (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:dark_scroll` | `black_dye` 16 + `magic_fabric` 2936 + `totem_of_undying` 無値 | `totem` が PE `ignore_missing_emc` で意図的無値のため連鎖 | `dark_scroll.json` + pregen `totem_of_undying` 有無 |
| `goety:end_mud_slab` | goety:end_mud (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:end_rock_brick_slab` | goety:end_rock_bricks (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:end_rock_slab` | goety:end_rock (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:end_soil_debris` | goety:end_soil (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:end_stone_slab` | minecraft:end_stone (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:end_stone_tile_slab` | goety:end_stone_tiles (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:forbidden_fragment` | `forbidden_piece` 無値 | Piece は `wither_skeleton_skull` 連鎖で無値 | `forbidden_fragment.json` |
| `goety:forbidden_grass` | `grass_block` 1 + `forbidden_piece` 無値 | 同上 | `forbidden_grass.json` |
| `goety:forbidden_scroll` | `forbidden_fragment` 無値 | Fragment 連鎖 | `forbidden_scroll.json` |
| `goety:highrock_brick_slab` | goety:highrock_bricks (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:highrock_slab` | goety:highrock (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:ominous_stone_brick_slab` | goety:ominous_stone_bricks (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:ominous_stone_pavement_slab` | goety:ominous_stone_pavement (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:ominous_stone_pillar_slab` | goety:ominous_stone_pillar (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:ominous_stone_slab` | goety:ominous_stone (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:ominous_stone_tile_slab` | goety:ominous_stone_tiles (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:polished_highrock_slab` | goety:polished_highrock (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:polished_ominous_stone_slab` | goety:polished_ominous_stone (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:shade_bricks_slab` | goety:shade_bricks (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:shade_glass_pane` | goety:shade_glass (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:shade_stone_bricks_slab` | goety:shade_stone_bricks (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:shade_stone_polished_slab` | goety:shade_stone_polished (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:shade_stone_slab` | goety:shade_stone (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:shade_tiles_slab` | goety:shade_tiles (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:silt_highrock_slab` | goety:silt_highrock (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:siltstone_brick_slab` | goety:siltstone_bricks (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:siltstone_pavement_slab` | goety:siltstone_pavement (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:siltstone_slab` | goety:siltstone (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:siltstone_tile_slab` | goety:siltstone_tiles (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:smooth_end_stone_slab` | goety:smooth_end_stone (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:smooth_siltstone_slab` | goety:smooth_siltstone (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:snowy_siltstone_brick_slight_slab` | goety:snowy_siltstone_bricks_slight (1) | 3 ブロック→6 枚（石切 1→2 枚）は 1/6・1/2 で floor 0 | レシピ JSON + `pregenerated` の入力値 1 |
| `goety:soiled_cobbled_end_stone_heavy` | `soiled_cobbled_end_stone` 1 + `end_soil_debris` 無値（zero-floor 上記） | debris の floor 0 の連鎖 | `soiled_cobbled_end_stone_heavy.json` |

## GEAR 値なし（1211 29 件 / 1201 28 件、意図して付けない VALUE_DECISION rule 5）

stateful 装備・武器。バニラ同種（鉄防具等）に PE が値を付ける点は同じだが、Hexerei の witch armour と同じく stateful として手付けしない。バニラ作業台で作れる 10/13 件は PE が自動で値付け済み（1211: `dark_axe` 1592、`dark_hoe` 1064、`dark_metal_scythe` 13711（ritual 例外）、`dark_pickaxe` 1592、`dark_scythe` 10200（ritual 例外）、`dark_shovel` 536、`dark_sword` 1060、`fanged_dagger` 724、`hunters_bow` 48、`wicked_boline` 3856）。

| id | 種類 | なぜ付けないか | 証拠 |
|---|---|---|---|
| `goety:black_iron_boots` | ritual のみでバニラ作業台レシピ無し。stateful のため ritual 変換も転写せず（gears 除外） | rule 5 | バニラ `crafting_*` レシピが無く `goety:ritual` のみであることを jar で確認 |
| `goety:black_iron_chestplate` | ritual のみでバニラ作業台レシピ無し。stateful のため ritual 変換も転写せず（gears 除外） | rule 5 | バニラ `crafting_*` レシピが無く `goety:ritual` のみであることを jar で確認 |
| `goety:black_iron_helmet` | ritual のみでバニラ作業台レシピ無し。stateful のため ritual 変換も転写せず（gears 除外） | rule 5 | バニラ `crafting_*` レシピが無く `goety:ritual` のみであることを jar で確認 |
| `goety:black_iron_leggings` | ritual のみでバニラ作業台レシピ無し。stateful のため ritual 変換も転写せず（gears 除外） | rule 5 | バニラ `crafting_*` レシピが無く `goety:ritual` のみであることを jar で確認 |
| `goety:blade_of_ender` | ritual のみでバニラ作業台レシピ無し。stateful のため ritual 変換も転写せず（gears 除外） | rule 5 | バニラ `crafting_*` レシピが無く `goety:ritual` のみであることを jar で確認 |
| `goety:bonehead_hammer` | ritual のみでバニラ作業台レシピ無し。stateful のため ritual 変換も転写せず（gears 除外） | rule 5 | バニラ `crafting_*` レシピが無く `goety:ritual` のみであることを jar で確認 |
| `goety:cursed_knight_boots` | レシピ・loot ともに無く入手不可（survey `?`相当の GEAR）。根拠なしのため付けない（Hexerei の WIP armor と同扱い） | rule 5 | host jar の `recipe(s)/` と `loot_table/` に出力無し（`zipfile` 走査） |
| `goety:cursed_knight_chestplate` | レシピ・loot ともに無く入手不可（survey `?`相当の GEAR）。根拠なしのため付けない（Hexerei の WIP armor と同扱い） | rule 5 | host jar の `recipe(s)/` と `loot_table/` に出力無し（`zipfile` 走査） |
| `goety:cursed_knight_helmet` | レシピ・loot ともに無く入手不可（survey `?`相当の GEAR）。根拠なしのため付けない（Hexerei の WIP armor と同扱い） | rule 5 | host jar の `recipe(s)/` と `loot_table/` に出力無し（`zipfile` 走査） |
| `goety:cursed_knight_leggings` | レシピ・loot ともに無く入手不可（survey `?`相当の GEAR）。根拠なしのため付けない（Hexerei の WIP armor と同扱い） | rule 5 | host jar の `recipe(s)/` と `loot_table/` に出力無し（`zipfile` 走査） |
| `goety:cursed_paladin_boots` | レシピ・loot ともに無く入手不可（survey `?`相当の GEAR）。根拠なしのため付けない（Hexerei の WIP armor と同扱い） | rule 5 | host jar の `recipe(s)/` と `loot_table/` に出力無し（`zipfile` 走査） |
| `goety:cursed_paladin_chestplate` | レシピ・loot ともに無く入手不可（survey `?`相当の GEAR）。根拠なしのため付けない（Hexerei の WIP armor と同扱い） | rule 5 | host jar の `recipe(s)/` と `loot_table/` に出力無し（`zipfile` 走査） |
| `goety:cursed_paladin_helmet` | レシピ・loot ともに無く入手不可（survey `?`相当の GEAR）。根拠なしのため付けない（Hexerei の WIP armor と同扱い） | rule 5 | host jar の `recipe(s)/` と `loot_table/` に出力無し（`zipfile` 走査） |
| `goety:cursed_paladin_leggings` | レシピ・loot ともに無く入手不可（survey `?`相当の GEAR）。根拠なしのため付けない（Hexerei の WIP armor と同扱い） | rule 5 | host jar の `recipe(s)/` と `loot_table/` に出力無し（`zipfile` 走査） |
| `goety:dark_boots` | ritual のみでバニラ作業台レシピ無し。stateful のため ritual 変換も転写せず（gears 除外） | rule 5 | バニラ `crafting_*` レシピが無く `goety:ritual` のみであることを jar で確認 |
| `goety:dark_chestplate` | ritual のみでバニラ作業台レシピ無し。stateful のため ritual 変換も転写せず（gears 除外） | rule 5 | バニラ `crafting_*` レシピが無く `goety:ritual` のみであることを jar で確認 |
| `goety:dark_helmet` | ritual のみでバニラ作業台レシピ無し。stateful のため ritual 変換も転写せず（gears 除外） | rule 5 | バニラ `crafting_*` レシピが無く `goety:ritual` のみであることを jar で確認 |
| `goety:dark_leggings` | ritual のみでバニラ作業台レシピ無し。stateful のため ritual 変換も転写せず（gears 除外） | rule 5 | バニラ `crafting_*` レシピが無く `goety:ritual` のみであることを jar で確認 |
| `goety:death_scythe` | ritual のみでバニラ作業台レシピ無し。stateful のため ritual 変換も転写せず（gears 除外） | rule 5 | バニラ `crafting_*` レシピが無く `goety:ritual` のみであることを jar で確認 |
| `goety:eerie_pickaxe` | ritual のみでバニラ作業台レシピ無し。stateful のため ritual 変換も転写せず（gears 除外） | rule 5 | バニラ `crafting_*` レシピが無く `goety:ritual` のみであることを jar で確認 |
| `goety:fell_blade` | レシピ・loot ともに無く入手不可（survey `?`相当の GEAR）。根拠なしのため付けない（Hexerei の WIP armor と同扱い） | rule 5 | host jar の `recipe(s)/` と `loot_table/` に出力無し（`zipfile` 走査） |
| `goety:frozen_blade` | レシピ・loot ともに無く入手不可（survey `?`相当の GEAR）。根拠なしのため付けない（Hexerei の WIP armor と同扱い） | rule 5 | host jar の `recipe(s)/` と `loot_table/` に出力無し（`zipfile` 走査） |
| `goety:graverobber_shovel` | ritual のみでバニラ作業台レシピ無し。stateful のため ritual 変換も転写せず（gears 除外） | rule 5 | バニラ `crafting_*` レシピが無く `goety:ritual` のみであることを jar で確認 |
| `goety:great_hammer` | ritual のみでバニラ作業台レシピ無し。stateful のため ritual 変換も転写せず（gears 除外） | rule 5 | バニラ `crafting_*` レシピが無く `goety:ritual` のみであることを jar で確認 |
| `goety:hungry_dagger` | ritual のみでバニラ作業台レシピ無し。stateful のため ritual 変換も転写せず（gears 除外） | rule 5 | バニラ `crafting_*` レシピが無く `goety:ritual` のみであることを jar で確認 |
| `goety:malefic_helm` | レシピ・loot ともに無く入手不可（survey `?`相当の GEAR）。根拠なしのため付けない（Hexerei の WIP armor と同扱い） | rule 5 | host jar の `recipe(s)/` と `loot_table/` に出力無し（`zipfile` 走査） |
| `goety:philosophers_mace` | ritual のみでバニラ作業台レシピ無し。stateful のため ritual 変換も転写せず（gears 除外） | rule 5 | バニラ `crafting_*` レシピが無く `goety:ritual` のみであることを jar で確認 |
| `goety:rampaging_axe` | ritual のみでバニラ作業台レシピ無し。stateful のため ritual 変換も転写せず（gears 除外） | rule 5 | バニラ `crafting_*` レシピが無く `goety:ritual` のみであることを jar で確認 |
| `goety:stormlander` | レシピ・loot ともに無く入手不可（survey `?`相当の GEAR）。根拠なしのため付けない（Hexerei の WIP armor と同扱い） | rule 5 | host jar の `recipe(s)/` と `loot_table/` に出力無し（`zipfile` 走査） |

## `?` 値なし（1211 38 件 / 1201 37 件、過半は根拠なし）

survey `?` のうち値あり 36/26 はシード済み（`ectoplasm` 等）。値なしのうち下記の世世代ブロック系はバニラ作業台レシピを持つが、入力の `void_bottle` / `end_mineral_bottle` / `end_dirt` 等が無値のため連鎖する。`void_bottle` 等は loot にも無く（host jar `loot_table/` 走査で 0 件）自力で入手・確定できないため追加 seed しない（Hexerei の no-source `?` 規則）。

| id | 種類 | なぜ無値か | 証拠 |
|---|---|---|---|
| `goety:blazing_helm` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:bottom_dirty_end_basalt` | 連鎖 | 入力 `end_dirt`（`void_bottle` 連鎖） | レシピ JSON + pregen 有無 |
| `goety:brew` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:chorus_grass_dirt` | 連鎖 | 入力 `end_dirt`・`end_soil_debris`（floor 0） | レシピ JSON + pregen 有無 |
| `goety:dirty_cobbled_end_stone` | 連鎖 | 入力 `end_dirt` | レシピ JSON + pregen 有無 |
| `goety:dirty_cobbled_end_stone_heavy` | 連鎖 | 入力 `end_dirt` | レシピ JSON + pregen 有無 |
| `goety:dirty_end_basalt` | 連鎖 | 入力 `end_dirt` | レシピ JSON + pregen 有無 |
| `goety:dirty_end_limestone` | 連鎖 | 入力 `end_dirt` | レシピ JSON + pregen 有無 |
| `goety:dirty_end_limestone_slight` | 連鎖 | 入力 `end_dirt` | レシピ JSON + pregen 有無 |
| `goety:dirty_end_rock` | 連鎖 | 入力 `end_dirt` | レシピ JSON + pregen 有無 |
| `goety:end_dirt` | 連鎖 | 入力 `void_bottle`（loot 無し） | レシピ JSON + pregen 有無 |
| `goety:end_dirt_slab` | 連鎖 | 入力 `end_dirt` | レシピ JSON + pregen 有無 |
| `goety:end_floating_lantern` | 連鎖 | 入力 `end_mineral_bottle`（loot 無し） | レシピ JSON + pregen 有無 |
| `goety:end_lamp` | 連鎖 | 入力 `end_mineral_bottle` | レシピ JSON + pregen 有無 |
| `goety:end_mineral_bottle` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:end_mud_bottle` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:end_standing_lantern` | 連鎖 | 入力 `end_mineral_bottle` | レシピ JSON + pregen 有無 |
| `goety:end_wall_lantern` | 連鎖 | 入力 `end_mineral_bottle` | レシピ JSON + pregen 有無 |
| `goety:eternal_cauldron` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:gas_brew` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:howling_soul` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:hurricane_core` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:ice_cube` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:lingering_brew` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:ominous_shard` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:pedestal_dummy` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:pure_unholy_blood` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:soiled_end_dirt` | 連鎖 | 入力 `end_dirt`・`end_soil_debris` | レシピ JSON + pregen 有無 |
| `goety:soul_energy` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:soul_jar` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:spent_totem` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:splash_brew` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:tesseract` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:top_dirty_end_basalt` | 連鎖 | 入力 `end_dirt` | レシピ JSON + pregen 有無 |
| `goety:void_barrel` | 連鎖 | 入力 `void_bucket`（SKIP・無値） | レシピ JSON + pregen 有無 |
| `goety:void_bottle` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:void_shard` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |
| `goety:warding_charm` | 根拠なし | レシピ・loot・タグいずれからも根拠が出ない未判定。Hexerei 規則で付けない | jar 走査で出力レシピ・loot なし |

## ORE_BLOCK（両セル 1 件）

| id | なぜ付けないか | 証拠 |
|---|---|---|
| `goety:jade_ore` | ドロップ `goety:jade`（512）に値を置き、母岩側に置くと最安ルートで崩れる | survey `drop_to_blocks` + VALUE_DECISION rule 6 |

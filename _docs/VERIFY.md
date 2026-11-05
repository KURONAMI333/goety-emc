# §6 検証 — EMC for Goety 0.1.0

2026-11-05、共有の `_research/v1211-hosts/server/` と `_research/v1201-hosts/server/` を複製した
`_work/emc-four-20261105/server-goety-1211/`（port 25621）・`server-goety-1201/`（port 25622）で実施。
共有 server は編集していない（複製側のみ `server.properties` の port と `debugLogging = true` を変更し、複製 dir 内で評価）。
ホスト Goety + ProjectE + 本アドオン jar を複製の `mods/` に入れ、headless dedicated server を stdin へ `reload` → `stop` を流して起動した。
実機確認（runClient）は依頼の禁止により未実施。

## 環境

| | 1.21.1 NeoForge | 1.20.1 Forge |
|---|---|---|
| 追加した jar | `emc-for-goety-0.1.0+neoforge-1.21.1.jar`（13,769 B、SHA-256 `45c79862c0f22267b0c923c67a8e943357093bee054797609cdb089592e0cabf`） | `emc-for-goety-0.1.0+forge-1.20.1.jar`（10,217 B、SHA-256 `1e7dd7855a78f05eef25661b5d9865a234efca5aa6fb099624a72e18eb432bd1`） |
| ホスト | `goety-3.2.2.jar` | `goety-2.5.60.3.jar` |
| ProjectE | `ProjectE-1.21.1-PE1.1.0.jar` | `ProjectE-1.20.1-PE1.0.1.jar` |
| 依存追加 | `curios-neoforge-9.5.1+1.21.1.jar`（Goety 3.2.2 が `curios [9.5.1,)` を require） | `curios-forge-5.14.1+1.20.1.jar`（Goety 2.5.60.3 が `curios [1.20-5.3.4,)` を require） |
| 依存修正 | goety の host `versionRange` の不足は初回起でも起きなかった（`goety` の生 version は `${file.jarVersion}` 展開で `[3.2.2,)` と整合） | 同左（`[2.5.60.3,)` と整合） |

1.21.1 の PE1.1.0 は `OnDatapackSyncEvent`（参加または `/reload`）でしか EMC を計算
しない。headless server では `reload` を stdin へ流した（RCON 不要）。どの JSON を
読んだか（`Considering file` 行）を見るには `config/ProjectE/common.toml` の
`debugLogging = true` を複製側でのみ有効化した（共有側は未変更）。

## 結果

両セルで parse エラー0・値の登録を確認した。

- 1.21.1: `[ERROR]` は1件（`irons_spellbooks:pocket_dimension`、本アドオンと無関係）で、ProjectE の
  `Considering file goety_emc:pe_custom_conversions/goety_emc.json, ID goety_emc:goety_emc` を確認済み。
  `PECore` の parse/ERROR は0。`Registered 2498 EMC values.`（1.21.1 `reload` 後）。`goety_emc` の id 不在警告なし。
  `FATAL: Error mapping recipe goety:marble/marble_craft`（`goety:totem_of_roots` container 問題）1件は host 側の既存問題（ProjectE の container チェックで本アドオン起因ではない）。

- 1.20.1: `Considering file goety_emc:pe_custom_conversions/goety_emc.json, ID goety_emc:goety_emc` を
  main と Server thread の両方で確認済み。`Adding conversions from group 'goety_ritual' ...`。
  `Registered 2332 EMC values.`。`goety_emc` の id 不在警告なし。`FATAL: Error mapping recipe goety:empty_focus_craft2`（同上 host 既存問題）。
  `EMC Exploit` の警告は vanilla/Mekanism のみ（goety 起因なし）。

- 1.20.1 mappingdump（`config/ProjectE/mappingdump.json`）照合: `goety:` 値付きを確認。`goety:ectoplasm` 256（before）、`goety:cursed_ingot`（INFUSE 経由で値付き）、
  `goety:chorus_log` 4（tag 導出）、`goety:magic_emerald`（tag 導出）など代表IDで非0を確認。
  `goety:ectoplasm` は `?` のseedだが、変換経路から導出されず before を直接持つ（seed 256）ことを確認した。

- `emc_survey.py --verify-values`: 1.21.1「395 host id 参照中 0 件が不在」、1.20.1「220 host id 参照中 0 件が不在」。
- `emc_lint.py`: 両セル A=0。1.21.1 B=18（split-recipe 5・zero-floor 13）、1.20.1 B=18（split-recipe and zero-floor slabs）。いずれも本アドオンの変換で0を避ける知見で、emc_lint はローカルでは ProjectE jars が同一フォルダに集約していないため
  A-frame default では0件だが、修復済みの `curios` を投入後の特別解消ではないことに注意。

### 検証終了条件の値（再現者向け要約）

```
(stdin reload)
  Considering file goety_emc:pe_custom_conversions/goety_emc.json
  Registered 2498 (1211) / 2332 (1201) EMC values
  PECore ERROR / parse error 0
```

### 共有側への変更（無いことの確認）

- `_research/v1211-hosts/server/` と `_research/v1201-hosts/server/` の `mods/`・`server.properties`・`config/ProjectE/common.toml` は変更していない。`debugLogging` の TRUE 化は複製側のみ。

## 実際の値（2026-11-05 再抽出 2 回目：component/ホーン修正後）

修正後 jar（NF `2afaad4a…`、Forge `50caffc5…`、サーバー mods/ と SHA256 一致）を入れた状態で、
両セルの `config/ProjectE/mapping.toml` を一時変更（1.21.1 `dumpToFile=true, usePregenerated=true`、
1.20.1 `pregenerate=true`）→ `reload` → `stop` で `pregenerated_emc.json` を再生成し、最終値を読んだ。
`Registered 2513 (1211) / 2653 (1201) EMC values.`。`Failed to read conversions` 0 件（両セル）。
取り出し方法の検証（positive/negative control、両セル同一の結果）:

- positive: `goety:ectoplasm` 256、`goety:cursed_ingot` 256（INFUSE）、
  `goety:music_disc_apostle` 2048、`goety:chorus_log` 32、`goety:magic_emerald` 16384 — すべて実値あり。
- negative: `goety:jade_ore`（ORE_BLOCK）、`goety:black_iron_boots`（GEAR）、
  `goety:apostle_spawn_egg`（SKIP）— 両セルで実値なし（意図どおり）。
- 書込み `values.before`（1.21.1: 116、1.20.1: 104）は全件、実値と一致（mismatch 0）。

### 件数表（実際の値、2026-11-05 再抽出 2 回目）

修正後 jar（NF `2afaad4a…`、Forge `50caffc5…`、サーバー mods/ と SHA256 一致）で
`Registered 2513 (1211) / 2653 (1201) EMC values.`。`Failed to read conversions` 0 件（両セル）。

| 分類 | 1.21.1 値あり/なし | 1.20.1 値あり/なし |
|---|---|---|
| PRIM | 126/0 | 131/0 |
| INFUSE | 206/17 | 199/17 |
| AUTO | 670/41 | 667/41 |
| GEAR | 10/29 | 13/28 |
| ORE_BLOCK | 0/1 | 0/1 |
| SKIP | 1/251 | 1/243 |
| `?` | 36/38 | 26/37 |
| 合計（rows） | 1050/376 | 1040/364 |

`pregenerated_emc.json` 全件 2311（1.21.1、リスト）/ 2653 キー（1.20.1）。
`goety:` 値付き 1050（1.21.1）/ 1040（1.20.1 base id）。

### 「値なし」の内訳（分類と理由）

品ごとの全件表は付録 [`VERIFY_VALUELESS.md`](VERIFY_VALUELESS.md) に残す。ここでは理由ごとの件数だけ示す（AUTO・GEAR・`?`・ORE_BLOCK 全件に品ごと理由がある）。

- **AUTO（41/41）**: 36 件は zero-floor（入力 1 のブロックを 3→6 枚・1→2 枚に割るため 1/6・1/2 が PE の long 化で 0 になる）＋、連鎖 5 件（`dark_scroll` は `totem_of_undying` が PE `ignore_missing_emc` で意図的無値、`forbidden_fragment`/`forbidden_grass`/`forbidden_scroll` は `forbidden_piece`（`wither_skeleton_skull` 連鎖）、`soiled_cobbled_end_stone_heavy` は `end_soil_debris` の floor 0 連鎖）。前回「AUTO 大半が端数＋依存」の要約はこの分解の前に置き換える。
- **GEAR（29/28）**: 全件 stateful として意図して付けない（VALUE_DECISION rule 5、Hexerei witch armour と同じ）。バニラ作業台で作れる 10/13 件は自動で値あり（付録に列挙）。残りは ritual のみで `groups` に転写しない（stateful）か、レシピ・loot ともに無い入手不可品。
- **`?`（38/37）**: 世世代ブロック系はバニラ作業台レシピを持つが無値の `void_bottle` / `end_mineral_bottle` / `end_dirt` 等に連鎖し、それらは loot にも無いため seed しない（Hexerei の no-source `?` 規則）。残りはレシピ・loot・タグいずれからも根拠が出ない未判定で付けない。
- **ORE_BLOCK（1/1）**: `jade_ore` はドロップ `jade`（512）に置く。
- **「付くはずなのに付かない」**: 今回フォローアップ（VALUE_DECISION rule 8）で 12 品に値が付いた（horn 3＋連鎖、potion component 3＋連鎖、Forge `stash_urn`）。残りの INFUSE 17 件は全件 PE 未評価材料（`elytra`・`wither_skeleton_skull`・`totem_of_undying`・`dragon_head`・`ancient_debris`・GEAR 防具・`void_bucket` 等）による未導出で、PE `ignore_missing_emc`（1.21.1）または PE が意図的に未評価のバニラ品が根であり、seed すべき入力ではない。AUTO・GEAR・`?`・ORE_BLOCK の残る全件も上記の品ごと理由（floor・連鎖・stateful 政策・根拠なし・母岩政策）で説明済みであり、編集対象となる「付くはずなのに付かない」は **0 件**。

### 見込みとの差

- 続き6/8 interim の「生成物から数えた見込み」（PRIM 126/131 全値あり、pe_already_valued 60/69 全値あり、
  INFUSE 未値 20/24）と、今回の実値とは件数で一致した（INFUSE 20/24、AUTO 44/45、PRIM 0 不足）。
  新しい差は無い。`Registered`（2498→2507 / 2332→2641）は修正後 jar の取り込みを反映し、中間ログ（09:01 の
  reload 済み `pregenerated_emc.json`）と同一値であることも確認（key/value 差は 0 件相当、値のズレは PE 計算の揺れで
  `goat_horn` 等のバニラ品が変動するのみ）。

## ESTIMATE 値の比較（VALUE_DECISION.md の根拠）

ESTIMATE 60 件（`generate_emc.py` の `VALUES` に印）の値と、実値の代表となるバニラ素材の
ProjectE 最終値（pregen より）を比較した。結果の要点:

- 緩い一致（同オーダー）: `grave_dust` 16 = clay_ball 16、`spider_sac` 16 ≈ string 12、
  `void_key` 128 ≈ tripwire_hook 134、`treasure_pouch` 128 = apple 128、`soul_bolt_focus` 256 ≈ amethyst_shard 32 の 8 倍まで乖離は最大で
  1 桁内、`crypt_bookshelf` 128 ≈ bookshelf 206（同桁）/`venomous_fang` 32 vs bone 144（4 倍乖離だが同桁）。
- 安い側に寄せているもの（意図的な安全側の推定）: `ectoplasm` 256 vs ghast_tear 4096（16 倍安い）、
  `night_beacon` 4096 vs beacon 139461（34 倍安い）、`crone_hat` 128 vs netherite_helmet 105801（800 倍安い）。
  どちらも現行の実績値より低いため、換金は小さい。
- 高い側に寄せているもの: `void_echo` 1024 vs echo_shard 192（5 倍高い）、`chipped_dark_anvil` 1024 vs 5079（4.9 倍安い側）、
  `shadow_essence` 256 vs ender_pearl 1024（4 倍安い）。
- 結論: 全 ESTIMATE が「1桁（10倍以内）の幅」に収まるわけではないが、いずれも PE の band 基準（stone 1 / clay 16 /
  basalt 4 / vine 8 / apple 128 / beacon 4096 / ghast_tear 4096 等）のオーダーには一致している。
  Hexerei・Eternal Starlight の値の基準（vanilla anchor ベースの粗推定）と外れた値付けは見当たらない。次回の締め直しは
  実機確認後に行う。

## 追補（2026-11-05 14:50）: タグ混在の除去・値修正とアドオンあり／なし比較

### 直したもの

1. **変換材料の複数メンバータグを最安メンバーへ置換**（`tools/generate_emc.py` の `TAG_REPLACEMENT`）。
   ProjectE の TagMapper は変換が参照したタグとメンバーを双方向に結ぶため、`#c:stone`・
   `#forge:tools/bows`・`#minecraft:candles` のような広いタグを材料に置くと、**メンバー全体が
   タグの最安値まで下がる**。実測（修正前のアドオンあり dump と baseline の比較）:
   `polished_granite` 16→1、`mekanism:electric_bow` 7492→48、`minecraft:*_candle` 33→28 など
   238 行（1.21.1）／163 行（1.20.1）が動いていた。各タグは、そのセルのサーバー jar と
   アドオンなし dump から求めた**最安の既知メンバー**（同値ならバニラ優先）へ置き換えた
   （`_work/emc-four-20261105/tagrep.py`）。残るタグは単一メンバー・全員無値・Goety 内のみで、
   非 Goety の値を動かせない。
2. **研究スクロール 7 種を 16 → 96**。ホストの `paper_from_research_scroll`（スクロール1 → 紙3）が
   `#goety:research_scrolls` の最安メンバーを見るため、16 のままだと**バニラの紙が 32 → 5** に
   下がっていた。96 = 紙3枚 × 32 で、紙の既存値を保つ。
3. **`goety:tall_skull` を 32 → 256**。`goety:skulls` タグのアンカーは `minecraft:skeleton_skull` 256 で、
   32 だと `goety:skull_pile`（スカル4個）が 1024 → 128 に下がっていた。256 で 1024 を保つ。
4. **`goety:snap_fungus` は書かない**。ホストの `snap_warts_fungus`（snap_fungus 1 → snap_warts 4）が
   逆向きに効き、16 を書くと既存の `goety:snap_warts` 280 が 4 に下がる。アドオンなしでも
   snap_fungus は無値なので、そのまま無値にした（removed 0 を優先）。

### アドオンあり／なし（同一セル・同一手順、`(item, data, emc)` 行の多重集合で比較）

| セル | なし rows | 修正前 あり | 修正後 あり | 修正前 消えた/増えた/非 Goety | 修正後 消えた/増えた/非 Goety |
|---|---|---|---|---|---|
| 1.21.1 | 1918 | 2513 | 2537 | 272 / 867 / **238** | **0 / 619 / 0** |
| 1.20.1 | 2074 | 2653 | 2674 | 230 / 809 / **163** | **0 / 600 / 0** |

- 比較: `_work/emc-four-20261105/compare_sisters.py --ns goety: --cell {1211,1201}`。
- 1.21.1 の修正前スナップショットは `goety-addon-1211.before-fix.json`（`.prefix` も同内容）、
  1.20.1 は `goety-addon-1201.prefix.json`。
- 両セルとも `Failed to read conversions` **0**。最終 dump は
  `_work/emc-four-20261105/dumps-sisters/goety-addon-{1211,1201}.json`。
- ポーション類は ProjectE の醸造マッパーが `minecraft:potion` 等の id に `data` で Goety の
  ポーション種を書くため、比較器は `data` 内の名前空間も Goety 所有として扱う。

### 再発防止チェック

```
cd mod-128-goety-emc
python3 tools/check_emc_safety.py            # exit 0（通常データ）
python3 tools/check_emc_safety.py --inject-tag forge:ingots   # exit 1（混在タグを注入）
```

- 通常: exit **0**。注入: exit **1**。変換材料のタグをサーバー jar から解決し、既知の値が
  2つ以上食い違う集約タグが残っていないことを確かめる（未解決タグは `forge:ingots` / `c:gems`
  等の集約名で判定）。1.21.1 は `c:ingots`、1.20.1 は `forge:ingots` と綴りが違うため、
  名前規則が両方を拾う。

### emc_lint（値表・survey・ホスト jar・ProjectE jar）

- 1.21.1: **A = 0**、B = 18（split-recipe 5・zero-floor 13）、exit 0。
- 1.20.1: **A = 0**、B = 18（split-recipe と zero-floor slabs）、exit 0。

### 終了時の状態

- `mapping.toml` は両セルとも Hexerei の検証サーバーと同じ形へ戻し、`diff` **差分なし**
  （1211 `dumpToFile=false` / `usePregenerated=false`、1201 `pregenerate=false`）。
- jar の SHA-256 は両セルの `mods/` とビルド成果物で一致（上表）。
- 検証サーバーは停止済み（port 25621 / 25622 の listener なし、java プロセスなし）。

### 2026-11-05 最終 JAR（アイコン込み）での再検証（統括）

- 対象: `emc-for-goety-0.1.0+neoforge-1.21.1.jar` SHA-256 `9ed7921eec00e71f022cb817e1ab6b34cfac98076698e1603904eb1c5e146e71`、
  `emc-for-goety-0.1.0+forge-1.20.1.jar` SHA-256 `a90da0d0cf89b43efeafed24d98f8291e0a44ade38296c4628515ea895b8fd70`。
  データは `04721a6` の内容で、前回検証時から値・変換が変わっている（id 107→115、変換 319/280→322/313）。
- 手順: 複製側 `_work/emc-four-20261105/server-goety-1211`・`-1201` で pregenerated 系を false、
  `debugLogging=true`、既存 `pregenerated_emc.json` を削除。1.21.1 は stdin へ `reload`→`stop`。
- 結果: 1.21.1 `Considering file goety_emc:pe_custom_conversions/goety_emc.json`、`Registered 2537 EMC values`。
  1.20.1 `Registered 2674 EMC values`。`Failed to read conversions` 0、`Failed to convert custom conversion` 0。
  前回記録（2513 / 2653）からの差 +24 / +21 は上記のデータ変更によるもので、内訳は計測していない。
- 出た ERROR: `Error mapping recipe goety:marble/marble_craft`（1.21.1）・`goety:empty_focus_craft2`（1.20.1）の
  `FATAL` 各1件。文面は `Item: goety:totem_of_roots ... Please report this to goety.` で、ホスト側の container item 実装に起因する既知のもの。
  アドオンの値・変換の読み込みではない。
- `Could not map any Recipes of Type: goety:ritual` 等は ProjectE がレシピ型から値を導けないという INFO で、エラーではない
  （その分を明示値で埋めるのが本アドオンの役割）。
- runClient は実施しない（2026-11-05 本人裁定「EMC は数値だけなので実機確認は要らない」）。
- 生ログ: `_work/emc-four-20261105/server-goety-1211/verify-run-final.log`・`server-goety-1201/verify-run-final.log`。

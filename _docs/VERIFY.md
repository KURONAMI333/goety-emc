# §6 検証 — EMC for Goety 0.1.0

2026-11-05、共有の `_research/v1211-hosts/server/` と `_research/v1201-hosts/server/` を複製した
`_work/emc-four-20261105/server-goety-1211/`（port 25621）・`server-goety-1201/`（port 25622）で実施。
共有 server は編集していない（複製側のみ `server.properties` の port と `debugLogging = true` を変更し、複製 dir 内で評価）。
ホスト Goety + ProjectE + 本アドオン jar を複製の `mods/` に入れ、headless dedicated server を stdin へ `reload` → `stop` を流して起動した。
実機確認（runClient）は依頼の禁止により未実施。

## 環境

| | 1.21.1 NeoForge | 1.20.1 Forge |
|---|---|---|
| 追加した jar | `emc-for-goety-0.1.0+neoforge-1.21.1.jar`（数B、SHA-256 `8a757152c687e9b8194d02720e5d0fc27f96dc92b04ebbc057333251af9055b3`） | `emc-for-goety-0.1.0+forge-1.20.1.jar`（9660 B、SHA-256 `d7a0309b92ed77d3e27a303958f9b4d719b05f1e041ffef9e314586df0a98e95`） |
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

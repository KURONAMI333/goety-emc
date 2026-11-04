# §0 着工ゲート — EMC for Goety

EMC_ADDON_PLAYBOOK §0 の3点を、対象セルのリリース jar の実コードで確認した（2026-11-05）。

対象 jar（`/tmp/emc_four_jars/`）:

| セル | jar | ファイル |
|---|---|---|
| NeoForge 1.21.1 | `goety-3.2.2.jar` | Goety 3.2.2 |
| Forge 1.20.1 | `goety-2.5.60.3.jar` | Goety 2.5.60.3 |

## 1. ホスト MOD に ProjectE 統合がない

両 jar の全 `.json`・`.toml`・`.mcmeta`・`.properties` を走査し、`pe_custom_conversions` を含むパスは **0 件**。`projecte` のテキスト参照は 1.21.1 の `.class` 1件（照合名 `projectedDistance` の部分文字列、ProjectE と無関係）のみ。

```
goety-3.2.2.jar  entries 22267  pe_custom_conversions paths 0  projecte text refs 1 (false positive: projectedDistance)
goety-2.5.60.3.jar  entries 19866  pe_custom_conversions paths 0  projecte text refs 0
```

## 2. ProjectE Integration（PEI）に対象サポートがない

PEI の 1.21.1・1.20.1 リリース jar を走査し、`goety` への参照は **0 件**。

```
ProjectE_Integration-1.21.1-8.3.1.jar  goety paths []  text refs 0
ProjectE_Integration-1.20.1-7.2.5.jar  goety paths []  text refs 0
```

pe_custom_conversions での確認は REPORT.md §7.5（2026-11-05、PEI 両ブランチ）の同名 addon なし判定と整合する。

## 3. 既存の EMC アドオンがない

REPORT.md §7.5（2026-11-05）：CF「Goety EMC」0件、Modrinth 同語 0件。slug 直引き 3 通りも 404（Ad Astra 行と共通の検索系、正の対照で確認済み）。

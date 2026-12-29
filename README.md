# meishi 3

名刺サイズの、4 キーのワイヤレスマクロパッドです。自作キーボード用の Bluetooth 開発ボード「[modulo dev board](https://biacco42.github.io/modulo-dev-board-guide/)」を載せて、単4形電池 1 本で動きます。

![meishi 3 の完成図](docs/assembly/overview.svg)

**[組み立てガイドを読む](docs/assembly.md)**

## 特徴

- 名刺と同じ 91 × 55 mm。ケースなしで、基板 1 枚のまま使えます
- Bluetooth LE と USB Type-C に対応（nRF5340、[ZMK](https://zmk.dev/)）
- 単4形のニッケル水素電池かアルカリ乾電池 1 本で動作。電源スイッチ付き
- Cherry MX 互換のキースイッチ 4 個
- 部品は 8 個。全部手ではんだ付けできます
- 四隅に M2 の固定穴。ケースを付けることもできます

## 作るには

1. **基板を発注する**: [`fab/modulo-meishi-3-gerber.zip`](fab/modulo-meishi-3-gerber.zip) を基板メーカーに送ります。注文時の設定は[製造データの説明](docs/manufacturing.md)にあります。
2. **部品をそろえる**: [部品表](docs/parts.md)を見てください。
3. **組み立てる**: [組み立てガイド](docs/assembly.md)の順に進めます。ファームウェアの設定も、このガイドにあります。

基板の Rev 1.0 は、発注前の確認が残っています（[仕様書](docs/spec.md) 9 節）。

## 基板

| 表 | 裏 |
|---|---|
| ![基板の表](docs/silk-front.png) | ![基板の裏](docs/silk-back.png) |

基板の裏に入れる作者の署名（ロゴ）は、このリポジトリのデータには入っていません。

## 資料

| 資料 | 内容 |
|---|---|
| [組み立てガイド](docs/assembly.md) | 部品と道具、はんだ付けの手順、ファームウェアの設定、困ったときの確認 |
| [部品表](docs/parts.md) | 型番、仕様、入手先 |
| [製造データ](docs/manufacturing.md) | 発注ファイルと、注文時の設定 |
| [回路図（PDF）](docs/modulo-meishi-3-schematic.pdf) | 1 枚 |
| [仕様書](docs/spec.md) | 設計の内容と、決めた理由 |

KiCad 10 のプロジェクトは [`modulo-meishi-3/`](modulo-meishi-3/) にあります。

## 図とデータの作り直し

KiCad 10 と Python 3 が必要です。

```sh
python3 scripts/export_fab.py               # 製造データ（fab/）
python3 scripts/export_library_print.py     # フットプリントの 1:1 の印刷用シート
python3 scripts/draw_assembly_figures.py    # 組み立てガイドの図
```

## 関連

- [modulo dev board 利用ガイド](https://biacco42.github.io/modulo-dev-board-guide/)
- [zmk-component-modulo](https://github.com/Biacco42/zmk-component-modulo): modulo dev board を ZMK で使うためのモジュール
- [meishi](https://github.com/Biacco42/meishi)、[meishi2](https://github.com/Biacco42/meishi2): これまでの meishi シリーズ

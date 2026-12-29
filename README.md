# meishi 3

名刺サイズの、4 キーのワイヤレスマクロパッドです。自作キーボード用の Bluetooth 開発ボード「[modulo dev board](https://biacco42.github.io/modulo-dev-board-guide/)」を載せて、単4形電池 1 本で動きます。

![meishi 3 の完成図](docs/assembly/overview.svg)

**[組み立てガイドを読む](docs/assembly.md)** ／ **[販売ページ（BOOTH）](https://biacco42.booth.pm/items/9564043)**

- 名刺と同じ 91 × 55 mm。ケースなしで、基板 1 枚のまま使えます
- Bluetooth LE と USB Type-C に対応（nRF5340、[ZMK](https://zmk.dev/)）
- 単4形のニッケル水素電池かアルカリ乾電池 1 本で動作。電源スイッチ付き
- Cherry MX 互換のキースイッチ 4 個
- 部品は 8 個。全部手ではんだ付けできます
- 四隅に M2 の固定穴。ケースを付けることもできます

## ファームウェア

ZMK の設定は [zmk-config-meishi-3](https://github.com/Biacco42/zmk-config-meishi-3) にあります。フォークして、GitHub 上でキーマップを変えてビルドできます。

## 設計データ

modulo dev board を載せたキーボードの設計例として、KiCad のデータと、設計の理由を書いた資料を公開しています。

| 表 | 裏 |
|---|---|
| ![基板の表](docs/silk-front.png) | ![基板の裏](docs/silk-back.png) |

| 資料 | 内容 |
|---|---|
| [`modulo-meishi-3/`](modulo-meishi-3/) | KiCad 10 のプロジェクト。開発基板と電池クリップのフットプリントを含む |
| [仕様書](docs/spec.md) | 回路、寸法、配置と配線、その理由 |
| [回路図（PDF）](docs/modulo-meishi-3-schematic.pdf) | 1 枚 |
| [部品表](docs/parts.md) | 型番と仕様 |
| [製造データ](docs/manufacturing.md) | ガーバーと、製造の条件 |
| [組み立てガイド](docs/assembly.md) | はんだ付けの手順、ファームウェアの書き込み、困ったときの確認 |

基板の裏に入る作者の署名（ロゴ）は、公開しているデータには入っていません。

## 関連

- [modulo dev board 利用ガイド](https://biacco42.github.io/modulo-dev-board-guide/)
- [zmk-component-modulo](https://github.com/Biacco42/zmk-component-modulo): modulo dev board を ZMK で使うためのモジュール
- [meishi](https://github.com/Biacco42/meishi)、[meishi2](https://github.com/Biacco42/meishi2): これまでの meishi シリーズ

## ライセンス

[MIT License](LICENSE)

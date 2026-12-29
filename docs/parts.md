# meishi 3 部品表

- 対象: Rev 1.0
- 部品はすべて手ではんだ付けする。
- 設計の背景は [spec.md](spec.md) を参照。

---

## 1. 基板に載せる部品

| 参照 | 数 | 型番 | メーカー | 仕様 | フットプリント | DigiKey PN |
|---|---|---|---|---|---|---|
| U1 | 1 | modulo dev board Rev 1.0 | — | BLE 開発基板（MDBT53-1M、nRF5340）、40.64 × 17.78 mm、端面スルーホール | `modulo-meishi-3:modulo-dev-board_Rev1.0` | — |
| BT1 | 2 | 82 | Keystone Electronics | 電池クリップ（単4・N・A23 用）、スルーホール、スナップイン | `modulo-meishi-3:BatteryClip_Keystone_82_Pair_1xAAA`（2 個 1 組） | 36-82-ND |
| SW1〜SW4 | 4 | Cherry MX 互換スイッチ（5 ピン） | 好みのもの | PCB マウント。プレートなしで基板に直接はんだ付けする | `Button_Switch_Keyboard:SW_Cherry_MX_1.00u_PCB` | — |
| SW5 | 1 | OS102011MS2QN1 | C&K | スライドスイッチ SPDT、上面で操作、スルーホール、2.0 mm ピッチ | `Button_Switch_THT:SW_Slide_SPDT_Straight_CK_OS102011MS2Q` | CKN9565-ND |
| H1〜H4 | 4 | — | — | 固定穴 Ø2.2 mm、メッキなし（基板の一部） | `MountingHole:MountingHole_2.2mm_M2` | — |

- BT1 は 1 本の電池の両端に 1 個ずつ使うので 2 個。回路図では 1 つの部品（BT1）として扱い、シンボルは KiCad 標準の `Device:Battery_Cell`（ピン 1 が＋、ピン 2 が−）を使う。
- U1 のシンボルは `modulo-meishi-3:modulo-dev-board_Rev1.0`。U1 と BT1 のライブラリは `modulo-meishi-3/lib/` にあり、プロジェクトに登録してある（仕様書 5.4 節、5.9 節）。
- SW1〜SW4 のフットプリントは、5 ピンのスイッチの固定ピン用の穴（Ø1.7 mm）を含む。3 ピンのスイッチも載る。
- U1 については、[modulo dev board 利用ガイド](https://biacco42.github.io/modulo-dev-board-guide/)を参照。

---

## 2. 基板に載せないもの

| 品名 | 数 | 仕様 | 備考 |
|---|---|---|---|
| 単4形乾電池 | 1 | NiMH またはアルカリ | 開発基板が対象とする電池は NiMH とアルカリだけ |
| キーキャップ | 4 | Cherry MX 互換ステム、1u | 好みのもの |
| ゴム足 | 4 | 直径 10 mm 以下、高さ 3 mm 以上 | 裏に出る足とはんだより高いもの。例: 直径 9.5 mm、高さ 3.8 mm |
| M2 低頭ネジ | 4 | 頭の径 4.4 mm 以下 | ケースを付ける場合だけ |

---

## 3. 基板

| 項目 | 内容 |
|---|---|
| 外形 | 91 × 55 mm、角丸 R3 |
| 層 | 2 層、1.6 mm 厚 |

# meishi 3 製造データ

Rev 1.0 の基板の製造データと、設計を照らし合わせた製造の条件です。設計の内容は[仕様書](spec.md)、部品は[部品表](parts.md)にあります。

## 1. ファイル

[`fab/modulo-meishi-3-gerber.zip`](../fab/modulo-meishi-3-gerber.zip) に、ガーバーとドリルが入っています。

| ファイル（zip の中） | 内容 |
|---|---|
| `modulo-meishi-3-F_Cu.gtl`、`-B_Cu.gbl` | 銅箔（表・裏） |
| `modulo-meishi-3-F_Mask.gts`、`-B_Mask.gbs` | レジスト（表・裏） |
| `modulo-meishi-3-F_Silkscreen.gto`、`-B_Silkscreen.gbo` | シルク（表・裏） |
| `modulo-meishi-3-Edge_Cuts.gm1` | 外形と、内側の切り欠き（SWD） |
| `modulo-meishi-3-PTH.drl`、`-NPTH.drl` | ドリル（めっきあり・なし） |

- **ガーバー**: RS-274X、単位 mm（4.6 形式）、Protel 形式の拡張子。シルクはレジストの開口部を除いてあります。部品は全部手ではんだ付けするので、ペーストの層はありません。
- **ドリル**: Excellon、mm。座標の原点はガーバーと同じです。
- 裏面の作者の署名（ロゴ）は入っていません。

作り直すには、次のコマンドを実行します。KiCad の `kicad-cli` を使います。

```sh
python3 scripts/export_fab.py
```

最初に DRC を実行し、エラー、未配線、回路図との不一致が 1 件でもあれば出力しません。

## 2. 基板の仕様

| 項目 | 値 |
|---|---|
| 層数 | 2 |
| 大きさ | 91 × 55 mm |
| 板厚 | 1.6 mm |
| 銅箔 | 1 oz |
| 表面処理 | HASL で足りる |
| 端面スルーホール | なし（開発基板の側にある） |
| 内側の切り欠き | 1 か所（10.7 × 3.5 mm、角の半径 1.0 mm） |

穴は 34 個です。

| 種類 | 径と数 |
|---|---|
| めっきあり（18 個） | ビア 0.3 mm × 1、SW5 のピン 0.8 mm × 3、SW5 の足とキースイッチのピン 1.5 mm × 10、電池クリップ 1.9 mm × 4 |
| めっきなし（16 個） | キースイッチの位置決め 1.7 mm × 8、キースイッチの中心 4.0 mm × 4、固定穴 2.2 mm × 4 |

## 3. Elecrow の仕様との照合

設計ルールは、Elecrow の公開仕様に合わせました。基板の値は、基板のデータから計算したものです。

| 項目 | Elecrow | meishi 3 |
|---|---|---|
| 配線の幅 | 0.15 mm 以上（推奨 0.2 mm 超） | 0.25 mm（信号）、0.5 mm（電源） |
| 配線の間隔 | 0.15 mm 以上 | 0.2 mm 以上。ベタとの間隔は 0.3 mm |
| 最小の穴 | 0.3 mm | 0.3 mm（ビア） |
| アニュラリング | 0.15 mm | 0.15 mm（ビア 0.6／0.3 mm） |
| 穴どうしの間隔 | 0.45 mm | 0.95 mm 以上 |
| 銅箔と外形の間隔 | 0.3 mm | 0.49 mm 以上 |
| シルクの線幅 | 0.15 mm 以上 | 文字と記号は 0.15 mm 以上。部品の外形線は 0.12 mm（U1 の一部は 0.1 mm）で、かすれることがある |
| シルクの文字高 | 0.8 mm 以上 | 0.9 mm 以上 |

出典:

- [Elecrow PCB 製造の仕様](https://www.elecrow.com/pcb-manufacturing.html)
- [Elecrow PCB の Q&A](https://elecrow.com/wiki/q26a-for-pcb-service.html)（アニュラリング、穴の間隔、シルク）

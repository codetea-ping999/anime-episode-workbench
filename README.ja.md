# Anime Episode Workbench

9件のアニメ制作技術を工程別に集約。最初から全機能をつなげず、短いシーンを作れる一つの経路を選び、独立検証するためのソース一覧・QA・オフライン計画CLIです。

[English](README.md) ・ [固定SHA・権利・依存](docs/SOURCES.md) ・ [制作と合格条件](docs/VALIDATION.md)

[アニメ制作補足12件](docs/ANIME_PIPELINE_SUPPLEMENT.md) · [アニメ制作15工程の参考ルート](docs/ANIME_STUDIO_ROUTE_REFERENCES.md)

```mermaid
flowchart LR
 A[許諾済資料] --> B[キャラ・原画]
 B --> C[動画経路選択]
 C --> D[中割り・着彩]
 D --> E[合成]
 E --> F[必要時のみ超解像]
 F --> G[タイムライン編集]
 G --> H[独立品質評価]
 H -->|限定修正| B
```

- 同一性・原画：sd-scripts / FLUX.1
- 動画：初代 HunyuanVideo / Moore-AnimateAnyone
- 線画補間・着彩：AnimeInbet / Style2Paints
- 合成・仕上げ：Synfig / Video2X / Olive

## オフラインCLI
Python 3.11以上、標準ライブラリのみ。外部通信・インストール・モデルロード・生成は行いません。
```sh
python3 workbench.py validate
python3 workbench.py list
python3 workbench.py plan --profile key-art
python3 workbench.py plan --profile controlled-2d
python3 workbench.py plan --profile generated-motion --purpose commercial
python3 workbench.py plan --profile research-inbetween --purpose research
python3 -m unittest discover -s tests -v
```

9件の正式URLとREADME/LICENSE（存在する場合）の固定SHA、GitHub latest非プレリリースを確認。実推論、GPU実測、品質改善、商用適格性は未検証。

**重要**：FLUX dev系重みは非商用条件、schnellはApache-2.0。初代HunyuanVideoはTencent独自条件、README上129フレームの指定解像度では45〜60GBピークVRAM。AnimeInbetはREADME上コード非商用、データCC BY-NC-SA。現行PCで動く、商用できる、完全に統合できるとは断定しません。詳しい条件は[ソース一覧](docs/SOURCES.md)。

独自コード・文書のみMIT。上流ソース・素材・重み・音源は同梱していません。顔・声・楽曲・イラストなどは本人の同意や利用権のあるものだけを使用する前提です。

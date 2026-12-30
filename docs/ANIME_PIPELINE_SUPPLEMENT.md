# Anime pipeline supplement / アニメ制作補足12件

The original nine-item catalog, planner and validation route remain unchanged. These twelve candidates extend storyboard, graph orchestration, character consistency, motion, masks, color, and post-production; no model download, upstream execution, media acquisition, or generated output. All requirements below are **upstream documentation**, not measurements on the user's hardware.

既存9件のCLI・検証ルートはそのまま維持。12件は別添候補として、固定コミットの一次ソースから整理。上流実行・重み取得・著作権素材取得・音楽生成なし。

| Source / 工程 | Runtime / 実行要件 | Rights / 権利 |
|---|---|---|
| [wonderunit/storyboarder](https://github.com/wonderunit/storyboarder/blob/8b81a25c71d5f7ca46e8d5b8e3d4f7b3968f95c2/README.md) · board | Storyboard panels and shot timing; package.json build targets Win/Mac/Linux, current binaries and support unverified.<br>絵コンテとカット設計。package.jsonはWin/Mac/Linux対象、現行実機未確認。 | UNCONFIRMED; No root license or package.json license declared; do not redistribute. User art only. |
| [tencent-ailab/IP-Adapter](https://github.com/tencent-ailab/IP-Adapter/blob/62e4af9d0c1ac7d5f8dd386a0ccf2211346af1a2/README.md) · identity | Reference image conditioning of supported diffusion models; GPU memory depends on base/encoder/resolution, no universal minimum stated.<br>参照画像条件付け。対応ベース・エンコーダー・解像度次第でVRAM変動。 | Apache-2.0; Base checkpoints and FaceID have independent terms; FaceID card license undetermined; only authorized likeness/art. |
| [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI/blob/b1236404b5548be324833da7504bf4152eface82/README.md) · orchestration | Graph runtime; upstream Windows/Linux/macOS, NVIDIA/AMD/Intel/Apple support; model/node hardware requirements differ.<br>グラフ実行基盤。Win/Linux/macOS対応記載あり、ノードとモデルで実機要件が異なる。 | GPL-3.0; Custom nodes, models, data and commercial services have independent terms. Cross-reference comfyui-workflow-doctor, no install. |
| [Doubiiu/ToonCrafter](https://github.com/Doubiiu/ToonCrafter/blob/b0c47ff339c5e5ec45b84d0c6587850f242d41ef/README.md) · interpolation | Generative cartoon interpolation; upstream 320x512 A100 ~24GB/24s at 50 steps, 24–27GB reported; community variants ~10–12GB, Windows port separate.<br>アニメ中割り。上流A100 320x512・50stepで約24GB/24秒、報告24–27GB。軽量版は別実装。 | Apache-2.0; Model card license missing; weights and sketches not cleared by code license. |
| [lllyasviel/FramePack](https://github.com/lllyasviel/FramePack/blob/97fe5dbe06ac1f337ece08935b1076a35eefeeb9/README.md) · motion | Upstream RTX 30/40/50 with fp16/bf16, Linux/Windows, 6GB GPU memory claim; >30GB model downloads; Mac not documented.<br>上流Linux/Windows RTX30/40/50・fp16/bf16、6GB VRAM記載、モデル30GB超。Mac未確認。 | Apache-2.0; Model card license missing; Hunyuan-derived base terms and selected checkpoints differ. Cross-reference baseline HunyuanVideo. |
| [hzwer/Practical-RIFE](https://github.com/hzwer/Practical-RIFE/blob/0ad9b77d61b63121219e605f0c00649ad05aeab0/README.md) · interpolation | Frame interpolation; README CPU FP32 4-thread benchmark with fixed corpus, GPU timing and OS-specific build not verified.<br>フレーム補間。上流CPU FP32 4スレッド測定あり。GPU実測・OS別の導入未確認。 | MIT; README says project downloadable models MIT; linked reference weights have separate provenance; no demo footage. |
| [opentoonz/opentoonz](https://github.com/opentoonz/opentoonz/blob/376c65e9994f3dcc5792e60306c773d391ffe76a/README.md) · animation | Traditional 2D drawing, exposure and animation; Windows/macOS/Linux build docs; current binary not tested.<br>手描き・タイムシート・2Dアニメ。Win/macOS/Linuxビルド資料。 | Modified BSD; Thirdparty and MyPaint brush libraries separate. Cross-reference baseline Synfig; assets require permission. |
| [SkyTNT/anime-segmentation](https://github.com/SkyTNT/anime-segmentation/blob/55d874013a2811cdf59c365059174c7823acf5b4/README.md) · mask | Anime foreground segmentation; README lists training accelerator choices including CPU/GPU; no fixed inference VRAM.<br>アニメ前景のマスク抽出。学習オプションCPU/GPU等、推論VRAM値は未確認。 | Apache-2.0; Card skytnt/anime-seg Apache-2.0; training dataset and input images separate terms. |
| [robbyant-research/AniDoc](https://github.com/robbyant-research/AniDoc/blob/77e0696cea9df7bb1cd2c254ba21639d3a6ab8f8/README.md) · color | Reference-guided line art colorization; Linux, upstream RTX5000 32GB test, inference ~14GB, training 8xA100 80GB.<br>線画着彩。Linux・上流RTX5000 32GBで推論約14GB、学習8×A100 80GB。 | Apache-2.0; AniDoc model MIT card, mandatory SVD custom terms and CoTracker card CC-BY-NC-4.0. Hold commercial use until all terms cleared. |
| [NatronGitHub/Natron](https://github.com/NatronGitHub/Natron/blob/b67c590acf5f44defe73a919e54eb2bd511c8780/README.md) · composite | Node compositor; upstream Windows 10+, Linux x86-64/aarch64, macOS14+ arm64/Intel, OpenGL2 viewer; plugins vary.<br>ノード合成。Win10+、Linux x86-64/aarch64、macOS14+ arm64/Intel、OpenGL2。 | GPL-2.0-or-later; Distributed binaries include other licenses; plug-ins and source assets independently reviewed. |
| [nagadomi/waifu2x](https://github.com/nagadomi/waifu2x/blob/cc385f97a9debfe611316aabfd5d8bb30ba2dbeb/README.md) · upscale | Anime-image denoise/upscale; original Torch/CUDA NVIDIA stack; Windows alternatives separate; no general Mac performance claim.<br>静止画の超解像・ノイズ低減。旧Torch/CUDA、Windows代替は別。Mac速度未確認。 | MIT; NOTICE and checkpoints need separate audit. README identifies sample character as CC BY-NC; do not copy. Cross-reference baseline Video2X. |
| [Lightricks/LTX-Video](https://github.com/Lightricks/LTX-Video/blob/50f0aef1297574a4b29acbdb874e3a363a6d5f2e/README.md) · motion | Upstream tested Python3.10.5 CUDA12.2; MPS PyTorch2.3.0 tested, specific variants differ; newer LTX-2.5 separate repo. No M1 or OMEN benchmark.<br>上流Python3.10.5 CUDA12.2、MPS PyTorch2.3.0テスト記載。モデル別。最新LTX-2.5は別リポ。 | Apache-2.0; Model card custom license; legacy v0.9.5 mentions OpenRail-M, exact version terms mandatory; later LTX-2 community terms separate. |

Model card metadata and exact revisions: [annex lock](../anime-pipeline-supplement.lock.json). Absence of a license field is **not permission**. Model files were not opened; code licenses, checkpoint terms, training datasets, user inputs, rendered assets and downstream commercial rights require independent checks.

## Workflow / 制作工程

1. Board and timing: Storyboarder candidate → authorized in-house original keyframes; determine cuts before inference.
2. Identity/segmentation: IP-Adapter and mask candidate; compare key landmarks and matte edges. Keep source art unchanged.
3. Motion: one candidate only (ToonCrafter for between-key poses, FramePack or LTX-Video for video inference); use direct manual animation if model compatibility or budget fails.
4. Color: AniDoc candidate or manual OpenToonz. Check outlines, palette and temporal consistency before post-processing.
5. Composite: Natron; optional RIFE or waifu2x/previous Video2X only after color & cut QC. Do not interpolate across shots; export and verify silent result.

工程ごとに1候補。既存のsd-scripts、Flux、HunyuanVideo、Moore-AnimateAnyone、AnimeInbet、style2paints、Synfig、Video2X、Oliveを消さない。FramePackはHunyuanVideo系、ToonCrafter/RIFEはAnimeInbetの比較対象、AniDocはstyle2paintsの比較対象、OpenToonzはSynfigの代替、waifu2xはVideo2Xとの重複、ComfyUIは既存の ComfyUI Workflow Doctor の診断観点を参照するだけ。独立した実行環境の互換性を先に検査する。

## Acceptance gates / 品質ゲート

| Stage | Pass / 合格条件 | Reject / 差し戻し |
|---|---|---|
| Board | 3-second original silent test; shot IDs, durations, intended aspect and endpoints locked. / カットID・尺・縦横比固定 | Missing intent, changed shot length. |
| Identity and mask | Compare same-scale face, silhouette, outfit, key colors to reference; inspect alpha on light/dark backgrounds. / 顔・輪郭・服・色・マスク照合 | Identity drift, holes, halos, missing details. |
| Motion and interpolation | Inspect every frame and endpoints; split at scene boundaries; compare source poses, continuity, held frames and duplicate/ghost frames. / 全フレーム・境界・原画照合 | Morphing, added limbs, smeared eyes, cut interpolation. |
| Color and composite | Match approved palette across shot; test clean mattes, edges and layer order; non-destructive source preservation. / 色・合成順・マスク・原本保持 | Color flicker, leakage, clipping, unexpected assets. |
| Upscale/export | Compare before/after at native resolution; ensure dimensions, frame count, duration, silence and decoding. / 解像度・フレーム・無音・全フレームデコード | Invented detail, ringing, playback mismatch. |

Proposed runtime budget: start with 3-second test and one retry, record model revision, seed, input hash, peak VRAM/unified memory, RAM, elapsed time, frame count, and quality rejection reason. Stop on resource contention or out-of-memory. Mac 64 GB unified memory is not equivalent to NVIDIA VRAM or CUDA; Linux recommendations are not Windows-native guarantees. On 16 GB OMEN, do not assume 24 GB ToonCrafter will fit; even ~14 GB AniDoc requires overhead and exact dependency clearance. No host execution was performed.

人の容姿は本人同意、キャラ・原画は自作または明示許諾済み、提供素材のみ。既存作品・楽曲・録音・ロゴの外部取得や無断再現は禁止。試作は無音とする。外部アップロードや公開は別途承認。特にAniDoc依存CoTrackerの非商用表示、StoryBoarderのライセンス不明、LTXモデル版別条件を解消するまでは再配布・商用採用しない。

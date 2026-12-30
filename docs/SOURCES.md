# Pinned source review / 固定ソース一覧

Reviewed UTC: 2026-12-30T15:28:59+00:00

GitHub detection is separate from actual code, checkpoint, dependency, dataset, and media conditions. Latest non-prerelease metadata does not necessarily indicate product stability.

## [kohya-ss/sd-scripts](https://github.com/kohya-ss/sd-scripts)
- Pinned source: [88ff6b5391e8](https://github.com/kohya-ss/sd-scripts/blob/88ff6b5391e89822d0463df8769591273d0d28b1/README.md); [LICENSE](https://github.com/kohya-ss/sd-scripts/blob/88ff6b5391e89822d0463df8769591273d0d28b1/LICENSE.md); GitHub detected license: `Apache-2.0`.
- Latest GitHub non-prerelease: [v0.13.1](https://github.com/kohya-ss/sd-scripts/releases/tag/v0.13.1) at `88ff6b5391e89822d0463df8769591273d0d28b1`.
- Purpose: Training and LoRA scripts for supported diffusion architectures; training is not a guarantee of character identity. / 対応拡散モデルの学習・LoRA作成。同一性を保証しない。
- Runtime: Windows instructions Python 3.10.x, PyTorch >=2.6/CUDA appropriate; training memory varies with base, resolution and optimization. / Windows手順Python 3.10、PyTorch 2.6以上・対応CUDA。VRAMはベース・解像度・最適化で変動。
- Rights: Apache-2.0 code; base checkpoints, training images, adapters and derived weights are separate rights checks. / コードApache-2.0。基盤重み・学習画像・アダプタ・派生重みの条件は別。

## [black-forest-labs/flux](https://github.com/black-forest-labs/flux)
- Pinned source: [802fb4713906](https://github.com/black-forest-labs/flux/blob/802fb4713906133fcbd0d8dc5351620ca4773036/README.md); [LICENSE](https://github.com/black-forest-labs/flux/blob/802fb4713906133fcbd0d8dc5351620ca4773036/LICENSE); GitHub detected license: `Apache-2.0`.
- Latest non-prerelease: none returned.
- Purpose: FLUX.1 open-weight inference and editing code, variant-dependent; identity still requires test. / FLUX.1推論・画像編集。機能はモデル版依存。同一性は別検証。
- Runtime: README Python 3.10, optional NVIDIA TensorRT recipe; no universal VRAM claim. / Python 3.10手順。任意NVIDIA TensorRT。万能な必要VRAM値は確認していない。
- Rights: Apache-2.0 code; schnell Apache-2.0 weights, dev variants non-commercial model license; commercial inference requires reviewing exact variant and obtaining necessary license. Output terms distinct. / コードApache-2.0。schnell重みApache-2.0、dev系重み非商用条件。商用推論は選択版・個別許諾を確認。出力条件は別。

## [Tencent-Hunyuan/HunyuanVideo](https://github.com/Tencent-Hunyuan/HunyuanVideo)
- Pinned source: [4eda9cb44c3b](https://github.com/Tencent-Hunyuan/HunyuanVideo/blob/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e/README.md); [LICENSE](https://github.com/Tencent-Hunyuan/HunyuanVideo/blob/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e/LICENSE.txt); GitHub detected license: `NOASSERTION`.
- Latest non-prerelease: none returned.
- Purpose: Text-to-video model and research framework; the linked original release, not 1.5 or I2V. / 動画生成の研究モデル。リンク先は初代であり1.5/I2Vとは別。
- Runtime: README Linux/NVIDIA CUDA, batch 1: 45 GB peak for 544x960x129; 60 GB for 720x1280x129; 80 GB recommended. / READMEのLinux/NVIDIA CUDA、batch1、544x960x129は45GB、720x1280x129は60GB、80GB推奨。
- Rights: Tencent Hunyuan community terms: territory excludes EU/UK/South Korea; acceptable-use, redistribution, large-scale commercial and output restrictions. Not standard Apache/MIT. Check exact code/model terms. / Tencent独自条件。EU・英国・韓国対象外、利用規約・再配布・大規模商用・出力制約あり。Apache/MITではない。正確な版を確認。

## [MooreThreads/Moore-AnimateAnyone](https://github.com/MooreThreads/Moore-AnimateAnyone)
- Pinned source: [a914ef38aae3](https://github.com/MooreThreads/Moore-AnimateAnyone/blob/a914ef38aae3733c2f02f29853dd0593372e0cc9/README.md); [LICENSE](https://github.com/MooreThreads/Moore-AnimateAnyone/blob/a914ef38aae3733c2f02f29853dd0593372e0cc9/LICENSE); GitHub detected license: `Apache-2.0`.
- Latest non-prerelease: none returned.
- Purpose: Reenact pose/face motion using a reference image, not a fully controlled episode generator. / 参照画像のポーズ・表情を駆動。全話一貫生成ではない。
- Runtime: Python >=3.10, CUDA 11.7 recommended; SD1.5 and multiple weights; reported flicker, background artifacts, scale mismatch issues. / Python 3.10以上、CUDA 11.7推奨、SD1.5等複数重み。README上チラつき・背景・スケール問題。
- Rights: Apache-2.0 code; AnimateAnyone, face weights, SD1.5, VAE, encoder and DWPose separate terms; consent required. / コードApache-2.0。AnimateAnyone・顔重み・SD1.5・VAE・encoder・DWPoseの個別条件、本人同意。

## [lisiyao21/AnimeInbet](https://github.com/lisiyao21/AnimeInbet)
- Pinned source: [cc5554feb9d8](https://github.com/lisiyao21/AnimeInbet/blob/cc5554feb9d8943f1fc5f0b90854ef15cd3e8335/README.md); No standard LICENSE endpoint returned; see README terms; GitHub detected license: `not detected`.
- Latest non-prerelease: none returned.
- Purpose: Geometrized cartoon line inbetweening with vertex correspondence and graph fusion. / 線画の頂点対応・グラフ融合による中割り。
- Runtime: README Python 3.8, PyTorch 1.7.0, CUDA 10.1; old environment, no measured VRAM. / README Python 3.8、PyTorch 1.7.0、CUDA10.1。旧環境、VRAM未測定。
- Rights: No standard license file detected; README code non-commercial only, ML240 data CC BY-NC-SA 4.0; checkpoints separately verify. Reference only for commercial plan. / 標準ライセンスファイル未検出。READMEコード非商用、ML240データCC BY-NC-SA 4.0。重みも要確認、商用計画は参照のみ。

## [lllyasviel/style2paints](https://github.com/lllyasviel/style2paints)
- Pinned source: [a0d164d6a8a6](https://github.com/lllyasviel/style2paints/blob/a0d164d6a8a69fa4a87139bcd193291057f4ca39/README.md); [LICENSE](https://github.com/lllyasviel/style2paints/blob/a0d164d6a8a69fa4a87139bcd193291057f4ca39/LICENSE); GitHub detected license: `Apache-2.0`.
- Latest non-prerelease: none returned.
- Purpose: Assisted line-art coloring, not time-coherent frame sequence coloring by itself. / 線画着彩支援。フレーム間で色を維持する保証はない。
- Runtime: README V4.5 packaged Windows x64; no complex Python/CUDA setup claimed, V5 not released; package provenance review. / V4.5 Windows x64配布、複雑なPython/CUDA不要との記載。V5未公開。配布物来歴を確認。
- Rights: Apache-2.0 code; README permits commercial use of colorized images, but source artwork and bundled weights/packages need separate rights and integrity review. / コードApache-2.0。READMEは着彩出力の商用利用可と記載。原画権利・同梱重み・配布物条件は別。

## [synfig/synfig](https://github.com/synfig/synfig)
- Pinned source: [83317696ffcb](https://github.com/synfig/synfig/blob/83317696ffcb0ce11fe8fafc5e102096212f9fb8/README.md); [LICENSE](https://github.com/synfig/synfig/blob/83317696ffcb0ce11fe8fafc5e102096212f9fb8/LICENSE); GitHub detected license: `GPL-3.0`.
- Latest GitHub non-prerelease: [v1.5.5](https://github.com/synfig/synfig/releases/tag/v1.5.5) at `79bf708e2483cba678fc93f0ecf48b2178263795`.
- Purpose: 2D vector animation editor for tweening and compositing, alternative controlled production path. / 2Dベクターアニメ・補間・合成。制御しやすい制作経路。
- Runtime: Windows/Linux/macOS packages; exact selected build and project interchange test, no model inference requirement. / Windows/Linux/macOS配布。選択ビルドとデータ交換を検証。モデル推論不要。
- Rights: GPL-3.0 software; individual plugins/assets/output intellectual property separate. Separate app rather than redistribution. / GPL-3.0ソフト。プラグイン・素材・出力の権利は別。再配布せず独立アプリ候補。

## [k4yt3x/video2x](https://github.com/k4yt3x/video2x)
- Pinned source: [7db9c18d6278](https://github.com/k4yt3x/video2x/blob/7db9c18d6278bbad9c3eda0e4e4ae210f9a688eb/README.md); [LICENSE](https://github.com/k4yt3x/video2x/blob/7db9c18d6278bbad9c3eda0e4e4ae210f9a688eb/LICENSE); GitHub detected license: `AGPL-3.0`.
- Latest GitHub non-prerelease: [6.4.0](https://github.com/k4yt3x/video2x/releases/tag/6.4.0) at `a96bda9b4d79616cc6b71b94e6945146b5b4d509`.
- Purpose: Video super-resolution and frame interpolation framework using multiple model backends. / 複数モデルを扱う動画超解像・フレーム補間。
- Runtime: README precompiled binaries AVX2; Vulkan GPU. Real-ESRGAN/Real-CUGAN/RIFE use ncnn/Vulkan; Mac native not proven by container availability. / README配布バイナリAVX2、Vulkan GPU。Real-ESRGAN/Real-CUGAN/RIFE ncnn/Vulkan。コンテナ記述はMacネイティブ実証ではない。
- Rights: AGPL-3.0 project; backend and checkpoint terms separately; avoid automatic distribution/network deployment. / AGPL-3.0。バックエンド・重み別条件。自動再配布・ネットワーク公開なし。

## [olive-editor/olive](https://github.com/olive-editor/olive)
- Pinned source: [7e0e94abf661](https://github.com/olive-editor/olive/blob/7e0e94abf6610026aebb9ddce8564c39522fac6e/README.md); [LICENSE](https://github.com/olive-editor/olive/blob/7e0e94abf6610026aebb9ddce8564c39522fac6e/LICENSE); GitHub detected license: `GPL-3.0`.
- Latest non-prerelease: none returned.
- Purpose: Non-linear video editing, timeline and export; not AI generation. / ノンリニア映像編集、タイムライン・書出し。AI生成ではない。
- Runtime: Windows/macOS/Linux; README lists 0.1 alpha and 0.2 unstable development build; no latest non-prerelease found. / Windows/macOS/Linux。READMEは0.1 alpha、0.2不安定開発版。latest非プレリリース未検出。
- Rights: GPL-3.0 software; codecs, assets, music, fonts and distribution terms separately. / GPL-3.0ソフト。コーデック・素材・音楽・フォント・配布条件は別。

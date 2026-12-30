# Production and acceptance gates / 制作・品質ゲート

Build an original, permitted 3–5 second sequence before expanding to full episodes. Begin with a single reference sheet, fixed output size/aspect ratio/frame rate, a short shot list and source rights. Do not train on scraped or unapproved faces, artwork, voices or other personal material. Use synthetic references or rights-cleared originals.

| Stage | Evidence to preserve | Reject when |
| --- | --- | --- |
| Scope | authorized character sheet, palette, shot list, frame rate, permitted data and model licenses | uncertain permissions or unapproved transfer |
| Identity and key art | actual reference and generated/painted keyframes, seed, base + adapter version and hash | eyes, hair, costume, age, silhouette, hand anatomy diverge |
| Motion | pose/conditioning, actual decoded frames, clip timestamps and camera | flicker, duplicated limbs, missed frames, face/body drift, unintended cut |
| Line inbetween | held-out original midpoint if available; skeleton/contour and temporal review, timing consistency | edge tangles, occlusion failures, thin lines lost |
| Color | palette swatches and baseline line art, adjacent frame comparison | palette drift, bleed, incorrect occlusion, edge softening |
| Assembly | editable tracks/layers, alpha and color space, frame indexes, audio optional | baked-in source overwritten, compositor mismatch, dropped frames |
| Restoration | paired output/input at identical crop and scale; compare line thickness, face, colors and temporal shimmer | apparent detail created in wrong places, ringing, geometry mutation |
| Final edit | actual decoded frame count/fps, duration, resolution, export and restart proof | source overwritten, invalid media, rights or quality not reviewed |

With a ground-truth matched reference, PSNR/SSIM on aligned crops may be supplemental; they cannot establish character consistency or artistic quality. Sample 3–5 prompts/poses and multiple seeds. Inspect distinctive landmarks, silhouette overlap, clothing and color, occlusion transitions, frame time continuity, camera/stage timing and a human review sheet including rejected outputs. For interpolation keep start/end and held-out midpoint fixed; compare at identical timestamps. For upscaling compare same scale/crop and inspect animation shimmer separately.

## Environments and cost

- Do not combine incompatible dependency generations: AnimeInbet's README environment is legacy, sd-scripts is much newer. Keep isolated environments and versioned interchange files.
- Original HunyuanVideo's disclosed requirements (45–60 GB specified sizes) exceed typical 16/24 GB devices; no assumption that quantized third-party builds or Apple MPS work. Measure the exact alternative separately if reviewed. FLUX fine-tuning memory depends on selected architecture, dimensions, batch and optimizations.
- Video2X upstream precompiled binaries require AVX2, Vulkan GPU; no implication Apple Silicon native because a container is listed. Verify the exact build, decoder, interpolation and output with a tiny non-sensitive fixture.
- Measure wall-clock stages, peak process/GPU memory, actual decode, storage and total runtime. Keep source frames, editable project, final video and comparison separate. Never auto-install or modify an existing creative environment.

## Rights and security

- Code licenses do not establish checkpoint, adapter, dataset, plug-in, dependency, output or reference-media permissions. Review exact package hash, provenance, software vulnerabilities, release terms, distribution obligations and external endpoints before a trial.
- FLUX schnell/dev code and model rights differ. Do not treat dev checkpoint's output clauses as a commercial inference license. Hunyuan community terms restrict territory, use, distribution, commercial scale and outputs. Check exact agreement. AnimeInbet code/dataset non-commercial; link for reference, do not schedule commercial runs.
- Moore-AnimateAnyone uses face/pose inputs. Use authorized footage only, no person impersonation without permission, no external upload of personal footage or character sheets. Never enable network/share services automatically. Treat checkpoint formats and installers as untrusted.
- Style2Paints colorized-output permission in README does not cure rights to source artwork or bundled binaries/model weights. Synfig, Olive and Video2X have copyleft licenses; review separate distribution and plugin/model terms.
- Music isn't required for this workflow. If later added, use original or authorized material, not copyrighted track reconstruction or fetching. No audio, model or third-party media is included.

## 日本語の最小検証

3〜5秒、参照・尺・画角・解像度を固定。キャラの目・髪・衣装・輪郭、時間方向のチラつき・人体破綻、中割りの線・着彩のパレット、超解像前後を分離採点。実行環境・生成時間・メモリを実測して、原画と失敗例を並べ、人が最終判断。Mac/Windows/GPUの可否や商用利用を上流の表だけで断定しない。既存プロジェクトは上書きせず別出力とする。

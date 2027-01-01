# Anime Episode Workbench

Nine independently reviewed upstream projects for a staged anime production workflow. Select a small route and measure each stage before adding a component. This is a source catalog and offline planning/QA toolkit, not a ready-to-run episode generator.

[日本語](README.ja.md) · [Pinned sources and rights](docs/SOURCES.md) · [Acceptance and integration protocol](docs/VALIDATION.md)

[Twelve supplementary anime-pipeline references](docs/ANIME_PIPELINE_SUPPLEMENT.md) · [Fifteen-stage anime studio reference route](docs/ANIME_STUDIO_ROUTE_REFERENCES.md)

```mermaid
flowchart LR
 A[Authorized reference] --> B[Identity / key art]
 B --> C[Choose motion route]
 C --> D[Line inbetween / color]
 D --> E[Controlled assembly]
 E --> F[Optional restoration]
 F --> G[Timeline edit]
 G --> H[Independent QC]
 H -->|small correction| B
```

- Identity: sd-scripts / FLUX.1
- Motion: HunyuanVideo (original) / Moore-AnimateAnyone
- Line inbetween/color: AnimeInbet / Style2Paints
- Assembly and output: Synfig / Video2X / Olive

## Offline usage

Python 3.11+, standard library only. Lists sources and plans without network requests, installations, models, image/audio/video generation, or execution of an upstream tool.

```sh
python3 workbench.py validate
python3 workbench.py list
python3 workbench.py plan --profile key-art
python3 workbench.py plan --profile controlled-2d
python3 workbench.py plan --profile generated-motion --purpose commercial
python3 workbench.py plan --profile research-inbetween --purpose research
python3 -m unittest discover -s tests -v
```

The source catalog records nine exact GitHub repositories, reviewed README and LICENSE commit references (where available), and latest non-prerelease GitHub release metadata. Release metadata is not a compatibility or stability attestation. Training or inference, GPU benchmarks and scene production have not been conducted.

**Important rights and hardware boundaries:** FLUX dev weights have non-commercial model terms; schnell uses Apache-2.0 weights. HunyuanVideo original uses Tencent community terms and upstream reports 45–60 GB peak VRAM for specified 129-frame configurations. AnimeInbet's README specifies code as non-commercial with dataset CC BY-NC-SA. None is automatically approved for commercial deployment. The separate [source catalog](docs/SOURCES.md) lists exact distinctions.

Only original code and documentation are MIT here. No upstream source, models, assets, checkpoints, recordings or music are bundled.

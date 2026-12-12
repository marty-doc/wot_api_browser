# WoT client resource file types

Short purpose notes for the 56 extension buckets found by the 2026-12-12 EU client `res` scan. Counts are in [catalog.json](catalog.json); this page describes likely/known roles, not a claim that every binary layout has been decoded.

## Confidence legend

- **Documented** — purpose supported by BigWorld documentation or a format-specific technical source.
- **Strong identification** — purpose is supported by WoT-specific tooling or consistent ecosystem usage, but the exact client variant/layout still needs validation.
- **Generic** — common format meaning; the particular WoT usage/path should be checked.
- **Unconfirmed** — extension alone is insufficient to identify its internal format safely.

## BigWorld / WoT engine resources

| Extension | Short description and purpose | Confidence / research note |
|---|---|---|
| `.model` | BigWorld model definition: describes a model's visual composition, nodes, geometry references, materials and animation/action data. | Documented family; inspect WoT XML/binary variant before asserting exact schema. |
| `.visual_processed` | WoT processed visual/surface description for a 3D model; links visual structure, render sets/materials and geometry resources. | Strong WoT identification; processed binary layout requires reverse engineering. |
| `.primitives_processed` | Processed geometry data: vertex and index buffers, and potentially BSP/collision-related data. | Strong WoT identification; geometry role supported by BigWorld primitive documentation and WoT tooling. |
| `.cdata_processed` | Processed chunk/space data. In map resources this can hold terrain/chunk payloads such as terrain height and hole data. | Strong identification for map contexts; exact subtypes depend on path/content. |
| `.anim_processed` | Processed animation resource, likely compiled/packed animation data used by model animation systems. | Strong family-level inference from BigWorld animation pipeline; exact WoT container/layout unconfirmed. |
| `.atlas_processed` | Processed texture-atlas resource, likely atlas metadata or packed atlas data used by rendering/UI. | Strong family-level inference; exact layout unconfirmed. |
| `.havok` | Havok physics/collision resource. WoT map tooling identifies convex collision hull data in these resources. | Strong WoT identification; shape coverage and version need per-file validation. |
| `.mfm` | BigWorld material definition/resource (material properties and references to textures/effects). | Strong family-level identification; confirm schema from representative client samples. |
| `.texformat` | Texture-format/texture-detail configuration metadata used by the BigWorld texture pipeline. | Documented association in BigWorld File Grammar Guide; exact client usage to verify. |
| `.font` | Processed font resource generated/consumed by the BigWorld font pipeline. | Documented family-level purpose; binary details unconfirmed. |
| `.vt` | Unknown WoT resource bucket. The extension may suggest a virtual-texture-related asset, but this is not established by the scan. | Unconfirmed; inspect magic bytes, paths and references before naming it virtual texture. |
| `.vfxbin` | Compiled/packed visual-effects resource; WoT tooling supports it alongside editable VFX sources. | Strong WoT identification; binary layout unconfirmed. |
| `.effbin` | Compiled/packed effect resource corresponding to effect definitions. | Strong WoT tooling evidence; exact relationship to `.vfxbin` must be established from samples. |
| `.fxo` | Compiled shader/effect object. BigWorld documentation describes shader `.fxo` as an offline-built resource that can be used without source `.fx` files. | Documented. |
| `.prefab` | Reusable prefab/assembled object definition used by WoT content tools; can package a hierarchy of placed/linked assets. | Strong WoT tooling evidence; exact schema/version unconfirmed. |
| `.track` | Track/chassis-related resource in WoT modelling workflows; likely stores track animation or track geometry/placement data. | Strong contextual identification; exact contents need sample inspection. |
| `.seq` | Sequence resource used to describe ordered animation/effect actions or timeline events. | Strong WoT tooling evidence; exact grammar unconfirmed. |
| `.unbound` | Unknown engine/client resource category. Name alone is not enough to infer semantics. | Unconfirmed. |
| `.ssm` | Unknown client resource category; do not assume it is a sound format solely from the suffix. | Unconfirmed. |

## Images, media, audio and UI

| Extension | Short description and purpose | Confidence / research note |
|---|---|---|
| `.dds` | DirectDraw Surface texture container; commonly stores GPU-ready textures, mipmaps and block-compressed texture data. | Documented generic format; inspect DXGI/D3D format and mip layout per file. |
| `.png` | Portable Network Graphics raster image; lossless images used for UI, icons and other 2D assets. | Generic standard format. |
| `.jpg` | JPEG compressed raster image, typically photographic/background imagery. | Generic standard format. |
| `.swf` | Adobe Flash/SWF movie or UI asset; the client inventory includes GUI Flash resources. | Generic format and client path evidence. |
| `.swc` | Flash component library/archive (SWF component package), typically used by Flash authoring/runtime workflows. | Generic; specific WoT use unconfirmed. |
| `.webm` | WebM audiovisual media container, typically video with audio. | Generic standard format. |
| `.usm` | CRI Movie/USM game-video container, commonly used for pre-rendered cutscenes and intro videos. | Strong format-family identification; codec/stream details vary. |
| `.bnk` | Wwise SoundBank container holding audio event metadata and/or embedded sound data used by the game's audio system. | Strong identification from Wwise convention and WoT audio paths; confirm version. |
| `.srt` | SubRip subtitle text file with timestamped subtitle cues. | Generic standard format; whether used as subtitles or another text payload should be path-checked. |
| `.ttf` | TrueType font file containing scalable font outlines and metrics. | Generic standard format. |
| `.ies` | IES photometric light profile describing a luminaire's light-intensity distribution. | Generic standard format; likely lighting/rendering asset. |

## Scripts, configuration, localization and text

| Extension | Short description and purpose | Confidence / research note |
|---|---|---|
| `.pyc` | Compiled Python bytecode module; client scripts can be distributed as bytecode rather than source. | Documented Python/BigWorld use; bytecode version must be identified from header. |
| `.xml` | XML structured text used for engine/game configuration, definitions and resource descriptions. | Documented BigWorld usage; semantics depend on filename and path. |
| `.def` | BigWorld entity definition file describing entity properties, methods and related schema used by client/server entity systems. | Documented BigWorld convention. |
| `.json` | JSON structured data/configuration document. | Generic; inspect individual schema. |
| `.js` | JavaScript source used by embedded web/UI components or tooling. | Generic; usage depends on path. |
| `.mjs` | JavaScript ECMAScript module source. | Generic; usage depends on path. |
| `.css` | Cascading Style Sheets used to style web/HTML UI. | Generic standard format. |
| `.scss` | Sass stylesheet source, usually compiled to CSS. | Generic; runtime use vs build-time source must be checked. |
| `.html` | HTML document or embedded web UI page. | Generic standard format. |
| `.mo` | GNU gettext compiled message catalog used for localized UI strings. | Strong identification from standard gettext format; verify magic bytes. |
| `.yaml` | YAML structured configuration/data text. | Generic; inspect individual schema. |
| `.ini` | INI-style key/value configuration text. | Generic. |
| `.config` | Configuration file; contents/grammar depend on application component. | Unconfirmed until content inspected. |
| `.settings` | Settings/preferences data; likely component-specific configuration. | Unconfirmed until content inspected. |
| `.txt` | Plain text data/documentation. | Generic. |
| `.md` | Markdown documentation text. | Generic. |
| `.csv` | Comma-separated tabular text data. | Generic. |
| `.pth` | Ambiguous suffix. Could represent a path/config file or another application-specific binary/text resource. | Unconfirmed; inspect contents and location. |
| `.pubkey` | Public-key material used for signature verification or cryptographic trust. | Strong identification from observed WoT filenames such as login/replay signing keys; encoding/algorithm needs inspection. |
| `Hidden files` | Bucket for dot-prefixed filenames (for example, `.gitignore`-style names); not a single file format. | Classification bucket only; each file's content type is independent. |

## Archives and opaque data

| Extension | Short description and purpose | Confidence / research note |
|---|---|---|
| `.pak` | Package/resource archive. In this client scan, many `.pak` files are under CEF locale/resource folders and likely belong to Chromium Embedded Framework resources. | Generic archive meaning plus observed CEF paths; do not treat all PAK variants as identical. |
| `.pck` | Package/container-like resource file. The exact format is not established by the extension alone. | Unconfirmed; inspect header and references. |
| `.bin` | Generic binary payload; may represent map layout or other structured engine data depending on path. | Context-dependent; WoT map tooling documents a `space.bin` map-layout resource, but not every `.bin` is that format. |
| `.dat` | Generic application data blob. The observed `icudtl.dat` is ICU data used by Chromium/CEF. | Context-dependent; do not generalize from one filename. |
| `.ts` | Ambiguous extension: may mean MPEG transport stream, TypeScript source, or an application-specific resource. | Unconfirmed; inspect signature/path before assigning meaning. |
| `.usm` | See media section: CRI USM video container. | Strong format-family identification. |
| `.texanim` | Likely texture-animation descriptor/resource, but the exact WoT grammar and payload are not documented by the sources reviewed. | Tentative; verify by references and sample parsing. |

## Research priorities

1. Inspect representative headers and payloads for the highest-count engine formats: `.model`, `.visual_processed`, `.primitives_processed`, `.cdata_processed`, `.dds`, `.pyc`.
2. Correlate paths and references for `.havok`, `.vfxbin`, `.effbin`, `.anim_processed`, `.atlas_processed`, `.mfm`, `.track` and `.seq`.
3. Keep `UNKNOWN`/unconfirmed status for ambiguous suffixes (`.vt`, `.ssm`, `.unbound`, `.pck`, `.pth`, `.ts`) until actual file evidence confirms them.
4. Never infer a binary layout from the extension alone. Record magic bytes, version, sample path, sizes, parser result and confidence.

## Sources

- BigWorld Client Programming Guide — resource paths, configuration, entity resources, animation pipeline and generated resource types: https://howarduong.github.io/github.io/doc/html/client_programming_guide/client_programming_guide.html
- BigWorld File Grammar Guide — `.cdata`, `.fxo`, `.primitives`, `.visual`, `.texformat` and XML resource grammars: https://howarduong.github.io/github.io/doc/html/file_grammar_guide/file_grammar_guide.html
- BigWorld `.primitives` grammar — vertex/index/BSP data: https://howarduong.github.io/github.io/doc/html/file_grammar_guide/ch30.html
- BigWorld Animation System — visual, primitive and animation data files: https://howarduong.github.io/github.io/doc/html/client_programming_guide/ch11.html
- BigWorld Client Release Notes — `.fxo` compiled shaders and ZipSection usage: https://howarduong.github.io/github.io/doc/release_notes_client.html
- WoT Space Parser — observed WoT `.pkg`, `.primitives_processed`, `.havok`, and `cdata_processed/terrain2` usage: https://github.com/Newmcpe/WoT-Space-Parser
- WoT Blender Toolkit — WoT editing support for `.seq`, `.prefab`, `.pyc`, `.vfxbin`, and `.effbin`: https://github.com/wotcuk/WoT-Blender-Toolkit
- FileExt entries for WoT processed model resources: https://fileext.info/extension/visual_processed and https://fileext.info/extension/primitives_processed

The external references describe BigWorld generally or community-observed WoT formats; they do not prove that every extension has an identical layout across WoT versions. All 56 extensions above were observed in the local client's scan; descriptions are separate researched metadata.

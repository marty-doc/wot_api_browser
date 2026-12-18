# WoT API Browser

A read-only research browser for mapping the live World of Tanks client architecture and its virtual filesystem.

## Architecture scan levels

The GUI exposes five independent scan buttons. Each button runs only its selected level; levels are not silently chained together. Connect to the running game client through the existing REPL TCP server before starting a level. Requests use one persistent connection and are processed sequentially.

| Button | What it records | Important limitation |
|---|---|---|
| **Scan lvl1 — WorldOfTanks.exe** | Process ID, executable path reported by embedded Python, Python/platform metadata and selected runtime version constants. | This is runtime-reported process context. The executable image is not independently queried from Windows, opened or parsed. |
| **Scan lvl2 — Native Engine** | Allowlisted native BigWorld bindings already exposed as loaded modules (for example, BigWorld and ResMgr), their namespace members and safe structural metadata. | This does not inspect the C++ executable or prove that every native subsystem is exposed through `sys.modules`. A missing binding is recorded as not loaded at scan time, not as absent. |
| **Scan lvl3 — Embedded Python Runtime** | Already-loaded standard-library and interpreter modules, their namespace members and safe structural metadata. | Unloaded modules are not imported. |
| **Scan lvl4 — Python Client** | Already-loaded WoT client Python modules plus the structural hierarchy of `scripts/components.xml` and `scripts/entities.xml`. | Registry leaf values are not collected; discovered names and paths do not prove runtime behavior. |
| **Scan lvl5 — Data / Resources** | Virtual filesystem roots, directories, immediate entries, file paths, extensions and archive/package names through ResMgr. | Leaf resource files are not opened, read, copied, parsed or decoded. |

### Read-only and coverage rules

- Do not import unloaded game modules or invoke discovered callables, methods, descriptors or constructors.
- The scanner does not call `BigWorld.player()` or other live game accessors as part of these five levels.
- Do not inspect resource formats, models, textures, audio or maps during lvl5 inventory.
- Do not scan the client-root `mods/` or `res_mods/` trees.
- The installed game client is treated as read-only; the scanner does not close, restart or change its game state.
- A failed listing or unavailable module is a coverage gap, not proof that an object does not exist.
- Every level reports its own status and writes a level-specific result snapshot. Existing knowledge is preserved; a new level run does not automatically run the other levels.

## User interface

- **Scan lvl1–lvl5** — run one selected architecture layer.
- **Stop Scan** — request a safe stop after the current REPL operation completes.
- **Refresh Tree** — explicitly load saved knowledge on demand. The tree is not loaded automatically at startup or after a scan.
- Each level has its own status and progress indicator.

The separate resource-map, export, model and format tools are not called by architecture scans. The existing **WoT Client res** GUI module continues to scan the original client and perform manual selective export; its implementation and behavior are intentionally unchanged.

## Knowledge storage and navigation

The knowledge base is stored under `wotdata/`. Runtime module records, structural registry snapshots, VFS directory/file inventories, run diagnostics and the evidence-backed graph are stored separately. Records retain source paths, indices and discovery statuses.

The `wotdata/lvl1_*` through `wotdata/lvl5_*` folders are level-specific navigation and summary entry points. The existing evidence taxonomy remains the canonical, deduplicated store: level folders link to topic domains rather than copying records into a second competing database. This preserves existing scan results and avoids duplicate or conflicting evidence. The topic domains continue to group records by data type.

- `lvl1_world_of_tanks_exe`: executable/process identity and build evidence, with the source of each observation stated explicitly.
- `lvl2_native_engine`: native BigWorld modules, ResMgr, native types and engine subsystems.
- `lvl3_embedded_python_runtime`: Python runtime, built-ins, import system and runtime configuration.
- `lvl4_python_client`: client Python modules, entity/network contracts, runtime services and execution relationships.
- `lvl5_data_resources`: VFS inventory, packages, resource families, XML/DataSection and asset formats.

The project-level `res/` folder is the user-managed workspace for exported/decompiled client files such as `.py` and `.xml`. Add files there progressively when requested. It is not the installed game's original `res` directory. The separate **WoT Client res** GUI module is intentionally independent from this workspace and from the `wotdata/` architecture.

Statuses distinguish discovered, inspecting, inspected, partial, failed, stopped, unavailable and unknown results. A failed listing is a coverage gap, not proof that an object does not exist.

For a genuinely clean knowledge baseline, stop the browser and run `python reset_knowledge_base.py`, then type `RESET`. This clears generated knowledge and legacy scan files while preserving settings, logs and existing client resource maps/project source exports.

## Compatibility

The in-game REPL runs on the Python 2.7 environment supplied by the client. The browser and its workers remain Python 2.7 compatible.

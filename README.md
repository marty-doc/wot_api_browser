# WoT API Browser

A read-only research browser for mapping the live World of Tanks client architecture and its virtual filesystem.

## Current Full Scan scope

Full Scan builds an evidence-backed inventory from the already-running client. It proceeds top-down:

1. **Process and runtime** — observed process context (PID and executable path reported by embedded `sys.executable`) → embedded Python runtime → `sys.modules`. The executable path is recorded as reported by Python, not independently verified as the operating-system process image.
2. **Modules and exported names** — enumerate each already-loaded module under `sys.modules` and its namespace members, recording names and runtime types. Do not import unloaded game modules or invoke discovered callables.
3. **Component and entity registries** — locate `scripts/components.xml` and `scripts/entities.xml` under the VFS `scripts/` directory, then structurally enumerate them through `ResMgr.openSection`. Record DataSection child names, indices and child counts. Duplicate names and original child indices are preserved.
4. **VFS topology** — breadth-first inventory of virtual directories and immediate child entries through serialized `ResMgr.readDirectory`, `ResMgr.isDir` and `ResMgr.isFile` requests. Record file paths, extensions and archive names.

The observed relationship graph preserves parent/child links and source evidence. A name or path discovery is not proof of behavior or of a complete hidden API.

## Explicitly not part of Full Scan

- Do not open, read, copy, parse or decode leaf resource files.
- Do not parse Python source or bytecode.
- Do not inspect resource formats, models, textures, audio or maps.
- Do not import unloaded client modules.
- Do not invoke discovered functions, methods, descriptors or constructors. Full Scan does not call `BigWorld.player()` or any other runtime accessor.
- Do not scan the client-root `mods/` or `res_mods/` trees.

The separate resource-map, export, model and format tools are not called by Full Scan. The existing explicitly reviewed read-only BigWorld.player() accessor may be called only to identify the returned object type and structural attribute names; live values are not saved.

## User interface

- **Full Scan** — run the live architecture and VFS inventory.
- **Stop Scan** — stop the current inventory safely.
- **Refresh Tree** — explicitly load saved knowledge on demand. The tree is not loaded automatically at startup or after a scan.
- There is no incremental **Scan** button.

Connect to the running game client through the existing REPL TCP server before starting Full Scan. REPL requests are serialized: one command and one response at a time.

## Knowledge storage and five-level navigation

The knowledge base is stored under `wotdata/`. Runtime module records, structural registry snapshots, VFS directory/file inventories, run diagnostics and the evidence-backed graph are stored separately. Records retain source paths, indices and discovery statuses.

The `wotdata/lvl1_*` through `wotdata/lvl5_*` folders are level-specific navigation and summary entry points. The existing evidence taxonomy remains the canonical, deduplicated store: level folders link to topic domains rather than copying records into a second competing database. This preserves existing scan results and avoids duplicate or conflicting evidence. The topic domains continue to group records by data type.

- `lvl1_world_of_tanks_exe`: executable/process identity and build evidence (the executable itself is not independently parsed by the live REPL scan).
- `lvl2_native_engine`: native BigWorld modules, ResMgr, native types and engine subsystems.
- `lvl3_embedded_python_runtime`: Python runtime, built-ins, import system and runtime configuration.
- `lvl4_python_client`: client Python modules, entity/network contracts, runtime services and execution relationships.
- `lvl5_data_resources`: VFS inventory, packages, resource families, XML/DataSection and asset formats.

The project-level `res/` folder is the user-managed workspace for exported/decompiled client files such as `.py` and `.xml`. Add files there progressively when requested. It is not the installed game's original `res` directory. The separate **WoT Client res** GUI module continues to scan the original client and perform manual selective export; its implementation and behavior are intentionally unchanged.

Statuses distinguish discovered, inspecting, inspected, partial, failed, stopped, unavailable and unknown results. A failed listing is a coverage gap, not proof that an object does not exist. The overall result separately reports complete, complete with errors, incomplete, stopped or failed.

Every Full Scan starts a fresh traversal from the runtime and VFS roots. Legacy pending queues and traversal checkpoint files are ignored; stopping or disconnecting never creates a resumable scan. Historical findings remain available as evidence, but they do not cause old modules or directories to be skipped.

For a genuinely clean knowledge baseline, stop the browser and run `python reset_knowledge_base.py`, then type `RESET`. The existing `wotdata/` folder is renamed to a timestamped sibling backup (for example, `wotdata_backup_YYYYMMDD_HHMMSS`), and a new empty `wotdata/` is created. Only `_system/config`, `_system/logs` and `_system/client_maps` are moved back into the clean database. The backup retains the previous research records and indexes for recovery. Project `res/`, the installed game client and the separate **WoT Client res** component are not modified.

## Compatibility and safety

The in-game REPL runs on the Python 2.7 environment supplied by the client. The browser and its workers remain Python 2.7 compatible. The installed game client is treated as read-only; the scanner does not close, restart or change its game state.

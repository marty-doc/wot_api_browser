# Include modules

This folder contains helper code and runtime configuration used by the WoT API Browser.

## Active helper

- repl_client.py: standalone Python 2.7-compatible persistent framed TCP REPL client. The main browser imports this class, preserving the existing `wot_api_browser.REPLClient` access path.
- wotdata_store.py: active Python 2.7-compatible JSON/Markdown knowledge writer; JSONL shards are supported for large collections.
- dictionary_worker.py: compact, merge-oriented dictionaries for observed types, file extensions and grouped unknowns.
- research_workers.py: runtime and native-module inventory worker; contains no Tkinter UI code.
- vfs_inventory_worker.py: read-only ResMgr directory traversal mixin, isolated from runtime module inspection.
- static_research_worker.py: separate thread wrapper for project-local Python source analysis.
- run_status.py: stores only the current run's status and diagnostics; it never stores a traversal queue.
- config.json: storage limits, read-only client safety and worker limits.
- research_profiles.json: reusable research priorities.

## Python 2.7 interpreter

The application folder can be located on any drive. The selected Python 2.7
interpreter is stored in `wotdata/_system/config/settings.json` as
`python27_path`, with a plain-text launcher copy at
`wotdata/_system/config/python27_path.txt`.

- `run_wot_api_browser.bat` starts the browser with the saved interpreter.
- On first launch, if no valid interpreter has been configured, the launcher
  opens a Windows file picker for `python.exe` and verifies that it is Python 2.7.
- The main GUI also provides **Choose Python 2.7** and **Save Path** controls.
- `build_wot_api_browser.bat` uses the same saved interpreter for compilation
  and self-tests.
- Project paths are resolved relative to the application folder; the Python
  installation may be on a different drive.

## TCP REPL protocol

The browser client follows the protocol implemented by `repl/mod_tcpserver.py` and `repl/tcpclient.py`:

- One persistent TCP connection is opened per REPL session.
- The first server frame must be `HELLO 0 <byte_length>\n`, followed by its UTF-8 payload.
- Each request is sent as `COMMAND <command_id> <byte_length>\n`, followed by the exact UTF-8 source bytes (no extra newline is required).
- The server returns one or more `RESULT` or `ERROR` frames and then an empty `END` frame with the same command ID.
- Header lengths and payload sizes are validated; responses are bounded to 256 MiB and commands to 1 MiB.
- Requests are serialized and command IDs increase within the session. A broken session is closed and reported; an uncertain command is never automatically replayed.
- The connection test checks the server greeting and sends only a harmless `print()` statement. It does not invoke BigWorld/game methods.

## Research workflow

The selected **Game res folder** is the original client `res` directory and is a read-only export source. Use **Scan res** to build its resource index, then **Export Python to project res** to copy loose `.py`/`.pyc` files and Python members from indexed PKG archives into the separate `wot_api_browser\\res` folder. All local static analysis then runs only against that project-local copy. The original game `res` path is never used as the static-analysis root.

The **Full Scan** action starts a new live architecture inventory from the runtime and VFS roots on every click. It does not restore a prior queue, phase state or inspected-path list. **Stop Scan** ends the current run; **Refresh Tree** is the only action that reloads the saved hierarchy into the GUI. Historical findings remain in the knowledge store but are never used to skip runtime modules or VFS directories.

1. **Runtime baseline and native API discovery** start first and require the existing REPL connection. The scanner inventories the current Python runtime, loaded modules, native engine modules and their metadata without importing unloaded modules or invoking arbitrary callables.
2. **VFS inventory** follows native discovery and recursively enumerates reachable virtual roots/directories through the serialized read-only REPL. The client-root `mods/` and `res_mods/` trees remain excluded.
3. **Static Python research** then reads the exported `wot_api_browser\\res\\scripts` tree first, followed by all other loose `.py`/`.pyc` files under project-local `res/` and Python members of `.pkg` archives. Source is parsed and supported Python 2.7 bytecode is decompiled from project-local copies using TEMP staging. Successful decompilations are retained as `.py` files beside their `.pyc` sources under project-local `res/scripts`; an existing different `.py` is never overwritten, and the alternate is saved as `.decompiled.py`. Client scripts are never imported, evaluated or executed.
4. **Network contracts and resource research** process `.def`, `entities.xml`, XML/DataSection and supported binary resource families from a current **Scan res** map. Python source/bytecode remains in the static-analysis layer.
5. **Cross-layer and signature work** links static/runtime/resource provenance and performs only the reviewed read-only native signature probes described below.

- **Full Scan** is the only live architecture/VFS scan action. Every click starts at the runtime and VFS roots; previous queues, inspected-path sets and phase statuses are not loaded.
- **Stop Scan** stops the active run. A stop, REPL disconnect, traversal barrier or fatal error is never shown as a successful complete scan.
- **Refresh Tree** manually reloads the saved knowledge hierarchy. Starting or finishing a Full Scan does not silently refresh the tree.
- Historical knowledge records are retained as evidence, but they are not used to skip runtime modules or VFS directories on a new Full Scan.
- Static per-file records, when produced by the separate static-analysis tools, are stored under `wotdata/StaticScripts/files/`; their source metadata is not a runtime/VFS traversal checkpoint. `.pyc` decompilation requires a compatible `uncompyle2` installation; unsupported bytecode is recorded explicitly and retained in TEMP for later diagnosis. Successful source output remains in project-local `res/` for examples and future scans.
- Knowledge artifacts may use `.md`, `.json`, and `.jsonl`. Every
  individual file is limited to 99 MiB (103,809,024 bytes). Large collections
  are partitioned into multiple files rather than exceeding the limit.
- Runtime REPL requests are serialized: one request at a time. Parallel REPL
  calls could interfere with the embedded interpreter and are disabled.
- The client installation remains read-only. Runtime research does not close
  or restart the game client, enter battle, change game mode, or mutate
  resources.
- The original Game `res` folder is only a read-only index/copy source. Full Scan copies each supported resource into project-local `wot_api_browser/res`, verifies it, and performs decoding and local analysis from that copy. TEMP is only decoder staging.
- The resource pipeline is part of Full Scan / Scan. It processes `.def`/`entities.xml` contracts and structured text before models, geometry, textures, GUI, audio and effects. The Model Viewer and selected-resource tools remain available for manual, focused inspection; they use the same verified project-local res copy before TEMP staging.

## Layer-by-layer traversal and dynamic relationship graph

Every research source is traversed breadth-first. At a given depth, all discovered peers are inspected before any deeper child is scheduled. The VFS worker uses an in-memory FIFO queue for the current run only; no queue is written to disk or restored by a later Full Scan. Static Python analysis sorts by source scope and then path depth, with deterministic ordering within a level. Runtime module inventory is inspected as a complete peer set before the VFS phase starts.

Each node keeps its own status and provenance. The shared `research_layers.py` ledger consumes live progress events from runtime, VFS, static-source and resource workers, groups them by source scope and reported depth, and persists per-level status counts, settled/pending totals, coverage gaps and the next open level in `wotdata/_index/research_layers.json`. It is rebuilt from the current run's progress events; the progress journal and layer ledger are reset at Full Scan startup. This ledger provides unified progress and barrier visibility; it does not yet dispatch or pause work across the separate worker queues. Queued, discovered, inspecting, partial, failed and referenced-but-unverified nodes prevent the level from being marked settled. Explicit unknown/unavailable/unsupported outcomes are counted as coverage gaps and remain visible. The run ledger is reset at the start of each Full Scan. Historical knowledge records are retained, but pending work and prior node statuses are not restored.

The observed relationship graph is generated from typed, evidence-backed edges. It supports multiple incoming relationships and cycles; the GUI tree is a browsable projection, not a claim that every object has exactly one parent. The graph index stores per-level counts, status distributions, settled and pending totals, completion percentage, coverage gaps, the next open level and the deepest settled level. Sibling relationships are never guessed.

## Hierarchical knowledge tree

On store initialization, `include/knowledge_taxonomy.py` creates a top-down
folder taxonomy beneath `wotdata/` and writes:

- `wotdata/_index/tree.json` — machine-readable domain/topic tree.
- `wotdata/_index/tree_overview.md` — human-readable navigation map.
- `wotdata/<domain>/<topic>/topic.json` and `topic.md` — topic status and shard manifest.
- `wotdata/<domain>/<topic>/records.NNNN.jsonl` — bounded, deduplicated observations and links to canonical detailed artifacts.

Domains are ordered from high-level runtime to lower-level implementation:
00 runtime environment, 01 native C/C++ engine, 02 VFS and package topology,
03 Python 2.7 scripts, 04 entity/network contracts, 05 static resource formats,
06 state-specific live objects, 07 execution flows, 08 symbol-level API,
09 bounded memory diagnostics, 10 external documentation and 11 unknowns/
coverage gaps. Each domain contains focused topic folders. A topic exists before
it has findings: empty means not researched, not absent from the client.

Every canonical Python source discovered under project-local res/scripts and
the remaining res tree is indexed in its package/topic JSONL shard. Its detailed
AST/bytecode JSON and Markdown stay in StaticScripts/files and are referenced by
relative artifact paths; identical loose/PKG copies and `.py`/`.pyc` pairs that decompile to the same
normalized source share one canonical record and are retained only as source
aliases with their own hashes and package provenance. The source code itself is not copied
into the topic index. Runtime modules, resource artifacts, VFS directories and
unresolved items use the same topic-index approach.

The taxonomy is a navigation/index layer, not a second copy of the evidence.
Every JSON, Markdown or JSONL file stays below 99 MiB; topic JSONL shards rotate
at 80 MiB. Full Scan reuses stable source/resource identities and updates changed
evidence instead of appending identical observations. For a genuinely clean
baseline, run reset_knowledge_base.py and confirm RESET before Full Scan; this
preserves project-local res/scripts, project-local res resources, client maps,
settings and logs.

The hierarchy is the stable knowledge layout; the ordered execution plan is stored in `wotdata/_index/research_plan.json`. The scan begins with the live runtime/native/VFS layers and only then analyzes `res/scripts`, contracts and resource contents. Empty topics remain explicit coverage gaps.

### Signature and traceback research

Python function signatures are collected from Python 2.7 `func_code` metadata
when available, with defaults and varargs distinguished. Native C/C++ signatures
are first taken from docstrings and binding metadata. After runtime, VFS, source
and resource phases, the scanner may issue a zero-argument call only to this
explicit read-only allowlist: `ResMgr.isFile`, `ResMgr.isDir`,
`ResMgr.openSection`, `ResMgr.resolveToAbsolutePath`, `BigWorld.isKeyDown`,
`BigWorld.wg_getHardPointMatrix`, `BigWorld.wg_collideSegment` and
`BigWorld.getGraphicsSetting`. Targets must already be loaded native
callables; Python functions, methods and constructors are skipped. No dummy
argument values are supplied. A binding-level `TypeError` may expose arity,
accepted types or Boost.Python overload signatures. Generic exceptions are not
accepted as signatures.

Traceback records retain exception type/message and stack file/line/function
metadata. Frame locals are not dumped wholesale: only approved non-sensitive
names/types may be retained; account, player, session, credential and live
state values are redacted. GC and ctypes are diagnostic-only areas, not
unbounded object dumping or arbitrary process-memory access.

## Clean knowledge baseline

Stop the browser, then run `python reset_knowledge_base.py` with the selected Python 2.7 interpreter and type `RESET`. This clears generated knowledge, taxonomy indexes and run-status metadata while preserving `_system/config`, `_system/logs` and `_system/client_maps`. It does not touch project-local `res/` or the installed game client. If the preserved resource map is stale or belongs to another installation, run **Scan res** again.

## Build

Run ../build_wot_api_browser.bat with the same Python interpreter used to run the browser. The script compiles the main browser and helper bytecode, tests JSON/Markdown/JSONL merging, shard recovery and size limits, and exercises the TCP client against a local fake REPL server. This does not replace a connection test against the actual game client. Bytecode is interpreter-version-specific; do not copy a .pyc built by a different Python version into the game environment.

## Safety

The research browser must not close or restart the game client, enter battle, change game mode, mutate resources, or invoke discovered game methods merely to inspect them. The explicit read-only probes are BigWorld.player() plus the small native signature allowlist documented above. No other discovered callable is invoked. Unknown behavior stays unknown until a safe, reproducible observation exists.

### Client file handling invariant

The selected WoT installation is a read-only index and copy source. VFS discovery starts at the virtual root when supported and also checks known roots as fallback; it recursively queues every discovered directory. The client-root `mods/` and `res_mods/` namespaces are excluded before inspection. The original Game `res` payload is read only to copy a selected resource into project-local `wot_api_browser/res`; the copied file is verified and becomes the only input for decoding and local analysis. PKG members are extracted to their virtual paths under project-local `res`, with size/CRC verification. TEMP is used only to stage a verified project copy for decoder workers. No generated output is written beneath the client root. A TEMP staging copy is deleted only after its output and knowledge record are saved and verified. Failed jobs retain their TEMP copy for diagnosis. Static Python research covers loose `.py`/`.pyc` files and `.py`/`.pyc` members in `.pkg` archives under project-local `res/`; `.wotmod` archives and non-Python resources are excluded from AST analysis. The integrated resource pipeline processes every unique supported virtual path from all map shards, including text resources, compiled XML, DDS, `.model`, `.visual_processed`, and `.primitives_processed`; identical logical paths are decoded once; alternate source occurrences are retained as provenance, and size/CRC conflicts are flagged for review. Python source and bytecode are handled separately by the static analyzer, which filters the prohibited BigWorld APIs. The Model Viewer remains available for focused manual inspection. Resources over the configured size thresholds are recorded as skipped; unsupported extensions remain visible in the FileTypes inventory and are not claimed decoded. Scan errors are persisted as per-source JSON/Markdown diagnostics and checkpointed by source hash plus analysis version to avoid repeatedly adding the same unchanged failure. Scan startup and the individual static/resource/package workers reject workspaces or generated outputs located inside the selected client root.
## Runtime baseline

Before module introspection, the REPL captures Python version/version-info, platform and OS name, executable/prefix paths, working directory, `sys.path`, built-in module names, loaded-module count, byte order, default/filesystem encodings, recursion/check interval, architecture and version-like scalar constants exported by `BigWorld`. It records environment-variable names only, never their values. The result is saved as the `RuntimeEnvironment` knowledge record and linked into the runtime-environment taxonomy.

## Entity definitions and network contracts

The resource pipeline processes `.def` files and `entities.xml` before lower-level binary resources. `entity_def_worker.py` preserves the exact observed entity name, parent candidates, `Implements` entries, `Properties` fields (including `Type`, `Flags`, `Persistent`, and `DatabaseLength`), and the `ClientMethods`, `CellMethods`, and `BaseMethods` groups with their argument fields. `entities.xml` is stored as a complete path/tag/attribute registry. Unknown tags and fields are retained as observed structure; the parser does not invent semantics.

Structured results are stored in the `NetworkContracts` knowledge record (with JSONL sharding when needed) and linked into `wotdata/04_network_contracts/` taxonomy topics. The complete indexed XML structure and original decoded text artifact remain available under the canonical knowledge records and `wotdata/resources/text/`, so the structured summary never replaces the source evidence. Parse failures are recorded as unresolved contracts rather than treated as missing entities.

## Model inspection and extraction

- `model_catalog_worker.py` builds the metadata-only model catalog from the client virtual map.
- `model_viewer_worker.py` performs selected-resource inspection and raw export on demand.
- `model_worker.py`, `visual_processed_worker.py`, `primitives_processed_worker.py` and `dds_worker.py` are format-specific workers. Unknown payloads are retained rather than guessed.
- `test_model_viewer_worker.py` checks worker registration and path-safety guards.
- Model Viewer analysis artifacts belong only under `../temp/model_viewer/analysis/`; the worker enforces that the analysis output path is inside TEMP and rejects `wotdata` or any other external path. Temporary source copies belong under `../temp/` and are removed only after successful output validation. Full Scan also runs the read-only resource pipeline and builds the Model Catalog; the Model Viewer remains a manual focused-inspection tool.

## File extension catalog

- `client_map_worker.py` builds `wotdata/FileTypes/catalog.json` and `catalog.md` from the local and virtual resource maps.
- The catalog records extension, on-disk file count, PKG member count and total occurrences. Files without an extension use the `[no extension]` bucket.
- Local files are counted once; PKG members are counted per archive entry. PKG containers themselves are counted as local `.pkg` files. No package payload is extracted to create these statistics.


## res Resource Map

- The GUI stores a dedicated `res_root` setting. Choose the actual `res` directory (for example `D:\\World_of_Tanks_EU\\res`); it must contain `packages/`. The game-root setting remains the parent directory for selected-resource tools and runtime client-safety checks. The Python/API Full Scan reads only the separate project-local `wot_api_browser\\res` directory.
- `Scan res` first inventories files under the selected `res` directory, then recursively indexes `.pkg` archives only beneath `res/packages/`. The game installation is read-only.
- `.wotmod` files are excluded from this resource-map scan. PKG payloads are not extracted to build the map; only archive directory metadata is read.
- `resource_tree.json` merges package members into the same logical folder paths as loose files. Matching folder paths are merged case-insensitively; source package and member paths remain in the detailed local/PKG JSONL source maps; the display tree stores only folder/file names to reduce memory use.
- Empty directories from the physical `res` tree are retained. The logical tree is shown in the separate resizable `res - Resource Map` window, with a horizontally/vertically scrollable tree on the left and a fixed-width, vertically scrollable File types list on the right. The tree JSON is streamed to disk rather than assembled as one large JSON string.
- `View res map` stays disabled until the selected res path matches a completed scan and both the logical tree and extension catalog are present.
- The extension catalog counts physical files (including `.pkg` containers) and PKG member occurrences. It also feeds the existing file-extension dictionary.

## Compact client dictionaries

`_dictionaries/` stores one evolving record per observed data type or file extension plus grouped unresolved observations. Repeated scans merge into existing records, update observed minimum/maximum values, and retain bounded representative examples. Observed bounds are never presented as confirmed type limits. Unknown groups use a structural family key; a similarity group is not proof of semantic identity.

## Unlimited discovery and fresh Full Scan runs

- Runtime inventory and deep inspection cover already-loaded modules in `sys.modules`, excluding modules whose files are under the client-root `mods/` or `res_mods/` trees. The scanner does not import unloaded modules because imports may execute code or alter client state.
- Module-object, total-module, VFS-directory, per-directory-entry, DataSection-section and DataSection-node count caps are disabled. DataSection trees are traversed iteratively.
- The REPL still uses one request at a time, bounded module batches and a 256 MiB response-frame safety limit.
- Stop ends the active Full Scan; it does not save a resumable runtime/VFS queue. The separate `Scan res` action manages the original-client resource map; after that, **Export Python to project res** copies `.py` and `.pyc` files into the project-local analysis folder.
- `pyc_decompiler_worker.py` is retained for explicit on-demand resource decompilation only; it is not part of the static `.py` scan.


## Client resource JSONL indexes

The client resource inventory is stored as compact JSONL shards. Each shard is rotated before it would exceed 80 MiB (MAX_JSONL_SHARD_BYTES). The client_map_manifest.json file lists every local_maps and virtual_maps part, byte sizes, record counts, and the shard limit. The legacy singular local_map and virtual_map fields point to the first shard for compatibility.

Readers for the logical resource tree and file-type catalog process every listed shard sequentially. Resource-map shard recovery is separate from the live runtime/VFS Full Scan; it does not restore a runtime module or VFS traversal queue. JSONL rows use compact separators and omit duplicate path/extension fields where the path itself is sufficient. Package members remain separate occurrences when they exist in different PKG archives.


### Complete runtime VFS discovery

- VFS discovery is inventory-only: one `ResMgr.readDirectory` request per REPL round trip. Requests are not pipelined into the game client.
- The VFS queue exists only in memory for one Full Scan. A disconnect or stop leaves the run incomplete; the next Full Scan starts from the VFS root and rediscovers paths.
- The root is discovered dynamically, with known-root fallbacks. Client-root `mods/` and `res_mods/` paths are excluded before queueing and before persistence.
- `.py`, `.pyc`, `.pyd`, `.dll`, `.so` and `.dylib` paths are recorded as `DISCOVERED_PATH_ONLY` module candidates, not as proof that a module is loaded or importable.
- Detailed resource decoding is deferred to the separate resource pipeline; VFS enumeration does not open every resource as a DataSection.

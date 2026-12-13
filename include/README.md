# Include modules

This folder contains helper code and runtime configuration used by the WoT API Browser.

## Active helper

- repl_client.py: standalone Python 2.7-compatible persistent framed TCP REPL client. The main browser imports this class, preserving the existing `wot_api_browser.REPLClient` access path.
- wotdata_store.py: active Python 2.7-compatible JSON/Markdown knowledge writer; JSONL shards are supported for large collections.
- dictionary_worker.py: compact, merge-oriented dictionaries for observed types, file extensions and grouped unknowns.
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
- Header lengths and payload sizes are validated; responses are bounded to 16 MiB and commands to 1 MiB.
- Requests are serialized and command IDs increase within the session. A broken session is closed and reported; an uncertain command is never automatically replayed.
- The connection test checks the server greeting and sends only a harmless `print()` statement. It does not invoke BigWorld/game methods.

## Research workflow

The selected **Game res folder** is the original client `res` directory and is a read-only export source. Use **Scan res** to build its resource index, then **Export .py to project res** to copy loose `.py` scripts and `.py` members from indexed PKG archives into the separate `wot_api_browser\\res` folder. All local static analysis then runs only against that project-local copy. The original game `res` path is never used as the static-analysis root.

The **Full Scan** and **Scan** buttons use a strict two-stage workflow. **Clean Full Scan has been removed**; neither scan mode archives or deletes existing knowledge.

1. **Static source research** reads only loose `.py` files recursively from
   the project-local `../res/` directory (`wot_api_browser\\res`). It does
   not inspect `.pyc`, archives, XML, binary resources or any other file type.
   Client scripts are parsed as source and are never imported, evaluated or
   executed.
2. **Runtime REPL research** starts only after the static stage has completed.
   It inspects the already-running client using one serialized, read-only REPL
   session. Runtime findings are merged with static findings while retaining
   their separate evidence provenance.

- **Full Scan** re-analyzes every discovered `.py` source file under project-local
  `res/`, even when its hash and prior analysis version are unchanged. It merges
  results and does not delete existing findings, annotations, unknowns or tasks.
- **Scan** resumes from the last static and runtime checkpoints. Completed,
  unchanged source files are skipped; interrupted or not-yet-analyzed files
  continue from the saved state. A changed source hash is analyzed again.
- Static `.py` analysis can run before the REPL is connected. If the source stage
  completes while disconnected, its checkpoint is saved and the UI waits for a
  connection; connect to the running client and press **Scan** to begin REPL research.
- If static analysis is paused or fails fatally, the REPL stage is not started.
  A later **Scan** resumes static analysis first.
- Static per-file records are stored under `wotdata/StaticScripts/files/`.
  The static manifest and source checkpoint are stored beside them.
- Knowledge artifacts may use `.md`, `.json`, and `.jsonl`. Every
  individual file is limited to 99 MiB (103,809,024 bytes). Large collections
  are partitioned into multiple files rather than exceeding the limit.
- Runtime REPL requests are serialized: one request at a time. Parallel REPL
  calls could interfere with the embedded interpreter and are disabled.
- The client installation remains read-only. Runtime research does not close
  or restart the game client, enter battle, change game mode, or mutate
  resources.
- Existing Full Scan resource-map and selected-resource tools remain separate
  from the two-stage Python/API research workflow.

## Build

Run ../build_wot_api_browser.bat with the same Python interpreter used to run the browser. The script compiles the main browser and helper bytecode, tests JSON/Markdown/JSONL merging, shard recovery and size limits, and exercises the TCP client against a local fake REPL server. This does not replace a connection test against the actual game client. Bytecode is interpreter-version-specific; do not copy a .pyc built by a different Python version into the game environment.

## Safety

The research browser must not close or restart the game client, enter battle, change game mode, mutate resources, or invoke discovered game methods merely to inspect them. The sole explicit read-only callable is BigWorld.player(). Unknown behavior stays unknown until a safe, reproducible observation exists.

### Client file handling invariant

The selected WoT installation is a read-only source. Resource workers may open source files for reading, but every decoder/decompiler input that requires transformation must be a copy under the browser's TEMP workspace. PKG/WOTMOD/ZIP members are extracted one at a time into TEMP and validated before processing. No generated output is written beneath the client root. A TEMP source copy is deleted only after its output and knowledge record are saved and verified. Failed jobs retain their TEMP copy for diagnosis. Static Python research is limited to loose `.py` source files in the project-local `res/`; `.pyc` files and archive members are excluded from that stage. The separate on-demand resource decompiler remains available for explicitly selected resources. Scan errors are persisted as per-source JSON/Markdown diagnostics and checkpointed by source hash plus analysis version to avoid repeatedly adding the same unchanged failure. Scan startup and the individual static/resource/package workers reject workspaces or generated outputs located inside the selected client root.
## Model inspection and extraction

- `model_catalog_worker.py` builds the metadata-only model catalog from the client virtual map.
- `model_viewer_worker.py` performs selected-resource inspection and raw export on demand.
- `model_worker.py`, `visual_processed_worker.py`, `primitives_processed_worker.py` and `dds_worker.py` are format-specific workers. Unknown payloads are retained rather than guessed.
- `test_model_viewer_worker.py` checks worker registration and path-safety guards.
- Model Viewer analysis artifacts belong only under `../temp/model_viewer/analysis/`; the worker enforces that the analysis output path is inside TEMP and rejects `wotdata` or any other external path. Temporary source copies belong under `../temp/` and are removed only after successful output validation. The Viewer is separate from Full Scan / Scan; only the metadata-only Model Catalog belongs in `wotdata`.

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

## Unlimited discovery and resumability

- Runtime inventory and deep inspection cover all modules currently present in `sys.modules`; the scanner does not import every unloaded module because imports may execute code or alter client state.
- Module-object, total-module, VFS-directory, per-directory-entry, DataSection-section and DataSection-node count caps are disabled. DataSection trees are traversed iteratively.
- The REPL still uses one request at a time, bounded module batches and a 16 MiB response-frame safety limit.
- Stop checkpoints static source analysis and runtime module/VFS research. Scan resumes these research queues. The separate `Scan res` action manages the original-client resource map; after that, **Export .py to project res** copies Python sources into the project-local analysis folder.
- `pyc_decompiler_worker.py` is retained for explicit on-demand resource decompilation only; it is not part of the static `.py` scan.


## Client resource JSONL indexes

The client resource inventory is stored as compact JSONL shards. Each shard is rotated before it would exceed 80 MiB (MAX_JSONL_SHARD_BYTES). The client_map_manifest.json file lists every local_maps and virtual_maps part, byte sizes, record counts, and the shard limit. The legacy singular local_map and virtual_map fields point to the first shard for compatibility.

Readers for the logical resource tree and file-type catalog process every listed shard sequentially. Paused scans retain .building shards and the checkpoint lists all parts so a later scan can resume. JSONL rows use compact separators and omit duplicate path/extension fields where the path itself is sufficient. Package members remain separate occurrences when they exist in different PKG archives.


## Complete runtime VFS discovery

The runtime VFS scan is independent of the loose project-local Python source scan.

- The scanner probes the VFS root with `ResMgr.readDirectory('')` and then `/` as a compatibility alias. It walks every discovered directory breadth-first, rather than assuming that the known `scripts`, `gui`, `vehicles`, and other historical roots are the complete namespace.
- The known root names remain as fallback seeds for client versions where an empty-path root listing is unsupported or incomplete. A failed root probe is retained as a diagnostic; it is not silently reported as a complete root inventory.
- A scan-version checkpoint invalidates the old fixed-root queue once, so an existing completed VFS checkpoint is rebuilt after this upgrade. Subsequent **Scan** runs resume from the new queue; **Full Scan** rebuilds it.
- Resource inventory records every path returned by `ResMgr.readDirectory`. Detailed `DataSection` inspection remains a separate, format-aware pass and is not attempted for every arbitrary file.
- VFS paths ending in `.py`, `.pyc`, `.pyd`, `.dll`, `.so`, or `.dylib` are marked as `module_candidate` with `DISCOVERED_PATH_ONLY` evidence. This is deliberately not the same as a loaded Python module or a proven importable module.
- Loaded modules continue to be recorded separately from the live `sys.modules` inventory. Static source analysis continues to read only loose `.py` files in the project-local `res` copy. These evidence sources must not be merged into one claim.


### Main-thread and response-size safeguards

The VFS pass is inventory-only: it records directory entries and queues child directories, but does not open every XML/GUI/model file as a DataSection during the same discovery pass. Detailed decoding remains with the dedicated resource workers or explicitly selected-resource tools. REPL directory requests are sent one at a time because the embedded client executes them on the game main thread; the queue is checkpointed every 10 completed directories. This avoids the eight-request burst that caused the first VFS batch to disconnect before saving any paths.

The guidance Markdown writer normalizes mixed UTF-8 byte strings and Unicode strings before joining and encoding. This fixes a Python 2.7 implicit-ASCII conversion failure observed after the first 9,602-module pass.

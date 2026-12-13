# WoT API Browser

A read-only research browser for exploring the World of Tanks client, its BigWorld runtime API, VFS namespaces, Python scripts, and resource formats.

## Goals

- Build a broad, evidence-based knowledge base of the client rather than a list of guessed API names.
- Combine static source analysis, live read-only runtime introspection, VFS inventory, resource metadata, and format-specific inspection.
- Preserve provenance and distinguish discovered names from inspected metadata and behavior verified by safe tests.
- Resume interrupted research without discarding existing knowledge.
- Keep the installed game client read-only.

## Quick start

1. Keep the repository folder separate from the installed World of Tanks client.
2. Start `run_wot_api_browser.bat` and select the Python 2.7 interpreter used by the client.
3. Configure the game client root and the original `res` directory separately.
4. Run **Scan res** to build the local resource/package map.
5. Use **Export Python to project res** to copy `.py` and `.pyc` files, including Python members of PKG archives, into the separate project-local `res/` tree.
6. Connect to the already-running game client through the existing REPL TCP server.
7. Run **Full Scan** for a full refresh, or **Scan** to resume unfinished work. If the current resource map is complete, both modes also run the resumable resource pipeline; Full Scan reprocesses all supported resources.

Before using updated source files, run `build_wot_api_browser.bat` with the same Python 2.7 interpreter. The build compiles the browser and runs the repository's self-tests.

## Research layers

1. **Static Python research** — loose `.py` and `.pyc` files plus Python members inside `.pkg` archives in project-local `res/`. Source is never imported or executed; supported bytecode is decompiled from TEMP copies.
2. **Runtime API research** — already-loaded `sys.modules`, module/class dictionaries, signatures, docstrings, inheritance and references. Unloaded modules are not imported automatically.
3. **VFS research** — dynamically discovers the virtual root when supported, recursively enumerates reachable namespaces, and also checks known roots as fallback.
4. **Resource research** — when a current **Scan res** map exists, Full Scan automatically processes all supported loose resources and PKG members across every map shard. Supported families include text/DataSection resources, compiled XML, DDS, models, visual-processed and primitives-processed data. Python source and bytecode remain in the filtered static-analysis layer.
5. **Knowledge validation** — stores JSON/Markdown/JSONL artifacts, checkpoints, provenance, errors, unresolved questions and coverage status.

## Mandatory exclusions and safety

- The client-root `mods/` and `res_mods/` trees, including all descendants, are excluded from VFS discovery, local resource maps, PKG member indexing, static Python analysis, runtime module inventory and persisted resource records. Stock nested paths such as `scripts/client/gui/mods/` remain in scope.
- Never research, document, recommend, introspect or invoke `BigWorld.quit()`, `BigWorld.restartGame()`, `BigWorld.disconnect()`, `BigWorld.resetEntityManager()` or `BigWorld.clearAllSpaces()`. Static analysis filters their definitions, imports, aliases and call sites; runtime discovery filters direct entries and aliases by object identity.
- Do not import unloaded game modules, call arbitrary discovered functions, evaluate descriptors, or mutate client resources.
- The only currently approved **BigWorld** callable is the explicitly reviewed, read-only `BigWorld.player()` accessor, used only to identify object type and non-sensitive attribute names. Read-only `ResMgr` inventory methods are used separately for VFS discovery.
- All client files are read-only. Decoder/decompiler inputs requiring transformation must be copied to TEMP first.
- Runtime REPL commands are serialized over one persistent TCP connection. Do not run parallel commands inside the game client.

## Hierarchical knowledge tree

The knowledge store builds a navigable top-down taxonomy under `wotdata/`:
runtime environment → native engine → Python architecture → static resources
→ network contracts → state-specific live runtime → execution flows → API
symbols → diagnostics/documentation → unknowns and coverage. Every domain and
topic has its own folder, bounded JSONL observation shards, and Markdown/JSON
metadata. The tree is also visible in the GUI. Detailed module/resource
artifacts remain canonical and are linked rather than copied.

The taxonomy is a coverage plan, not a claim that every subsystem is reachable
in every client state. Empty topics remain explicit research gaps. Individual
knowledge files are capped at 99 MiB; topic JSONL shards rotate below that cap.

Native signature discovery prefers docstrings and static metadata. Error-based
signature probing is restricted to explicitly reviewed read-only targets;
arbitrary discovered functions are never called just to provoke TypeError.
Traceback values and live player/account/session data are redacted.

## Knowledge and architecture

The knowledge base lives under `wotdata/`. Module records are stored as individual JSON and Markdown artifacts; large collections can use JSONL shards. Runtime and static findings retain separate evidence provenance. Unknowns and failures are recorded rather than silently treated as absence.

See [include/README.md](include/README.md) for detailed architecture, scan semantics, storage layout, resource maps, worker responsibilities, and build instructions.

## Scope note

A completed scan describes what was reachable and observable in that particular client build and runtime state. Unsupported extensions remain visible in the file-type inventory but are not claimed decoded; encrypted members, oversized files, unavailable decompilers and inaccessible runtime namespaces remain unresolved rather than being treated as studied. It is not proof that unloaded native APIs, inaccessible VFS roots, encrypted resources, or unsupported binary formats do not exist. Use the coverage records and unresolved tasks to identify remaining gaps.

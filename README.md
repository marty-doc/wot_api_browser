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
5. Use **Export Python to project res** to copy `.py` and `.pyc` files, including Python members of PKG archives, into the separate project-local `res/` tree. Full Scan decompiles supported Python 2.7 bytecode and retains the resulting `.py` sources beside their bytecode under `res/scripts/`.
6. Full Scan copies each supported non-Python resource from the original read-only source into project-local `res/`, verifies it, and analyzes that copy. TEMP is only decoder staging.
7. Connect to the already-running game client through the existing REPL TCP server.
8. Run **Full Scan** for a complete top-down pass, or **Scan** to resume the current phase. The order is runtime → native engine → VFS → project-local `res/scripts` → remaining Python → entity/network contracts and resource details → reviewed signature probes. The scan waits for REPL before starting lower-level work.

Before using updated source files, run `build_wot_api_browser.bat` with the same Python 2.7 interpreter. The build compiles the browser and runs the repository's self-tests.

## Layer-by-layer research and dynamic relationship tree

The scan is hierarchical, not a depth-first walk down one attractive branch. For each source scope it discovers the current level, inspects every sibling at that level, persists each node's status and evidence, and only then descends to the next level. VFS traversal uses a breadth-first queue; project-local Python candidates are ordered by directory depth, with deterministic ordering among peers. Runtime modules at the same inventory depth are all inspected before VFS traversal begins.

A level is not complete merely because its queue is empty: all discovered nodes must have a settled result. Interrupted, queued, inspecting, failed, partial, and referenced-but-unverified nodes remain pending for **Scan**. Explicit unknown, unavailable, unsupported and not-loaded results are retained as coverage gaps rather than silently treated as absence. A Full Scan re-examines evidence without deleting existing knowledge.

The relationship graph is expanded dynamically from observed edges (containment, imports, inheritance, references, calls, resource loads, entity implementation and other typed relationships). Multiple parents and cycles are preserved; the visual tree is a navigation projection, not proof of a single-parent hierarchy. No inferred links are fabricated. The graph index reports per-level node counts, status counts, settled/pending counts, completion percentage, coverage gaps, the next open level and the deepest fully settled level.

## Ordered research layers

1. **Runtime baseline** — Python 2.7 version/platform, executable/build context, `sys.path`, built-ins and already-loaded `sys.modules`.
2. **Native engine** — BigWorld, ResMgr, Math, GUI/Scaleform/Gameface, Physics, input/audio and Wargaming/Lesta extensions. Inspect metadata before considering any callable.
3. **VFS topology** — discover roots, directories, files, package membership, path provenance and resource families.
4. **Python implementation** — analyze the exported project-local `res/scripts/` tree first, then the rest of project-local `res/` and Python members in `.pkg`. Source is never imported or executed; supported bytecode is decompiled from TEMP copies. Identical loose/PKG copies of the same logical path are analyzed once.
5. **Network contracts and resources** — inspect `.def`/`entities.xml`, DataSection/XML, vehicle data, maps, models, `visual_processed`, `primitives_processed`, DDS, GUI, audio and other supported formats.
6. **Cross-layer references** — connect source imports/calls, runtime relationships, entity contracts and resource consumers without duplicating canonical artifacts.
7. **Signatures and diagnostics** — Python code metadata, native docstrings, reviewed read-only TypeError probes, redacted tracebacks, documentation and coverage gaps.

State-specific login/hangar/battle/replay observations remain separate follow-up work. The browser never enters battle or changes the game state for research.

## Mandatory exclusions and safety

- The client-root `mods/` and `res_mods/` trees, including all descendants, are excluded from VFS discovery, local resource maps, PKG member indexing, static Python analysis, runtime module inventory and persisted resource records. Stock nested paths such as `scripts/client/gui/mods/` remain in scope.
- Never research, document, recommend, introspect or invoke `BigWorld.quit()`, `BigWorld.restartGame()`, `BigWorld.disconnect()`, `BigWorld.resetEntityManager()` or `BigWorld.clearAllSpaces()`. Static analysis filters their definitions, imports, aliases and call sites; runtime discovery filters direct entries and aliases by object identity.
- Do not import unloaded game modules, call arbitrary discovered functions, evaluate descriptors, or mutate client resources.
- The explicitly reviewed probes are `BigWorld.player()` for safe object-type discovery and a small native signature allowlist (`ResMgr.isFile`, `ResMgr.isDir`, `ResMgr.openSection`, `ResMgr.resolveToAbsolutePath`, `BigWorld.isKeyDown`, `BigWorld.wg_getHardPointMatrix`, `BigWorld.wg_collideSegment`, `BigWorld.getGraphicsSetting`). Signature probes use zero arguments only, skip Python functions/methods/constructors, and run after source/resource research. No arbitrary discovered callable is invoked.
- The original game `res` tree is a read-only index/copy source. Static and resource analysis read project-local `wot_api_browser/res` only; decoder inputs are staged in TEMP from those verified project copies.
- Runtime REPL commands are serialized over one persistent TCP connection. Do not run parallel commands inside the game client.

## Hierarchical knowledge tree

The knowledge store builds a navigable top-down taxonomy under `wotdata/`:
runtime environment → native engine → VFS inventory → Python architecture
→ network contracts → resource formats → state-specific live runtime → execution flows → API
symbols → diagnostics/documentation → unknowns and coverage. Every domain and
topic has its own folder, bounded JSONL observation shards, and Markdown/JSON
metadata. The tree is also visible in the GUI. Detailed module/resource
artifacts remain canonical and are linked rather than copied.

The taxonomy is a coverage plan, not a claim that every subsystem is reachable
in every client state. Empty topics remain explicit research gaps. Individual
knowledge files are capped at 99 MiB; topic JSONL shards rotate below that cap.

Native signature discovery prefers docstrings and static metadata. The scanner only attempts zero-argument TypeError probes against its explicit read-only allowlist after higher-level phases; arbitrary discovered functions are never called just to provoke TypeError.
Traceback values and live player/account/session data are redacted.

## Knowledge and architecture

The knowledge base lives under `wotdata/`. Module records are stored as individual JSON and Markdown artifacts; large collections can use JSONL shards. Runtime and static findings retain separate evidence provenance. Unknowns and failures are recorded rather than silently treated as absence.

For a clean new baseline, stop the browser and run `python reset_knowledge_base.py`, then type `RESET`. It removes generated knowledge and scan checkpoints while preserving `_system/config`, logs and the existing `client_maps`; it does not touch project `res/` or the installed client. Full Scan itself never deletes knowledge. See [include/README.md](include/README.md) for details.

## Scope note

A completed scan describes what was reachable and observable in that particular client build and runtime state. Unsupported extensions remain visible in the file-type inventory but are not claimed decoded; encrypted members, oversized files, unavailable decompilers and inaccessible runtime namespaces remain unresolved rather than being treated as studied. It is not proof that unloaded native APIs, inaccessible VFS roots, encrypted resources, or unsupported binary formats do not exist. Use the coverage records and unresolved tasks to identify remaining gaps.


## Evidence-backed Research Explorer graph

The left Research Explorer includes a separate **Observed Research Graph** built from recorded evidence, not from a fixed game taxonomy. Runtime and VFS records discovered through the read-only REPL, parsed project-local Python declarations, network contracts and decoded resource artifacts are represented as nodes and directed relationships.

- Runtime modules are connected to the runtime source only when they were observed in `sys.modules`; inspected module members and runtime relationships are added beneath them.
- VFS folders and files are connected only when the immediate parent listing returned them through `ResMgr.readDirectory`. The traversal begins at the VFS root and proceeds breadth-first, one directory request per REPL round trip. If the root listing is unavailable, the scanner records the failure and uses its documented fallback roots.
- Native API signature observations are linked to the API evidence scope. Documentation, Python code metadata and reviewed TypeError probe outcomes retain their original verification status.
- Static AST declarations, imports, inheritance and call sites are joined across project-local source records. Unresolved import/symbol targets remain explicit references, not asserted implementations.
- Parsed network contracts and decoded resource artifacts have their own evidence scopes; a VFS resource is linked to its decoded artifact only when the Resource Pipeline actually produced one.
- Every edge stores its relationship type, evidence text, source and status. Missing targets remain marked as referenced but not independently verified.
- Cycles are shown as references instead of causing endless expansion. Unlinked records remain visible under an unresolved branch.
- BFS layer indexes are written under `wotdata/_index/research_graph/`; graph data is append-only and sharded below the 99 MiB file limit.

The six top-level source scopes in the graph are application navigation roots, not claims about the game's internal architecture. No relationship is inferred merely because two records share a folder, module name or category.

**Clean scan note:** Full Scan refreshes runtime/VFS checkpoints but does not erase the existing knowledge database. Run `python reset_knowledge_base.py` from the project folder and type `RESET` before a genuinely clean Full Scan if old findings and graph records must be removed. This preserves settings, logs, Client Scanner maps and project `res` source files. Do not manually delete the Game `res` map or project `res` directory.

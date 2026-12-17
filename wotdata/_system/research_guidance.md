# Research Guidance

Version: 19

This is a methodology document, not a list of verified API facts.
Workers must consult it before classifying or investigating resources.

## Discovery stages
1. **Runtime and Client Baseline** — Establish Python 2.7, process/build metadata, sys.path, built-ins and loaded module inventory.
2. **Native Engine APIs** — Inspect BigWorld, ResMgr, Math, GUI, Physics, input/audio and native extensions before source-level details.
3. **VFS and Archive Topology** — Enumerate reachable virtual roots, directories, files and package membership.
4. **Python Client Implementation** — Analyze project-local res/scripts first, then all other loose Python source/bytecode and .pkg Python members.
5. **Entity and Network Contracts** — Parse .def, entities.xml, interfaces, replicated properties and RPC declarations.
6. **Resource Formats and Dependencies** — Inspect DataSection/XML, models, geometry, textures, GUI, audio, maps, effects and unknown formats.
7. **Cross-Layer Architecture** — Connect script implementations, native APIs, entity contracts, resource consumers and event/call flows.
8. **API Signatures and Binding Errors** — Use Python code metadata and native docstrings first; run only reviewed read-only TypeError probes.
9. **State-Specific Live Objects** — Inspect only the state voluntarily presented by the user; never force login, hangar or battle transitions.
10. **Tracebacks, Documentation and Coverage** — Attach redacted diagnostics and versioned documentation; track unsupported and unresolved areas.

## Runtime API context for later research

Source: saved_wotdata_runtime_module_records; modules summarized: 0.
These are saved runtime observations, not proof of behavior.

## Top-down knowledge hierarchy

0. **00_runtime_environment** — Establish executable, client build, Python 2.7 runtime, platform, paths, builtins and loaded modules.
1. **01_cpp_core** — Inspect native BigWorld/Core modules, types, engine subsystems and safe binding metadata.
2. **02_vfs_inventory** — Map every reachable VFS root, directory, file, package member and resource provenance; exclude client-root mods/ and res_mods/.
3. **03_python_scripts** — Analyze project-local res/scripts first, then remaining project-local Python source and package members; retain canonical source records and package aliases.
4. **04_network_contracts** — Parse .def, entities.xml, interfaces, inheritance, replicated properties, flags and RPC signatures.
5. **05_data_resources** — Inspect structured data and supported resource formats only after the VFS and script/contract layers.
6. **06_live_runtime** — Observe safe structural metadata for only the state voluntarily presented by the user.
7. **07_execution_flows** — Connect source call sites, imports, events, callbacks, UI flows, resource consumers and network flows.
8. **08_api_reference** — Deepen canonical symbols with signatures, defaults, descriptors, inheritance, constants and exception evidence.
9. **09_memory_diagnostics** — Use bounded, read-only stack and object diagnostics only to answer concrete unresolved questions.
10. **10_external_documentation** — Attach versioned official and community references with explicit provenance and client-build applicability.
11. **11_unknowns_coverage** — Track unresolved symbols, inaccessible namespaces, unsupported formats, failures, hypotheses and coverage gaps.

## Research methodology

## Evidence rules

- Separate static source findings, runtime REPL observations, documentation, and hypotheses.
- Full Scan uses the already-running client to inventory process/runtime, loaded modules, structural registries and VFS paths only.
- Full Scan does not analyze Python source files or resource contents. It records names, paths, runtime types, structural registry nodes and observed relationships only.
- There is one scan action: Full Scan. Refresh Tree is a separate user-triggered action that loads saved knowledge.
- Within every phase, traverse breadth-first by hierarchy depth: discover and inspect every sibling at the current level before descending into any child level. Do not finish one branch deeply while peer nodes at the same level remain uninspected.
- The current level is settled only when each discovered node has a terminal inspection result or an explicit coverage-gap classification. Interrupted, queued, inspecting, failed, partial, and referenced-but-unverified nodes prevent the current run from being marked complete. A later Full Scan starts from the roots and re-discovers them; it does not resume a saved queue.
- Expand the relationship tree dynamically only from observed evidence. Preserve multiple incoming links, cycles, provenance, and unresolved references; do not fabricate parent/child or sibling relationships to make the tree look complete.
- Knowledge files may be .md, .json, or .jsonl; every individual file must remain at or below 99 MiB.
- Never promote a hypothesis or a name-only discovery to a verified behavior claim.
- Record provenance: source, module or resource path, observation method, and timestamp.
- Use DISCOVERED for names, INSPECTED for safe metadata, and BEHAVIOR_VERIFIED only after a safe controlled test.
- When evidence is missing, write UNKNOWN or UNAVAILABLE and state what prevented verification.
- Do not infer absence from sys.modules alone; a native engine API may be exposed lazily or through C/C++ bindings.
- A sys.modules key whose value is None is an import placeholder, not a loaded module; count it diagnostically but exclude it from deep inspection.
- If a module disappears between inventory and inspection, record a bounded diagnostic and do not classify its API as absent.
- Never research, document, introspect, recommend, or invoke BigWorld.quit, BigWorld.restartGame, BigWorld.disconnect, BigWorld.resetEntityManager, or BigWorld.clearAllSpaces; filter these names from static and runtime API results.

## Static source analysis method


## Explicitly reviewed safe probes

- No signature probes are run during Architecture Full Scan. The explicit BigWorld.player() read-only type probe remains separately allowlisted.

## Runtime safety

- Default to read-only introspection. Never open, read, copy, parse or decode leaf resource files during Architecture Full Scan.
- Do not invoke arbitrary functions, properties, descriptors, callbacks, constructors, or setters.
- Do not enumerate or persist live account, player, authentication, session, or other personal values.
- Use a narrowly reviewed allowlist for harmless probes; record every invoked probe and its result.
- Keep REPL requests sequential over the existing persistent TCP session.
- Never generate or send a REPL expression that invokes BigWorld.quit, BigWorld.restartGame, BigWorld.disconnect, BigWorld.resetEntityManager, or BigWorld.clearAllSpaces.
- Stop the current run and mark it incomplete on timeout, disconnect, malformed response, or resource limit; a later Full Scan starts from the roots. Do not restart or alter the game client.

## Discovery method

- Inventory only already-loaded Python builtins, runtime modules, types, exceptions, and module namespaces; do not import unloaded modules during discovery.
- Inspect module dictionaries and class dictionaries without evaluating arbitrary attributes.
- Record callable metadata, documentation strings, signatures when safely available, class bases, and declared members.
- Inventory known BigWorld and engine subsystem modules separately from general Python runtime modules.
- Track expected core module availability as loaded, not loaded at scan, unavailable, or unknown; do not import modules to test availability.
- Expand discovery from observed module references, inheritance, imports, callbacks, and subsystem relationships.

## Resource research method

- Before decoding a resource, identify the engine subsystem and API evidence that appears to own or consume its type.
- Use runtime API findings to guide safe inspection choices, but do not assume an API name proves a file format. Preserve successful Python 2.7 .pyc decompilations as .py files in the project-local res tree; never overwrite a different existing source file, and deduplicate the retained source against its bytecode origin.
- Discover the VFS root dynamically, recursively enumerate every reachable namespace breadth-first, and retain known roots as fallback coverage; finish every directory at the current depth before processing child directories. Map extensions, virtual paths, package membership, neighboring files, references, and likely consumers.
- Completely exclude the client-root VFS directories mods/ and res_mods/ and all descendants from VFS directory discovery, VFS package indexing, runtime module inventory, resource classification, decoding, and knowledge output. Do not exclude legitimate nested folders such as scripts/client/gui/mods.
- Treat related files as a resource family; preserve their paths and package provenance.
- Parse .def files into structured entity contracts: preserve entity name, parent candidates, Implements interfaces, Properties fields (Type, Flags, Persistent, DatabaseLength), and ClientMethods/CellMethods/BaseMethods argument metadata. Do not infer unknown field semantics.
- Parse entities.xml into a complete path/tag/attribute registry and link it to the .def entities; preserve unknown tags and values as observed structure.
- Run .def and entities.xml contract extraction before model/texture/GUI/audio binary detail processing; store structured contracts under NetworkContracts and link the original text artifact.
- Copy each selected supported resource from the original Game res into project-local wot_api_browser/res and verify it before inspection. All resource decoding and local analysis must read the project copy only; the original installation is a read-only copy source. Deduplicate identical logical paths, preserve alternate source provenance, and flag size/CRC conflicts for review rather than silently decoding duplicates.
- Prefer format identification and structural inspection before attempting decoding.
- Use a decoder only when its format assumptions are supported by evidence or clearly marked experimental.
- Keep original client files read-only. Use project-local res as the durable resource copy and TEMP only as decoder staging; retain failed TEMP data for diagnosis.

## Signature research method

- For Python functions, inspect func_code (Python 2.7) or __code__ where available; record co_argcount, co_kwonlyargcount only if present, co_varnames for argument names, defaults, varargs flags, filename and first line. Distinguish positional arguments from local variables and do not treat bytecode metadata as proof of runtime behavior.
- For C/C++ callables, first inspect the callable type, __name__, __doc__ and safe metadata already present in module/class dictionaries. Parse Boost.Python docstrings and overload blocks when present.
- A TypeError caused by Boost.Python overload resolution can reveal candidate C++ signatures (for example, a did-not-match-C++-signature block or expected-argument/type message). Preserve the exact error text, parser version and target identity as evidence.
- Never mass-call discovered functions with missing or dummy arguments. An incomplete call is permitted only for a manually reviewed, explicitly read-only target whose binding rejects invalid arity before entering native code; the allowlist, reason, arguments, timeout and result must be recorded.
- If the target is not proven safe, create a signature candidate task and stop at docstring/static metadata. A successful call, ambiguous exception or timeout is not a signature confirmation.
- Do not use constructors, setters, callbacks, network methods, file mutations, state transitions or unknown engine functions as signature probes.

## Traceback research method

- Capture exception type and message using sys.exc_info(); retain traceback.format_exc() and traceback.extract_tb() output with target, stage and timestamp.
- For a controlled TypeError, parse the exception message for argument counts, accepted types and Boost.Python overload signatures; keep the raw message alongside normalized parsed fields.
- Traceback frames can expose tb_frame.f_code, tb_lineno and f_locals. Persist frame names, file/line metadata and a whitelist of non-sensitive local variable names/types only.
- Never serialize arbitrary f_locals, player/account/session values, credentials, tokens, chat text or live game-state values. Redact values by default.
- An error message is evidence about that specific attempted call and runtime build; it is not automatically a complete or stable API contract.

## Coverage rules

- The hierarchy is a knowledge taxonomy, not a claim that every domain is reachable in every client state. Mark each topic as not_started, discovered, inspected, partial, blocked, unsupported or verified.
- Keep separate coverage for client build, runtime state, VFS namespace, package archive, Python source set and resource format. Record totals, completed counts, excluded counts, errors and truncation.
- sys.modules contains only modules loaded at that moment; sys.builtin_module_names is not a complete list of all native extensions. Neither is a complete module catalogue.
- GC APIs expose GC-tracked Python objects, not every native object or every object in the process. Avoid unbounded gc.get_objects and recursive referrer dumps.
- Do not use ctypes for arbitrary memory reads, native function calls or process mutation. It is not a safe general discovery mechanism.
- BigWorld.entities and live service objects are state- and visibility-dependent; do not claim they represent every server-side or client-side entity.
- Do not persist live personal/account/session values. Store types, member names, structural metadata and redacted diagnostics only.
- A missing observation is UNKNOWN or UNAVAILABLE unless the relevant namespace and scan path were demonstrably complete.

## Status vocabulary

- **BEHAVIOR_VERIFIED** — Behavior was confirmed by a reviewed safe test.
- **DISCOVERED** — The name or path was observed.
- **INSPECTED** — Safe metadata or structure was inspected.
- **UNAVAILABLE** — The item could not be accessed in this runtime or scan.
- **UNKNOWN** — Evidence is insufficient.

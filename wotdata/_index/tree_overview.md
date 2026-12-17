# World of Tanks Client Knowledge Tree

Top-down research taxonomy. Empty topics are research targets, not proof of absence.

Every individual JSON, Markdown and JSONL file is limited to 99 MiB.

## 00_runtime_environment — Runtime environment and process

- [01_python_runtime](00_runtime_environment/01_python_runtime/topic.md) — Python runtime, interpreter and OS
- [02_client_build](00_runtime_environment/02_client_build/topic.md) — Client build, executable and platform
- [03_loaded_modules](00_runtime_environment/03_loaded_modules/topic.md) — Loaded modules, built-ins and import namespace
- [04_paths_configuration](00_runtime_environment/04_paths_configuration/topic.md) — sys.path, working directory and configuration
- [05_process_environment](00_runtime_environment/05_process_environment/topic.md) — Process environment and runtime capabilities

## 01_cpp_core — Native engine and C/C++ extensions

- [01_bigworld](01_cpp_core/01_bigworld/topic.md) — BigWorld: world, time, entities, callbacks and engine bridge
- [02_resmgr_vfs](01_cpp_core/02_resmgr_vfs/topic.md) — ResMgr, DataSection and virtual filesystem API
- [03_math_types](01_cpp_core/03_math_types/topic.md) — Math, vectors, matrices, transforms and native value types
- [04_gui_render](01_cpp_core/04_gui_render/topic.md) — GUI roots, Scaleform, Gameface, cohtml and rendering
- [05_physics_world](01_cpp_core/05_physics_world/topic.md) — Physics, collision queries, spaces and world services
- [06_audio_input](01_cpp_core/06_audio_input/topic.md) — Wwise, SoundGroups, input, keys and devices
- [07_native_extensions](01_cpp_core/07_native_extensions/topic.md) — Wargaming/Lesta native extensions (_bw, _wg and related)
- [08_hidden_native_types](01_cpp_core/08_hidden_native_types/topic.md) — Opaque native classes, descriptors and undocumented bindings
- [09_native_signatures](01_cpp_core/09_native_signatures/topic.md) — Native callable metadata, docstrings and overload signatures

## 02_vfs_inventory — Virtual filesystem topology and archive discovery

- [01_vfs_namespace](02_vfs_inventory/01_vfs_namespace/topic.md) — VFS roots, directories, file paths and provenance
- [02_packages_archives](02_vfs_inventory/02_packages_archives/topic.md) — PKG containers, package members and archive relationships
- [03_resource_families](02_vfs_inventory/03_resource_families/topic.md) — Resource families, dependency paths and ownership
- [04_unknown_vfs](02_vfs_inventory/04_unknown_vfs/topic.md) — Unreachable roots, inaccessible paths and VFS gaps

## 03_python_scripts — Python 2.7 client architecture

- [01_bootstrap_lifecycle](03_python_scripts/01_bootstrap_lifecycle/topic.md) — Bootstrap, entry points, personality and application lifecycle
- [02_packages_modules](03_python_scripts/02_packages_modules/topic.md) — Packages, modules, imports and module graph
- [03_classes_methods](03_python_scripts/03_classes_methods/topic.md) — Classes, inheritance, MRO, methods and descriptors
- [04_gui](03_python_scripts/04_gui/topic.md) — GUI screens, app loader, controllers and UI application layers
- [05_gameplay](03_python_scripts/05_gameplay/topic.md) — Gameplay, Avatar, Vehicle, Arena and battle logic
- [06_items_economy](03_python_scripts/06_items_economy/topic.md) — Items, vehicle definitions, modules, equipment, crew and economy
- [07_account_services](03_python_scripts/07_account_services/topic.md) — Account, inventory, hangar, dossiers and session services
- [08_messaging_events](03_python_scripts/08_messaging_events/topic.md) — Events, callbacks, notifications, chat and messaging
- [09_dependency_injection](03_python_scripts/09_dependency_injection/topic.md) — Dependency injection, skeletons, interfaces and services
- [10_shared_utilities](03_python_scripts/10_shared_utilities/topic.md) — Helpers, time, effects, collections and common utilities
- [11_data_localization](03_python_scripts/11_data_localization/topic.md) — Client configuration, constants, localisation and dictionaries
- [12_other_packages](03_python_scripts/12_other_packages/topic.md) — Other discovered Python packages

## 04_network_contracts — Client/server contracts and replication

- [01_entity_definitions](04_network_contracts/01_entity_definitions/topic.md) — Entity .def schemas and entity inheritance
- [02_interfaces](04_network_contracts/02_interfaces/topic.md) — Reusable entity interfaces and Implements expansion
- [03_properties](04_network_contracts/03_properties/topic.md) — Replicated properties, types, flags and persistence
- [04_rpc_methods](04_network_contracts/04_rpc_methods/topic.md) — Client, cell and base RPC methods and signatures
- [05_network_runtime](04_network_contracts/05_network_runtime/topic.md) — Runtime proxies, channels, dispatch and replication
- [06_entities_xml](04_network_contracts/06_entities_xml/topic.md) — entities.xml registry and entity class mapping

## 05_data_resources — Static data and resource formats

- [01_xml_datasect](05_data_resources/01_xml_datasect/topic.md) — XML, DataSection, compiled XML and section schemas
- [02_entity_data](05_data_resources/02_entity_data/topic.md) — Static entity data, shared schemas and definition references
- [03_vehicles_items](05_data_resources/03_vehicles_items/topic.md) — Vehicle, module, ammunition, crew, equipment and item data
- [04_maps_spaces](05_data_resources/04_maps_spaces/topic.md) — Maps, spaces, terrain, collision and world geometry
- [05_models_geometry](05_data_resources/05_models_geometry/topic.md) — Models, visual, visual_processed and primitives_processed
- [06_textures_materials](05_data_resources/06_textures_materials/topic.md) — DDS textures, materials, shaders and render techniques
- [07_gui_assets](05_data_resources/07_gui_assets/topic.md) — GUI layouts, SWF, Gameface, HTML, fonts and localisation assets
- [08_audio_effects](05_data_resources/08_audio_effects/topic.md) — Wwise banks, sound events, particles, effects and animation
- [09_localization_dictionaries](05_data_resources/09_localization_dictionaries/topic.md) — Localisation files, dictionaries, string tables and language assets
- [10_particles_effects](05_data_resources/10_particles_effects/topic.md) — Particles, trails, decals, hit effects and visual effects
- [11_other_formats](05_data_resources/11_other_formats/topic.md) — Other formats and unidentified binary payloads

## 06_live_runtime — Live objects and state-dependent runtime

- [01_login](06_live_runtime/01_login/topic.md) — Login and account selection state
- [02_hangar](06_live_runtime/02_hangar/topic.md) — Hangar and selected vehicle state
- [03_battle](06_live_runtime/03_battle/topic.md) — Battle session and in-battle runtime state
- [04_replay_observer](06_live_runtime/04_replay_observer/topic.md) — Replay and observer states
- [05_player_session](06_live_runtime/05_player_session/topic.md) — Player/session object types and safe metadata only
- [06_entities](06_live_runtime/06_entities/topic.md) — Live entity classes, proxies and structural relationships
- [07_controllers_services](06_live_runtime/07_controllers_services/topic.md) — Live controllers, dependency instances and services
- [08_ui_runtime](06_live_runtime/08_ui_runtime/topic.md) — Live GUI roots, views, screens and components
- [09_state_differences](06_live_runtime/09_state_differences/topic.md) — Differences between voluntarily observed runtime states

## 07_execution_flows — Execution paths and behavior relationships

- [01_startup_flow](07_execution_flows/01_startup_flow/topic.md) — Startup, bootstrap and initialization sequences
- [02_state_transitions](07_execution_flows/02_state_transitions/topic.md) — Login, hangar, battle and replay transitions
- [03_call_graph](07_execution_flows/03_call_graph/topic.md) — Static call sites, callers, callees and observed relationships
- [04_event_flows](07_execution_flows/04_event_flows/topic.md) — Event subscriptions, callbacks, timers and notifications
- [05_resource_loading](07_execution_flows/05_resource_loading/topic.md) — Resource consumers, loaders, caches and dependency chains
- [06_ui_flows](07_execution_flows/06_ui_flows/topic.md) — Screen navigation, UI events and controller flows
- [07_network_flows](07_execution_flows/07_network_flows/topic.md) — RPC dispatch, property updates and replication flows
- [08_update_loops](07_execution_flows/08_update_loops/topic.md) — Tick/update loops, scheduling and lifecycle callbacks

## 08_api_reference — Symbol-level API reference

- [01_modules](08_api_reference/01_modules/topic.md) — Module API records and namespace ownership
- [02_classes_types](08_api_reference/02_classes_types/topic.md) — Classes, native types, bases and MRO
- [03_functions_methods](08_api_reference/03_functions_methods/topic.md) — Functions, methods, overloads and signatures
- [04_properties_descriptors](08_api_reference/04_properties_descriptors/topic.md) — Properties, descriptors, fields and safe access metadata
- [05_constants_enums](08_api_reference/05_constants_enums/topic.md) — Constants, enums and exported values
- [06_exceptions_errors](08_api_reference/06_exceptions_errors/topic.md) — Exception types, binding errors and error semantics
- [07_python_code_objects](08_api_reference/07_python_code_objects/topic.md) — Python 2.7 code objects, argument metadata and bytecode references

## 09_memory_diagnostics — Read-only memory and diagnostics

- [01_stack_tracebacks](09_memory_diagnostics/01_stack_tracebacks/topic.md) — Tracebacks, stack frames, exceptions and call context
- [02_gc_object_inventory](09_memory_diagnostics/02_gc_object_inventory/topic.md) — Bounded GC-tracked Python object type inventory
- [03_object_graphs](09_memory_diagnostics/03_object_graphs/topic.md) — Bounded object ownership and reference relationships
- [04_memory_limits](09_memory_diagnostics/04_memory_limits/topic.md) — Memory observations, scan budgets and bounded diagnostics

## 10_external_documentation — External documentation and references

- [01_official_docs](10_external_documentation/01_official_docs/topic.md) — Official Python, engine and middleware documentation
- [02_wargaming_docs](10_external_documentation/02_wargaming_docs/topic.md) — Wargaming/Lesta documentation, SDK notes and release notes
- [03_community_references](10_external_documentation/03_community_references/topic.md) — Community documentation, reverse-engineering notes and source references
- [04_external_source_repositories](10_external_documentation/04_external_source_repositories/topic.md) — External source repositories, stubs and API mirrors
- [05_version_differences](10_external_documentation/05_version_differences/topic.md) — Versioned API and client-build differences

## 11_unknowns_coverage — Unknowns, failures and coverage

- [01_unknown_symbols](11_unknowns_coverage/01_unknown_symbols/topic.md) — Discovered but not understood symbols and objects
- [02_unknown_formats](11_unknowns_coverage/02_unknown_formats/topic.md) — Unsupported, encrypted and unidentified resource formats
- [03_failed_inspections](11_unknowns_coverage/03_failed_inspections/topic.md) — Inspection failures, timeouts and retryable errors
- [04_signature_candidates](11_unknowns_coverage/04_signature_candidates/topic.md) — Native signatures awaiting safe review or confirmation
- [05_coverage_gaps](11_unknowns_coverage/05_coverage_gaps/topic.md) — Unreached namespaces, states, packages and incomplete scans
- [06_hypotheses](11_unknowns_coverage/06_hypotheses/topic.md) — Explicitly unverified hypotheses
- [07_conflicting_evidence](11_unknowns_coverage/07_conflicting_evidence/topic.md) — Conflicting observations and version-dependent evidence


# Static script analysis

- Source: scripts/client/gui/hangar_presets/providers/ranked_dynamic_gui_provider.pyc
- Source type: loose
- Package: 
- SHA-1: c1237f0571dc4d04f428d1e33ae96f9020612a1b
- Status: **BYTECODE_DECOMPILED**
- Module: ranked_dynamic_gui_provider

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- RankedHangarDynamicGuiProvider — class (line 7)
  - Bases: DefaultHangarDynamicGuiProvider
- RankedHangarDynamicGuiProvider._QUEUE_TYPE — assignment (line 8)
- RankedHangarDynamicGuiProvider._BONUS_TYPES — assignment (line 9)
- RankedHangarDynamicGuiProvider._LOBBY_HEADER_HELPER — assignment (line 10)
- RankedHangarDynamicGuiProvider._PRESETS_GETTER — assignment (line 11)

## Imports and inheritance

- ranked_dynamic_gui_provider -> constants (IMPORTS, line 2)
- ranked_dynamic_gui_provider -> gui.hangar_presets.obsolete.hangar_presets_getters (IMPORTS, line 3)
- ranked_dynamic_gui_provider -> gui.hangar_presets.providers (IMPORTS, line 4)
- ranked_dynamic_gui_provider -> gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers (IMPORTS, line 5)
- ranked_dynamic_gui_provider.RankedHangarDynamicGuiProvider -> DefaultHangarDynamicGuiProvider (INHERITS, line 7)

## Function and method calls


## Attribute access

- QUEUE_TYPE.RANKED [LOAD] (line 8)
- ARENA_BONUS_TYPE.RANKED [LOAD] (line 9)

## Control flow and exception handling


## Name references

- QUEUE_TYPE in RankedHangarDynamicGuiProvider (line 8)
- ARENA_BONUS_TYPE in RankedHangarDynamicGuiProvider (line 9)
- RankedLobbyHeaderHelper in RankedHangarDynamicGuiProvider (line 10)
- RankedPresetsGetter in RankedHangarDynamicGuiProvider (line 11)

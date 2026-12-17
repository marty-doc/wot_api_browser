# grinch.gui.hangar_presets.grinch_hangar_presets_getter runtime API

- Module: grinch.gui.hangar_presets.grinch_hangar_presets_getter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:11Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### grinch.gui.hangar_presets.grinch_hangar_presets_getter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "DefaultHangarDynamicGuiProvider", 
    "GrinchLobbyHeaderHelper", 
    "GrinchPresetsGetter", 
    "QUEUE_TYPE", 
    "absolute_import"
  ]
}

### grinch.gui.hangar_presets.grinch_hangar_presets_getter.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.hangar_presets.grinch_hangar_presets_getter.DefaultHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_PRESETS_GETTER", 
    "_QUEUE_TYPE", 
    "_VEHICLE_AUTO_SEARCH_HELPER", 
    "_VEHICLE_MENU_HELPER", 
    "_VEHICLE_PLAYLISTS_HELPER", 
    "getPresetsGetter"
  ], 
  "bases": [
    "gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
  ]
}

### grinch.gui.hangar_presets.grinch_hangar_presets_getter.DefaultHangarDynamicGuiProvider.getPresetsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.hangar_presets.grinch_hangar_presets_getter.DefaultHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/default_dynamic_gui_provider.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.hangar_presets.grinch_hangar_presets_getter.GrinchLobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDisabledFightTooltipData", 
    "_getOutSquadTooltipData", 
    "getHeaderType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

### grinch.gui.hangar_presets.grinch_hangar_presets_getter.GrinchLobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.hangar_presets.grinch_hangar_presets_getter.GrinchLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.hangar_presets.grinch_hangar_presets_getter.GrinchLobbyHeaderHelper._getOutSquadTooltipData

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.hangar_presets.grinch_hangar_presets_getter.GrinchLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.hangar_presets.grinch_hangar_presets_getter.GrinchLobbyHeaderHelper.getHeaderType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.hangar_presets.grinch_hangar_presets_getter.GrinchLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.hangar_presets.grinch_hangar_presets_getter.GrinchPresetsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_QUEUE_TYPE"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

### grinch.gui.hangar_presets.grinch_hangar_presets_getter.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.hangar_presets.grinch_hangar_presets_getter.ARENA_BONUS_TYPE — INHERITS → constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- grinch.gui.hangar_presets.grinch_hangar_presets_getter.ARENA_BONUS_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.hangar_presets.grinch_hangar_presets_getter.DefaultHangarDynamicGuiProvider — DECLARES_METHOD → grinch.gui.hangar_presets.grinch_hangar_presets_getter.DefaultHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- grinch.gui.hangar_presets.grinch_hangar_presets_getter.DefaultHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- grinch.gui.hangar_presets.grinch_hangar_presets_getter.GrinchLobbyHeaderHelper — DECLARES_METHOD → grinch.gui.hangar_presets.grinch_hangar_presets_getter.GrinchLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- grinch.gui.hangar_presets.grinch_hangar_presets_getter.GrinchLobbyHeaderHelper — DECLARES_METHOD → grinch.gui.hangar_presets.grinch_hangar_presets_getter.GrinchLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- grinch.gui.hangar_presets.grinch_hangar_presets_getter.GrinchLobbyHeaderHelper — DECLARES_METHOD → grinch.gui.hangar_presets.grinch_hangar_presets_getter.GrinchLobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- grinch.gui.hangar_presets.grinch_hangar_presets_getter.GrinchLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- grinch.gui.hangar_presets.grinch_hangar_presets_getter.GrinchPresetsGetter — INHERITS → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- grinch.gui.hangar_presets.grinch_hangar_presets_getter.QUEUE_TYPE — INHERITS → constants.QUEUE_TYPE (Runtime class __bases__)
- grinch.gui.hangar_presets.grinch_hangar_presets_getter.QUEUE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:11Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 11 relationships.

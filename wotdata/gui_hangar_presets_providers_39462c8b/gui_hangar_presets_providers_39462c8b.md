# gui.hangar_presets.providers runtime API

- Module: gui.hangar_presets.providers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:44Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gui.hangar_presets.providers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "DefaultHangarDynamicGuiProvider", 
    "EventHangarDynamicGuiProvider", 
    "MapboxHangarDynamicGuiProvider", 
    "MapsTrainingHangarDynamicGuiProvider", 
    "QUEUE_TYPE", 
    "RandomHangarDynamicGuiProvider", 
    "RandomNP2HangarDynamicGuiProvider", 
    "RankedHangarDynamicGuiProvider", 
    "SpecBattleHangarDynamicGuiProvider", 
    "WinbackHangarDynamicGuiProvider", 
    "base_dynamic_gui_provider", 
    "default_dynamic_gui_provider", 
    "event_dynamic_gui_provider", 
    "mapbox_dynamic_gui_provider", 
    "maps_training_dynamic_gui_provider", 
    "random_dynamic_gui_providers", 
    "ranked_dynamic_gui_provider", 
    "registerHangarDynamicGuiProvider", 
    "spec_battle_dynamic_gui_providers"
  ]
}

### gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider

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

### gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider.getPresetsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider", 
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

### gui.hangar_presets.providers.EventHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_QUEUE_TYPE", 
    "getLobbyHeaderHelper"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

### gui.hangar_presets.providers.EventHangarDynamicGuiProvider.getLobbyHeaderHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.EventHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/event_dynamic_gui_provider.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.MapboxHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_PRESETS_GETTER", 
    "_QUEUE_TYPE"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

### gui.hangar_presets.providers.MapsTrainingHangarDynamicGuiProvider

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

### gui.hangar_presets.providers.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.hangar_presets.providers.RandomHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_MISSIONS_HELPER", 
    "_PRESETS_GETTER", 
    "_QUEUE_TYPE", 
    "_VEHICLE_PLAYLISTS_HELPER"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

### gui.hangar_presets.providers.RandomNP2HangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_MISSIONS_HELPER", 
    "_PRESETS_GETTER", 
    "_QUEUE_TYPE", 
    "_VEHICLE_PLAYLISTS_HELPER"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

### gui.hangar_presets.providers.RankedHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_PRESETS_GETTER", 
    "_QUEUE_TYPE"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

### gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "GUI_TYPE_TO_SPEC_SETTINGS", 
    "createAllBonusTypes", 
    "createByPrbEntity", 
    "getBattleModifiers", 
    "getLobbyHeaderHelper", 
    "getMissionsHelper", 
    "getPresetsGetter", 
    "getSuggestedBonusType", 
    "getVehicleMenuHelper"
  ], 
  "bases": [
    "gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
  ]
}

### gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.createAllBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/spec_battle_dynamic_gui_providers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.createByPrbEntity

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbEntity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/spec_battle_dynamic_gui_providers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getBattleModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/spec_battle_dynamic_gui_providers.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getLobbyHeaderHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/spec_battle_dynamic_gui_providers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getMissionsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/spec_battle_dynamic_gui_providers.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getPresetsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/spec_battle_dynamic_gui_providers.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getSuggestedBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/spec_battle_dynamic_gui_providers.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getVehicleMenuHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/spec_battle_dynamic_gui_providers.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.WinbackHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_MISSIONS_HELPER", 
    "_QUEUE_TYPE", 
    "_VEHICLE_PLAYLISTS_HELPER"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

### gui.hangar_presets.providers.registerHangarDynamicGuiProvider

- Kind: function
- Signature: (queueType, processor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "queueType", 
      "processor"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- gui.hangar_presets.providers.DefaultHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.EventHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.EventHangarDynamicGuiProvider.getLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.providers.EventHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.MapboxHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.MapsTrainingHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.RandomHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.RandomNP2HangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.RankedHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.createAllBonusTypes (Runtime class dictionary)
- gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.createByPrbEntity (Runtime class dictionary)
- gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getBattleModifiers (Runtime class dictionary)
- gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getMissionsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getSuggestedBonusType (Runtime class dictionary)
- gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider.getVehicleMenuHelper (Runtime class dictionary)
- gui.hangar_presets.providers.SpecBattleHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.WinbackHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers — IMPORTS → gui.hangar_presets.providers.base_dynamic_gui_provider (Runtime module namespace reference)
- gui.hangar_presets.providers — IMPORTS → gui.hangar_presets.providers.default_dynamic_gui_provider (Runtime module namespace reference)
- gui.hangar_presets.providers — IMPORTS → gui.hangar_presets.providers.event_dynamic_gui_provider (Runtime module namespace reference)
- gui.hangar_presets.providers — IMPORTS → gui.hangar_presets.providers.mapbox_dynamic_gui_provider (Runtime module namespace reference)
- gui.hangar_presets.providers — IMPORTS → gui.hangar_presets.providers.maps_training_dynamic_gui_provider (Runtime module namespace reference)
- gui.hangar_presets.providers — IMPORTS → gui.hangar_presets.providers.random_dynamic_gui_providers (Runtime module namespace reference)
- gui.hangar_presets.providers — IMPORTS → gui.hangar_presets.providers.ranked_dynamic_gui_provider (Runtime module namespace reference)
- gui.hangar_presets.providers — IMPORTS → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:44Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 27 relationships.

# gui.hangar_presets.providers.mapbox_dynamic_gui_provider runtime API

- Module: gui.hangar_presets.providers.mapbox_dynamic_gui_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:46Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "DefaultHangarDynamicGuiProvider", 
    "MapboxHangarDynamicGuiProvider", 
    "MapboxLobbyHeaderHelper", 
    "MapboxMissionsGuiHelper", 
    "MapboxPresetsGetter", 
    "QUEUE_TYPE"
  ]
}

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider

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

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider", 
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

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxHangarDynamicGuiProvider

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

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxLobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_IN_SQUAD_TOOLTIP_KEY", 
    "_OUT_SQUAD_TOOLTIP_KEY", 
    "_getDisabledFightTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxLobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
  ]
}

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper.isDailyMissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/missions/missions_helpers.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper.isPM3MissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/missions/missions_helpers.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxPresetsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_MapboxPresetsGetter__mapboxController", 
    "_QUEST_FLAGS_GETTER", 
    "getHangarAlertBlock"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter"
  ]
}

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxPresetsGetter.getHangarAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.mapbox_dynamic_gui_provider.QUEUE_TYPE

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.DefaultHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper — DECLARES_METHOD → gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper — DECLARES_METHOD → gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxMissionsGuiHelper — INHERITS → gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxPresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxPresetsGetter.getHangarAlertBlock (Runtime class dictionary)
- gui.hangar_presets.providers.mapbox_dynamic_gui_provider.MapboxPresetsGetter — INHERITS → gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:46Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 10 relationships.

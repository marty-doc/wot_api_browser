# comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider runtime API

- Module: comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:50Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "Comp7LightHangarDynamicGuiProvider", 
    "Comp7LightLobbyHeaderHelper", 
    "Comp7LightMissionsGuiHelper", 
    "DefaultHangarDynamicGuiProvider", 
    "QUEUE_TYPE", 
    "absolute_import"
  ]
}

### comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.ARENA_BONUS_TYPE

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

### comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_QUEUE_TYPE"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

### comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightLobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7LightLobbyHeaderHelper__comp7LightController", 
    "_Comp7LightLobbyHeaderHelper__platoonController", 
    "_getDisabledFightTooltipData", 
    "_getOutSquadTooltipData", 
    "getFooterType", 
    "getHeaderType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

### comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightLobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightLobbyHeaderHelper._getOutSquadTooltipData

- Kind: method
- Signature: (cls, prbValidation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "prbValidation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightLobbyHeaderHelper.getFooterType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightLobbyHeaderHelper.getHeaderType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightMissionsGuiHelper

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
    "gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
  ]
}

### comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightMissionsGuiHelper.isDailyMissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightMissionsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/missions/missions_helpers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightMissionsGuiHelper.isPM3MissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightMissionsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/missions/missions_helpers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.DefaultHangarDynamicGuiProvider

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

### comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.DefaultHangarDynamicGuiProvider", 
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

### comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.QUEUE_TYPE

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

- comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightLobbyHeaderHelper — DECLARES_METHOD → comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightLobbyHeaderHelper — DECLARES_METHOD → comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightLobbyHeaderHelper — DECLARES_METHOD → comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightLobbyHeaderHelper.getFooterType (Runtime class dictionary)
- comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightLobbyHeaderHelper — DECLARES_METHOD → comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightLobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightMissionsGuiHelper — DECLARES_METHOD → comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightMissionsGuiHelper — DECLARES_METHOD → comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.Comp7LightMissionsGuiHelper — INHERITS → gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper (Runtime class __bases__)
- comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.DefaultHangarDynamicGuiProvider — DECLARES_METHOD → comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- comp7_light.gui.hangar_presets.comp7_light_dynamic_gui_provider.DefaultHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:50Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 11 relationships.

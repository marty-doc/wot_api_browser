# comp7.gui.hangar_presets.comp7_dynamic_gui_provider runtime API

- Module: comp7.gui.hangar_presets.comp7_dynamic_gui_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:54:04Z
- Symbols: 94
- Resources: 0

## Runtime symbols

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BattleModifiers", 
    "Comp7HangarDynamicGuiProvider", 
    "Comp7LobbyHeaderHelper", 
    "Comp7MissionsGuiHelper", 
    "DefaultHangarDynamicGuiProvider", 
    "IComp7Controller", 
    "QUEUE_TYPE", 
    "absolute_import", 
    "dependency", 
    "getComp7BattleModifiers"
  ]
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.ARENA_BONUS_TYPE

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

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_BattleModifiers__domain", 
    "_BattleModifiers__id", 
    "_BattleModifiers__makeId", 
    "_BattleModifiers__modifiers", 
    "_BattleModifiers__scope", 
    "_initFromConfig", 
    "_initFromDescr", 
    "clearConstantsModifications", 
    "clearVehicleModifications", 
    "descr", 
    "domain", 
    "get", 
    "getConstantsModification", 
    "getConstantsOriginal", 
    "getVehicleModification", 
    "getVsePlansByAspect", 
    "haveDomain", 
    "haveScope", 
    "id", 
    "retrieveDescr", 
    "scope"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable", 
    "battle_modifiers_common.battle_modifiers.BattleModifiers"
  ]
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers._BattleModifiers__makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers._initFromConfig

- Kind: method
- Signature: (self, config, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.clearConstantsModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.clearVehicleModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.descr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "31"
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.domain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.get

- Kind: method
- Signature: (self, paramId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getConstantsModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getConstantsOriginal

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getVehicleModification

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getVsePlansByAspect

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aspect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.haveDomain

- Kind: method
- Signature: (self, domain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "domain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.haveScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.id

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.retrieveDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descr", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "31"
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.scope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_Comp7HangarDynamicGuiProvider__comp7Controller", 
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_QUEUE_TYPE", 
    "getBattleModifiers"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider.getBattleModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/hangar_presets/comp7_dynamic_gui_provider.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7LobbyHeaderHelper__comp7Controller", 
    "_Comp7LobbyHeaderHelper__platoonController", 
    "_getDisabledFightTooltipData", 
    "_getOutSquadTooltipData", 
    "getFooterType", 
    "getHeaderType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper._getOutSquadTooltipData

- Kind: method
- Signature: (cls, prbValidation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "prbValidation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper.getFooterType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper.getHeaderType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper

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

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper.isDailyMissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/missions/missions_helpers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper.isPM3MissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/missions/missions_helpers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider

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

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider", 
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

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "retryTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.QUEUE_TYPE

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

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.getComp7BattleModifiers

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers._initFromConfig (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers._initFromDescr (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.descr (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.domain (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.get (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getConstantsModification (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getVehicleModification (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.haveDomain (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.haveScope (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.id (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.retrieveDescr (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.scope (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — INHERITS → battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider.getBattleModifiers (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper.getFooterType (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper — INHERITS → gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:54:04Z | runtime_introspection | Read-only REPL inventory: 94 symbols and 93 relationships.

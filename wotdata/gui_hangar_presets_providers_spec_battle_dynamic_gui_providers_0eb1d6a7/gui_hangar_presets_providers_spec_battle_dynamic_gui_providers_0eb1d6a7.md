# gui.hangar_presets.providers.spec_battle_dynamic_gui_providers runtime API

- Module: gui.hangar_presets.providers.spec_battle_dynamic_gui_providers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:47Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "BaseHangarDynamicGuiProvider", 
    "DEFAULT_SPEC_GUI_SETTINGS", 
    "DefaultHangarVehicleMenuHelper", 
    "DefaultLobbyHeaderHelper", 
    "DefaultMissionsGuiHelper", 
    "EmptyHangarDynamicGuiProvider", 
    "QUEUE_TYPE", 
    "SpecBattleGuiSettings", 
    "SpecBattleHangarDynamicGuiProvider", 
    "SpecBattlePresetsGetter", 
    "namedtuple", 
    "typing"
  ]
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.ARENA_BONUS_TYPE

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

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_VEHICLE_AUTO_SEARCH_HELPER", 
    "_VEHICLE_MENU_HELPER", 
    "_VEHICLE_PLAYLISTS_HELPER", 
    "createAllBonusTypes", 
    "getBonusCapsOverrides", 
    "getLobbyHeaderHelper", 
    "getMissionsHelper", 
    "getSuggestedBonusType", 
    "getVehicleAutoSearchHelper", 
    "getVehicleMenuHelper", 
    "getVehiclePlaylistsHelper"
  ], 
  "bases": [
    "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider"
  ]
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.createAllBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getBonusCapsOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getLobbyHeaderHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getMissionsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getSuggestedBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getVehicleAutoSearchHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getVehicleMenuHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getVehiclePlaylistsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DEFAULT_SPEC_GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "bonusType", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "modifiersGetter", 
      "type": "__builtin__.instancemethod"
    }, 
    {
      "name": "lobbyHelper", 
      "type": "__builtin__.type"
    }, 
    {
      "name": "missionsHelper", 
      "type": "__builtin__.type"
    }, 
    {
      "name": "vehicleMenuHelper", 
      "type": "__builtin__.type"
    }
  ], 
  "class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings"
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultHangarVehicleMenuHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getMenuEntries"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_menu_helper.IHangarVehicleMenuHelper"
  ]
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultHangarVehicleMenuHelper.getMenuEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultHangarVehicleMenuHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/vehicle_menu_helper.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_IN_SQUAD_TOOLTIP_KEY", 
    "_OUT_SQUAD_TOOLTIP_KEY", 
    "_getCommonFightTooltipData", 
    "_getDisabledFightTooltipData", 
    "_getInSquadTooltipData", 
    "_getLobbyHeaderSuitableTypes", 
    "_getOutSquadTooltipData", 
    "getFightControlTooltipData", 
    "getFooterType", 
    "getHeaderType", 
    "getSquadControlTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.ILobbyHeaderControlsHelper"
  ]
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getCommonFightTooltipData

- Kind: method
- Signature: (cls, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper", 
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
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getInSquadTooltipData

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getOutSquadTooltipData

- Kind: method
- Signature: (cls, prbValidation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "prbValidation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper.getFightControlTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad, isFightBtnDisabled, isNavigationEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad", 
      "isFightBtnDisabled", 
      "isNavigationEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper.getFooterType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper.getHeaderType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper.getSquadControlTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper", 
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
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper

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

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper.isDailyMissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/missions/missions_helpers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper.isPM3MissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/missions/missions_helpers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_DEFAULT_BATTLE_MODIFIERS", 
    "_DEFAULT_PRESETS_GETTER", 
    "createAllBonusTypes", 
    "createByPrbEntity", 
    "getBattleModifiers", 
    "getBonusCapsOverrides", 
    "getDefaultBattleModifiers", 
    "getDefaultBonusCapsOverrides", 
    "getDefaultLobbyHeaderHelper", 
    "getDefaultMissionsHelper", 
    "getDefaultPresetsGetter", 
    "getDefaultSuggestedBonusType", 
    "getDefaultVehicleAutoSearchHelper", 
    "getDefaultVehicleMenuHelper", 
    "getDefaultVehiclePlaylistsHelper", 
    "getLobbyHeaderHelper", 
    "getMissionsHelper", 
    "getPresetsGetter", 
    "getSuggestedBonusType", 
    "getVehicleAutoSearchHelper", 
    "getVehicleMenuHelper", 
    "getVehiclePlaylistsHelper"
  ], 
  "bases": [
    "gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider"
  ]
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.createAllBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.createByPrbEntity

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbEntity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getBattleModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getBonusCapsOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultBattleModifiers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultBonusCapsOverrides

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultLobbyHeaderHelper

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultMissionsHelper

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultPresetsGetter

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultSuggestedBonusType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultVehicleAutoSearchHelper

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultVehicleMenuHelper

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultVehiclePlaylistsHelper

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getLobbyHeaderHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getMissionsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getPresetsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getSuggestedBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getVehicleAutoSearchHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getVehicleMenuHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getVehiclePlaylistsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.QUEUE_TYPE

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

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SpecBattleGuiSettings(bonusType, modifiersGetter, lobbyHelper, missionsHelper, vehicleMenuHelper)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonusType", 
    "lobbyHelper", 
    "missionsHelper", 
    "modifiersGetter", 
    "vehicleMenuHelper"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SpecBattleGuiSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SpecBattleGuiSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.bonusType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings"
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.lobbyHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings"
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.missionsHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings"
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.modifiersGetter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings"
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.vehicleMenuHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings"
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider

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

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.createAllBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider", 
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

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.createByPrbEntity

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider", 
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

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getBattleModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider", 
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

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getLobbyHeaderHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider", 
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

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getMissionsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider", 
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

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getPresetsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider", 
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

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getSuggestedBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider", 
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

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getVehicleMenuHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider", 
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

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattlePresetsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GUI_TYPE_TO_QUEST_FLAGS", 
    "_getQuestFlagsGetter"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter"
  ]
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattlePresetsGetter._getQuestFlagsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattlePresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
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

- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.createAllBonusTypes (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getBonusCapsOverrides (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getMissionsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getSuggestedBonusType (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getVehicleAutoSearchHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getVehicleMenuHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider.getVehiclePlaylistsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.BaseHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultHangarVehicleMenuHelper — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultHangarVehicleMenuHelper.getMenuEntries (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultHangarVehicleMenuHelper — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_menu_helper.IHangarVehicleMenuHelper (Runtime class __bases__)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getCommonFightTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getInSquadTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper.getFightControlTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper.getFooterType (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper.getSquadControlTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.ILobbyHeaderControlsHelper (Runtime class __bases__)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.DefaultMissionsGuiHelper — INHERITS → gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.createAllBonusTypes (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.createByPrbEntity (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getBattleModifiers (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getBonusCapsOverrides (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultBattleModifiers (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultBonusCapsOverrides (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultMissionsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultPresetsGetter (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultSuggestedBonusType (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultVehicleAutoSearchHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultVehicleMenuHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getDefaultVehiclePlaylistsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getMissionsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getSuggestedBonusType (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getVehicleAutoSearchHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getVehicleMenuHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider.getVehiclePlaylistsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.EmptyHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings._asdict (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings._make (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings._replace (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings — DECLARES_PROPERTY → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.bonusType (Runtime property descriptor)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings — DECLARES_PROPERTY → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.lobbyHelper (Runtime property descriptor)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings — DECLARES_PROPERTY → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.missionsHelper (Runtime property descriptor)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings — DECLARES_PROPERTY → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.modifiersGetter (Runtime property descriptor)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings — DECLARES_PROPERTY → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings.vehicleMenuHelper (Runtime property descriptor)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.createAllBonusTypes (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.createByPrbEntity (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getBattleModifiers (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getMissionsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getSuggestedBonusType (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider.getVehicleMenuHelper (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattlePresetsGetter — DECLARES_METHOD → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattlePresetsGetter._getQuestFlagsGetter (Runtime class dictionary)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattlePresetsGetter — INHERITS → gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter (Runtime class __bases__)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers — EXPOSES_RUNTIME_INSTANCE → gui.hangar_presets.providers.spec_battle_dynamic_gui_providers.SpecBattleGuiSettings (Instance found in module global namespace)
- gui.hangar_presets.providers.spec_battle_dynamic_gui_providers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:47Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 67 relationships.

# fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider runtime API

- Module: fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:32Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BaseHangarDynamicGuiProvider", 
    "DefaultMissionsGuiHelper", 
    "FunRandomHangarDynamicGuiProvider", 
    "FunRandomHangarVehicleMenuHelper", 
    "FunRandomLobbyHeaderHelper", 
    "FunSubModesWatcher", 
    "absolute_import", 
    "hasDesiredSubMode"
  ]
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider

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

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.createAllBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider", 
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

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getBonusCapsOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider", 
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

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getLobbyHeaderHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider", 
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

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getMissionsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider", 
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

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getSuggestedBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider", 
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

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehicleAutoSearchHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider", 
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

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehicleMenuHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider", 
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

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehiclePlaylistsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider", 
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

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper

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

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper.isDailyMissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper", 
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

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper.isPM3MissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper", 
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

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_VEHICLE_MENU_HELPER", 
    "getBattleModifiers"
  ], 
  "bases": [
    "gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider.getBattleModifiers

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarVehicleMenuHelper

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

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarVehicleMenuHelper.getMenuEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarVehicleMenuHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_vehicle_menu_helper.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getDisabledFightTooltipData", 
    "_getOutSquadTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper._getOutSquadTooltipData

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "subModesIDs", 
      "isOrdered"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "subModesWatcher", 
      "subModeID"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.hasDesiredSubMode

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 66, 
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

- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.ARENA_BONUS_TYPE — INHERITS → constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.ARENA_BONUS_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.createAllBonusTypes (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getBonusCapsOverrides (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getLobbyHeaderHelper (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getMissionsHelper (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getSuggestedBonusType (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehicleAutoSearchHelper (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehicleMenuHelper (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehiclePlaylistsHelper (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.BaseHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.DefaultMissionsGuiHelper — INHERITS → gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider.getBattleModifiers (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarVehicleMenuHelper — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarVehicleMenuHelper.getMenuEntries (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomHangarVehicleMenuHelper — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_menu_helper.IHangarVehicleMenuHelper (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunRandomLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.hangar_presets.fun_hangar_dynamic_gui_provider.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:32Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 39 relationships.

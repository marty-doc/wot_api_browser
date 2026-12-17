# last_stand.gui.hangar_presets.ls_dynamic_gui_providers runtime API

- Module: last_stand.gui.hangar_presets.ls_dynamic_gui_providers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:38Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### last_stand.gui.hangar_presets.ls_dynamic_gui_providers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "DefaultHangarDynamicGuiProvider", 
    "LSHangarDynamicGuiProvider", 
    "LSHangarVehicleMenuHelper", 
    "LSHardHangarDynamicGuiProvider", 
    "LSLobbyHeaderHelper", 
    "LSMediumHangarDynamicGuiProvider", 
    "LSVehicleAutoSearchHelper", 
    "QUEUE_TYPE", 
    "absolute_import"
  ]
}

### last_stand.gui.hangar_presets.ls_dynamic_gui_providers.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.hangar_presets.ls_dynamic_gui_providers.DefaultHangarDynamicGuiProvider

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

### last_stand.gui.hangar_presets.ls_dynamic_gui_providers.DefaultHangarDynamicGuiProvider.getPresetsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.hangar_presets.ls_dynamic_gui_providers.DefaultHangarDynamicGuiProvider", 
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

### last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_QUEUE_TYPE", 
    "_VEHICLE_AUTO_SEARCH_HELPER", 
    "_VEHICLE_MENU_HELPER"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

### last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSHangarVehicleMenuHelper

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

### last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSHangarVehicleMenuHelper.getMenuEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSHangarVehicleMenuHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/vehicle_menu_helper.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSHardHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_QUEUE_TYPE"
  ], 
  "bases": [
    "last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSHangarDynamicGuiProvider"
  ]
}

### last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSLobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDisabledFightTooltipData", 
    "_getOutSquadTooltipData", 
    "getFooterType", 
    "getHeaderType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

### last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSLobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSLobbyHeaderHelper._getOutSquadTooltipData

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSLobbyHeaderHelper.getFooterType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSLobbyHeaderHelper.getHeaderType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSMediumHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_QUEUE_TYPE"
  ], 
  "bases": [
    "last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSHangarDynamicGuiProvider"
  ]
}

### last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSVehicleAutoSearchHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_LSVehicleAutoSearchHelper__lsCtrl", 
    "getVehiclesLevelsChecker"
  ], 
  "bases": [
    "gui.prb_control.prb_helpers.DefaultVehicleAutoSearchHelper"
  ]
}

### last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSVehicleAutoSearchHelper.getVehiclesLevelsChecker

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSVehicleAutoSearchHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/__init__.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.hangar_presets.ls_dynamic_gui_providers.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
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

- last_stand.gui.hangar_presets.ls_dynamic_gui_providers.ARENA_BONUS_TYPE — INHERITS → constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- last_stand.gui.hangar_presets.ls_dynamic_gui_providers.ARENA_BONUS_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.hangar_presets.ls_dynamic_gui_providers.DefaultHangarDynamicGuiProvider — DECLARES_METHOD → last_stand.gui.hangar_presets.ls_dynamic_gui_providers.DefaultHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_dynamic_gui_providers.DefaultHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSHangarVehicleMenuHelper — DECLARES_METHOD → last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSHangarVehicleMenuHelper.getMenuEntries (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSHangarVehicleMenuHelper — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_menu_helper.IHangarVehicleMenuHelper (Runtime class __bases__)
- last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSHardHangarDynamicGuiProvider — INHERITS → last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSHangarDynamicGuiProvider (Runtime class __bases__)
- last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSLobbyHeaderHelper — DECLARES_METHOD → last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSLobbyHeaderHelper — DECLARES_METHOD → last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSLobbyHeaderHelper — DECLARES_METHOD → last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSLobbyHeaderHelper.getFooterType (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSLobbyHeaderHelper — DECLARES_METHOD → last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSLobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSMediumHangarDynamicGuiProvider — INHERITS → last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSHangarDynamicGuiProvider (Runtime class __bases__)
- last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSVehicleAutoSearchHelper — DECLARES_METHOD → last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSVehicleAutoSearchHelper.getVehiclesLevelsChecker (Runtime class dictionary)
- last_stand.gui.hangar_presets.ls_dynamic_gui_providers.LSVehicleAutoSearchHelper — INHERITS → gui.prb_control.prb_helpers.DefaultVehicleAutoSearchHelper (Runtime class __bases__)
- last_stand.gui.hangar_presets.ls_dynamic_gui_providers.QUEUE_TYPE — INHERITS → constants.QUEUE_TYPE (Runtime class __bases__)
- last_stand.gui.hangar_presets.ls_dynamic_gui_providers.QUEUE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:38Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 18 relationships.

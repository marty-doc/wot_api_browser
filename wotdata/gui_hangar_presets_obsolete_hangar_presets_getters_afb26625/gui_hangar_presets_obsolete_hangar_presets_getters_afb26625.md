# gui.hangar_presets.obsolete.hangar_presets_getters runtime API

- Module: gui.hangar_presets.obsolete.hangar_presets_getters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:43Z
- Symbols: 148
- Resources: 0

## Runtime symbols

### gui.hangar_presets.obsolete.hangar_presets_getters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BasePresetsGetter", 
    "DefaultHangarControlsHelper", 
    "DefaultPresetsGetter", 
    "DefaultQuestFlagsGetter", 
    "EmptyPresetsGetter", 
    "HANGAR_CONSTS", 
    "IMapboxController", 
    "IPresetsGetter", 
    "IRankedBattlesController", 
    "MapboxPresetsGetter", 
    "MapboxQuestFlagsGetter", 
    "RandomHangarControlsHelper", 
    "RandomPresetsGetter", 
    "RankedPresetsGetter", 
    "RankedQuestFlagsGetter", 
    "SpecBattlePresetsGetter", 
    "dependency", 
    "ifComponentInPreset", 
    "typing"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_HANGAR_CONTROLS_HELPER", 
    "_QUEST_FLAGS_GETTER", 
    "_getQuestFlagsGetter", 
    "getAmmoInjectViewAlias", 
    "getCarouselSettings", 
    "getHangarControlsHelper", 
    "getHangarHeaderBlock", 
    "getHangarWidgetAlias", 
    "getPreset"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter._getQuestFlagsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getAmmoInjectViewAlias

- Kind: method
- Signature: (presetGetter, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "presetGetter"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_helpers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getCarouselSettings

- Kind: method
- Signature: (presetGetter, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "presetGetter"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_helpers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getHangarControlsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getHangarHeaderBlock

- Kind: method
- Signature: (presetGetter, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "presetGetter"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_helpers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getHangarWidgetAlias

- Kind: method
- Signature: (presetGetter, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "presetGetter"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_helpers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.DefaultHangarControlsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getEasyTankEquipSetupData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_getters.DefaultHangarControlsHelper.getEasyTankEquipSetupData

- Kind: method
- Signature: (cls, state, needToShowRepairButton, isAvailableForVehicleByLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.DefaultHangarControlsHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "state", 
      "needToShowRepairButton", 
      "isAvailableForVehicleByLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/controls_helpers.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_HANGAR_CONTROLS_HELPER", 
    "_QUEST_FLAGS_GETTER"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_getters.DefaultQuestFlagsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SUPPORTED_FLAGS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_DEFAULT_AMMO_INJECT_VIEW_ALIAS", 
    "_DEFAULT_AMMO_SETUP_VIEW_ALIAS", 
    "getAmmoInjectViewAlias", 
    "getAmmoSetupViewAlias", 
    "getCarouselSettings", 
    "getDefaultAmmoInjectViewAlias", 
    "getDefaultAmmoSetupViewAlias", 
    "getDefaultCarouselSettings", 
    "getDefaultHangarAlertBlock", 
    "getDefaultHangarControlsHelper", 
    "getDefaultHangarHeaderBlock", 
    "getDefaultHangarWidgetAlias", 
    "getDefaultPreset", 
    "getHangarAlertBlock", 
    "getHangarControlsHelper", 
    "getHangarHeaderBlock", 
    "getHangarWidgetAlias", 
    "getPreset"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getAmmoInjectViewAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getAmmoSetupViewAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getCarouselSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultAmmoInjectViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultAmmoSetupViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultCarouselSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultHangarAlertBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultHangarControlsHelper

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultHangarHeaderBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultHangarWidgetAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultPreset

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getHangarAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getHangarControlsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getHangarHeaderBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getHangarWidgetAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.HANGAR_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ALERT_MESSAGE", 
    "AMMUNITION", 
    "AMMUNITION_INJECT", 
    "CAROUSEL", 
    "CREW", 
    "DAILY_QUEST", 
    "HEADER", 
    "HEADER_QUEST_FLAGS", 
    "HEADER_WIDGET", 
    "PRESTIGE_WIDGET", 
    "SWITCH_MODE", 
    "VEHICLE_PARAMETERS", 
    "VEHICLE_RESEARCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "surveyData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "numBattles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController"
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getAmmoInjectViewAlias", 
    "getAmmoSetupViewAlias", 
    "getCarouselSettings", 
    "getHangarAlertBlock", 
    "getHangarControlsHelper", 
    "getHangarHeaderBlock", 
    "getHangarWidgetAlias", 
    "getPreset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getAmmoInjectViewAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getAmmoSetupViewAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getCarouselSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getHangarAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getHangarControlsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getHangarHeaderBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getHangarWidgetAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankChangeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftRequiredBorder", 
      "rightRequiredBorder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "currentProgress", 
      "lastProgress", 
      "maxProgress", 
      "shields", 
      "lastShields", 
      "isBonusBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLoser"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLoser", 
      "stepDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rankedInfo", 
      "questsProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.MapboxPresetsGetter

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

### gui.hangar_presets.obsolete.hangar_presets_getters.MapboxPresetsGetter.getHangarAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.MapboxPresetsGetter", 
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

### gui.hangar_presets.obsolete.hangar_presets_getters.MapboxQuestFlagsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SUPPORTED_FLAGS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_getters.RandomHangarControlsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_RES_SHORTCUT", 
    "_RandomHangarControlsHelper__easyTankEquipController", 
    "_RandomHangarControlsHelper__limitedUIController", 
    "getEasyTankEquipSetupData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_getters.RandomHangarControlsHelper.getEasyTankEquipSetupData

- Kind: method
- Signature: (cls, state, needToShowRepairButton, isAvailableForVehicleByLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.RandomHangarControlsHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "state", 
      "needToShowRepairButton", 
      "isAvailableForVehicleByLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/controls_helpers.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.RandomPresetsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_HANGAR_CONTROLS_HELPER"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_getters.RankedPresetsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_QUEST_FLAGS_GETTER", 
    "_RankedPresetsGetter__rankedController", 
    "getHangarAlertBlock"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_getters.RankedPresetsGetter.getHangarAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.RankedPresetsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_presets_getters.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.obsolete.hangar_presets_getters.RankedQuestFlagsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_SUPPORTED_FLAGS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter"
  ]
}

### gui.hangar_presets.obsolete.hangar_presets_getters.SpecBattlePresetsGetter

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

### gui.hangar_presets.obsolete.hangar_presets_getters.SpecBattlePresetsGetter._getQuestFlagsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.obsolete.hangar_presets_getters.SpecBattlePresetsGetter", 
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

### gui.hangar_presets.obsolete.hangar_presets_getters.ifComponentInPreset

- Kind: function
- Signature: (componentType=, defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "componentType", 
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 3, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_helpers.py", 
    "first_line": 20, 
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

- gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter._getQuestFlagsGetter (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getAmmoInjectViewAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getCarouselSettings (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getHangarControlsHelper (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getHangarHeaderBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getHangarWidgetAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter.getPreset (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter — INHERITS → gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.DefaultHangarControlsHelper — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.DefaultHangarControlsHelper.getEasyTankEquipSetupData (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.DefaultHangarControlsHelper — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter — INHERITS → gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.DefaultQuestFlagsGetter — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getAmmoInjectViewAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getAmmoSetupViewAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getCarouselSettings (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultAmmoInjectViewAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultAmmoSetupViewAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultCarouselSettings (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultHangarAlertBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultHangarControlsHelper (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultHangarHeaderBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultHangarWidgetAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getDefaultPreset (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getHangarAlertBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getHangarControlsHelper (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getHangarHeaderBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getHangarWidgetAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter.getPreset (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.EmptyPresetsGetter — INHERITS → gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.HANGAR_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isActive (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isEnabled (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.showSurvey (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — DECLARES_PROPERTY → gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController.surveyManager (Runtime property descriptor)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.IMapboxController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getAmmoInjectViewAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getAmmoSetupViewAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getCarouselSettings (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getHangarAlertBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getHangarControlsHelper (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getHangarHeaderBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getHangarWidgetAlias (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter.getPreset (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IPresetsGetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.MapboxPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.MapboxPresetsGetter.getHangarAlertBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.MapboxPresetsGetter — INHERITS → gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.MapboxQuestFlagsGetter — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.RandomHangarControlsHelper — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.RandomHangarControlsHelper.getEasyTankEquipSetupData (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.RandomHangarControlsHelper — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.RandomPresetsGetter — INHERITS → gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.RankedPresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.RankedPresetsGetter.getHangarAlertBlock (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.RankedPresetsGetter — INHERITS → gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.RankedQuestFlagsGetter — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters.SpecBattlePresetsGetter — DECLARES_METHOD → gui.hangar_presets.obsolete.hangar_presets_getters.SpecBattlePresetsGetter._getQuestFlagsGetter (Runtime class dictionary)
- gui.hangar_presets.obsolete.hangar_presets_getters.SpecBattlePresetsGetter — INHERITS → gui.hangar_presets.obsolete.hangar_presets_getters.DefaultPresetsGetter (Runtime class __bases__)
- gui.hangar_presets.obsolete.hangar_presets_getters — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.hangar_presets.obsolete.hangar_presets_getters — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:43Z | runtime_introspection | Read-only REPL inventory: 148 symbols and 150 relationships.

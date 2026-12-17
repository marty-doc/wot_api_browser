# gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item runtime API

- Module: gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:17Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "IMapboxController", 
    "MapboxModeSelectorItem", 
    "ModeSelectorCardTypes", 
    "ModeSelectorLegacyItem", 
    "ModeSelectorRewardID", 
    "PerformanceRiskEnum", 
    "R", 
    "backport", 
    "dependency", 
    "formatSeasonLeftTime", 
    "isLowPreset", 
    "setBattlePassState", 
    "showMapboxIntro", 
    "time_utils", 
    "typing"
  ]
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController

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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController", 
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

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_MapboxModeSelectorItem__fillViewModel", 
    "_MapboxModeSelectorItem__getCurrentSeasonDate", 
    "_MapboxModeSelectorItem__getDate", 
    "_MapboxModeSelectorItem__getNotActiveStatus", 
    "_MapboxModeSelectorItem__mapboxCtrl", 
    "_MapboxModeSelectorItem__onPrimeTimeStatusUpdate", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_isInfoIconVisible", 
    "_isNeedToHideCard", 
    "_onDisposing", 
    "_onInitializing", 
    "calendarTooltipText", 
    "handleClick", 
    "handleInfoPageClick", 
    "isSelectable"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__getCurrentSeasonDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__getDate

- Kind: method
- Signature: (self, date)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "date"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__getNotActiveStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__onPrimeTimeStatusUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._isInfoIconVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._isNeedToHideCard

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._onDisposing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem.calendarTooltipText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem.handleClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem.handleInfoPageClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorCardTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "DEFAULT", 
    "EPIC_BATTLE", 
    "FUN_RANDOM", 
    "MAPBOX", 
    "RANDOM", 
    "RANKED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorCardTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorCardTypes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_card_types.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem.modeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorRewardID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ATTACHMENT", 
    "BONES", 
    "BOUNTY_EQUIPMENT", 
    "CREDITS", 
    "CREW", 
    "EXPERIENCE", 
    "EXPERIMENTAL_EQUIPMENT", 
    "IMPROVED_EQUIPMENT", 
    "LOOT_BOXES", 
    "OTHER", 
    "PROGRESSION_STYLE", 
    "RANDOM", 
    "STYLE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.PerformanceRiskEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGHRISK", 
    "LOWRISK", 
    "MEDIUMRISK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.formatSeasonLeftTime

- Kind: function
- Signature: (currentSeason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "currentSeason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.isLowPreset

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/graphics.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.setBattlePassState

- Kind: function
- Signature: (itemVM)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemVM"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/__init__.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.showMapboxIntro

- Kind: function
- Signature: (closeCallback=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "closeCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2241, 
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

- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.showSurvey (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.surveyManager (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__fillViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__getCurrentSeasonDate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__getDate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__getNotActiveStatus (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__onPrimeTimeStatusUpdate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._isNeedToHideCard (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem.handleClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem.handleInfoPageClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem.calendarTooltipText (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorCardTypes — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorCardTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorCardTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorRewardID — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.PerformanceRiskEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:17Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 54 relationships.

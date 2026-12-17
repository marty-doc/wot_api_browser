# grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item runtime API

- Module: grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:27Z
- Symbols: 97
- Resources: 0

## Runtime symbols

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "DateTimeFormatsEnum", 
    "GrinchModeSelectorItem", 
    "GrinchModeSelectorRewardID", 
    "IGrinchController", 
    "IGrinchProgressionController", 
    "IPerformanceAnalyzer", 
    "ModeSelectorLegacyItem", 
    "ModeSelectorNormalCardModel", 
    "PERFORMANCE_MAP", 
    "PREBATTLE_ACTION_NAME", 
    "PerformanceGroup", 
    "PerformanceRiskEnum", 
    "PeriodType", 
    "R", 
    "SelectorBattleTypesUtils", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getRegionalDateTime", 
    "showGameBoardProgressionInfoView"
  ]
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.DateTimeFormatsEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DAYMONTHABBREVIATED", 
    "DAYMONTHABBREVIATEDTIME", 
    "DAYMONTHFULL", 
    "DAYMONTHFULLTIME", 
    "DAYMONTHNUMERIC", 
    "FULLDATE", 
    "FULLDATETIME", 
    "FULLTIME", 
    "SHORTDATE", 
    "SHORTDATETIME", 
    "SHORTTIME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDisabledTooltipText", 
    "_getIsDisabled", 
    "_grinchCtrl", 
    "_grinchProgressionCtrl", 
    "_isInfoIconVisible", 
    "_onInitializing", 
    "_performanceAnalyzer", 
    "_setMoreDescription", 
    "handleClick", 
    "handleInfoPageClick", 
    "isSelectable", 
    "isVisible", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._getDisabledTooltipText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/mode_selector/grinch_mode_selector_item.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/mode_selector/grinch_mode_selector_item.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._isInfoIconVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/mode_selector/grinch_mode_selector_item.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/mode_selector/grinch_mode_selector_item.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._setMoreDescription

- Kind: method
- Signature: (self, model, periodInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "periodInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/mode_selector/grinch_mode_selector_item.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.handleClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/mode_selector/grinch_mode_selector_item.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.handleInfoPageClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/mode_selector/grinch_mode_selector_item.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem"
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem"
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem"
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorRewardID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ATTACHMENT_3D", 
    "STYLE_2D", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.getSquadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.isEventPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.prbHintManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController"
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.selectMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "enoughForClaimReward", 
    "getChapterDates", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getNextChapter", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isEnabled", 
    "isStepClaimed", 
    "onDataUpdated", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "token"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.enoughForClaimReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getChapterDates

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getClaimableRewardsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getCurrentChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getCurrentSeasonChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getEndEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getFinalStepPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getGrinchVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getIsFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getMaxChapterStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getNextChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getPointsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getPreviousPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getStartEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getTimeTillSeasonStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getUserProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.isStepClaimed

- Kind: method
- Signature: (self, chapterId, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterId", 
      "stepId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.setClaimableRewardsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.setIsFirstEntry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.setPointsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.setPreviousPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IPerformanceAnalyzer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getPerformanceGroup"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IPerformanceAnalyzer.getPerformanceGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IPerformanceAnalyzer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupLimitMap", 
      "defaultGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "grinch/scripts/client/grinch/skeletons/performance_analyzer.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem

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

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem", 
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

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem", 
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

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem", 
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

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem", 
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

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem"
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem"
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem.modeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem"
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_initialize", 
    "getBattlePassState", 
    "getConditions", 
    "getDescription", 
    "getEventName", 
    "getExternalPath", 
    "getName", 
    "getPerformanceType", 
    "getRewardList", 
    "getRewardListType", 
    "getStatusActive", 
    "getStatusNotActive", 
    "getTimeLeft", 
    "getWidgetType", 
    "performance", 
    "setBattlePassState", 
    "setConditions", 
    "setDescription", 
    "setEventName", 
    "setExternalPath", 
    "setName", 
    "setRewardList", 
    "setStatusActive", 
    "setStatusNotActive", 
    "setTimeLeft", 
    "widget"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_card_model.ModeSelectorCardModel"
  ]
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getBattlePassState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getEventName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getExternalPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getPerformanceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getRewardList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getRewardListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getStatusActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getStatusNotActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getWidgetType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.performance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setBattlePassState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setConditions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setEventName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setExternalPath

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setRewardList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setStatusActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setStatusNotActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setTimeLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_normal_card_model.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.widget

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "GRINCH_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PerformanceGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK", 
    "VERY_HIGH_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PerformanceRiskEnum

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

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PeriodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.getRegionalDateTime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "timestamp", 
      "dateTimeFormat", 
      "isConvertedToLocal"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/formatters/date_time.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.showGameBoardProgressionInfoView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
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

- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.DateTimeFormatsEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._getDisabledTooltipText (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._getIsDisabled (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._onInitializing (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._setMoreDescription (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.handleClick (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.handleInfoPageClick (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem — DECLARES_PROPERTY → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.isSelectable (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem — DECLARES_PROPERTY → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.isVisible (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem — DECLARES_PROPERTY → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.viewModel (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorRewardID — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController — DECLARES_PROPERTY → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_PROPERTY → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_PROPERTY → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — DECLARES_PROPERTY → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.token (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IPerformanceAnalyzer — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IPerformanceAnalyzer.getPerformanceGroup (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IPerformanceAnalyzer — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getBattlePassState (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getConditions (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getDescription (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getEventName (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getExternalPath (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getName (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getPerformanceType (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getRewardList (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getRewardListType (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getStatusActive (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getStatusNotActive (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getTimeLeft (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getWidgetType (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setBattlePassState (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setConditions (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setDescription (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setEventName (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setExternalPath (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setName (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setRewardList (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setStatusActive (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setStatusNotActive (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_METHOD → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setTimeLeft (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_PROPERTY → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.performance (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — DECLARES_PROPERTY → grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.widget (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel — INHERITS → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_card_model.ModeSelectorCardModel (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PerformanceGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PerformanceRiskEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PeriodType — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item — IMPORTS → gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:27Z | runtime_introspection | Read-only REPL inventory: 97 symbols and 97 relationships.

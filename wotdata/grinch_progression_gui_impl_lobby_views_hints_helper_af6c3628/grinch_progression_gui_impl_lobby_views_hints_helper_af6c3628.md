# grinch_progression.gui.impl.lobby.views.hints_helper runtime API

- Module: grinch_progression.gui.impl.lobby.views.hints_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:16Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### grinch_progression.gui.impl.lobby.views.hints_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "HintState", 
    "HintsHelper", 
    "IGrinchController", 
    "IGrinchProgressionController", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "readCurrentHintState", 
    "readHintState", 
    "setCurrentHintState", 
    "setHintState"
  ]
}

### grinch_progression.gui.impl.lobby.views.hints_helper.HintState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BATTLE", 
    "COINS", 
    "FINISH", 
    "MISSIONS", 
    "MOVE", 
    "NONE", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_HintsHelper__gpController", 
    "_HintsHelper__setState", 
    "_grinchController", 
    "clear", 
    "hideHint", 
    "hintState", 
    "isHintVisible", 
    "updateState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper._HintsHelper__setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/hints_helper.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/hints_helper.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.hideHint

- Kind: method
- Signature: (self, hintId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hintId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/hints_helper.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.hintState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper"
}

### grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.isHintVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper"
}

### grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/hints_helper.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController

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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.getSquadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.isEventPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.prbHintManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController"
}

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.selectMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController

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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.enoughForClaimReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getChapterDates

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getClaimableRewardsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getCurrentChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getCurrentSeasonChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getEndEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getFinalStepPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getGrinchVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getIsFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getMaxChapterStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getNextChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getPointsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getPreviousPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getStartEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getTimeTillSeasonStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getUserProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.isStepClaimed

- Kind: method
- Signature: (self, chapterId, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.setClaimableRewardsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.setIsFirstEntry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.setPointsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.setPreviousPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController", 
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

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.hints_helper._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### grinch_progression.gui.impl.lobby.views.hints_helper.readCurrentHintState

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/account_settings.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.hints_helper.readHintState

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/account_settings.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.hints_helper.setCurrentHintState

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/account_settings.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.hints_helper.setHintState

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/account_settings.py", 
    "first_line": 46, 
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

- grinch_progression.gui.impl.lobby.views.hints_helper.HintState — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper._HintsHelper__setState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.clear (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.hideHint (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.updateState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.hintState (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.isHintVisible (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.getConfig (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.getEndDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.getStartDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.isAvailable (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.isEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.isFrozen (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.selectMode (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.hints_helper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch_progression.gui.impl.lobby.views.hints_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.hints_helper — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:16Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 50 relationships.

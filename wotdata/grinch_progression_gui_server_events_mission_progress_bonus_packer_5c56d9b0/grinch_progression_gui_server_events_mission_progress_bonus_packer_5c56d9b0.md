# grinch_progression.gui.server_events.mission_progress_bonus_packer runtime API

- Module: grinch_progression.gui.server_events.mission_progress_bonus_packer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:18Z
- Symbols: 62
- Resources: 0

## Runtime symbols

### grinch_progression.gui.server_events.mission_progress_bonus_packer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "GRINCH_MISSION_UNLOCK_TOKEN", 
    "GrinchTokenBonusUIPacker", 
    "IGrinchProgressionController", 
    "TOKEN_SIZES", 
    "TokenBonusUIPacker", 
    "absolute_import", 
    "backport", 
    "createTooltipData", 
    "dependency", 
    "getGrinchTokenDescription", 
    "getGrinchTokenImage", 
    "getGrinchTokenName", 
    "makeTooltip", 
    "typing"
  ]
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.GRINCH_MISSION_UNLOCK_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_GrinchTokenBonusUIPacker__getGrinchTooltip", 
    "_GrinchTokenBonusUIPacker__getStyleID", 
    "_GrinchTokenBonusUIPacker__gpController", 
    "_GrinchTokenBonusUIPacker__packGrinchToken", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getTooltipsPackers"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._GrinchTokenBonusUIPacker__getGrinchTooltip

- Kind: method
- Signature: (cls, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "complexToken", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/server_events/mission_progress_bonus_packer.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._GrinchTokenBonusUIPacker__getStyleID

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/server_events/mission_progress_bonus_packer.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._GrinchTokenBonusUIPacker__packGrinchToken

- Kind: method
- Signature: (cls, model, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "model", 
      "bonus", 
      "complexToken", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/server_events/mission_progress_bonus_packer.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/server_events/mission_progress_bonus_packer.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "complexToken"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/server_events/mission_progress_bonus_packer.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/server_events/mission_progress_bonus_packer.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController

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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.enoughForClaimReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getChapterDates

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getClaimableRewardsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getCurrentChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getCurrentSeasonChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getEndEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getFinalStepPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getGrinchVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getIsFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getMaxChapterStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getNextChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getPointsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getPreviousPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getStartEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getTimeTillSeasonStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getUserProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.isStepClaimed

- Kind: method
- Signature: (self, chapterId, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.setClaimableRewardsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.setIsFirstEntry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.setPointsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.setPreviousPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController", 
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

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TOKEN_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BIG", 
    "MEDIUM", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_BATTLE_BONUS_X5_TOKEN_SOURCE", 
    "_CREW_BONUS_X3_TOKEN_SOURCE", 
    "_GOLD_MISSION_TOKEN_SOURCE", 
    "_PM_POINTS_TOKEN_SOURCE", 
    "_RANKED_TOKEN_SOURCE", 
    "_TokenBonusUIPacker__getBonusFactorTooltip", 
    "_TokenBonusUIPacker__getComplexToolTip", 
    "_TokenBonusUIPacker__getExchangeRateTooltip", 
    "_TokenBonusUIPacker__getGoldMissionTooltip", 
    "_TokenBonusUIPacker__getPMPointsTooltip", 
    "_TokenBonusUIPacker__getRankedPointToolTip", 
    "_TokenBonusUIPacker__packBonusQuestToken", 
    "_TokenBonusUIPacker__packComplexToken", 
    "_TokenBonusUIPacker__packExchangeRateToken", 
    "_TokenBonusUIPacker__packGoldMissionToken", 
    "_TokenBonusUIPacker__packRankedToken", 
    "_eventsCache", 
    "_getContentId", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getToolTip", 
    "_getTooltipsPackers", 
    "_isTokenForTooltipValid", 
    "_pack", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Kind: method
- Signature: (cls, complexToken, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "complexToken"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Kind: method
- Signature: (cls, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "_", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Kind: method
- Signature: (cls, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "complexToken", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Kind: method
- Signature: (cls, model, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "model", 
      "bonus", 
      "complexToken", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Kind: method
- Signature: (cls, model, bonus, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "model", 
      "bonus", 
      "_", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "bonus"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "bonus"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "complexToken"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._isTokenForTooltipValid

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonusPacker", 
      "bonus"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tooltip", 
      "isSpecial", 
      "specialAlias", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.getGrinchTokenDescription

- Kind: function
- Signature: (iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "iconName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/utils.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.getGrinchTokenImage

- Kind: function
- Signature: (size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "size", 
      "iconName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/utils.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.getGrinchTokenName

- Kind: function
- Signature: (iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "iconName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/utils.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.server_events.mission_progress_bonus_packer.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "header", 
      "body", 
      "note", 
      "attention"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 135, 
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

- grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._GrinchTokenBonusUIPacker__getGrinchTooltip (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._GrinchTokenBonusUIPacker__getStyleID (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._GrinchTokenBonusUIPacker__packGrinchToken (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TOKEN_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._pack (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._packToken (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- grinch_progression.gui.server_events.mission_progress_bonus_packer — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- grinch_progression.gui.server_events.mission_progress_bonus_packer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.server_events.mission_progress_bonus_packer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:18Z | runtime_introspection | Read-only REPL inventory: 62 symbols and 58 relationships.

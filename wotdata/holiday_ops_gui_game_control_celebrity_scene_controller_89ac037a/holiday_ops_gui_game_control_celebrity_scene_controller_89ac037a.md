# holiday_ops.gui.game_control.celebrity_scene_controller runtime API

- Module: holiday_ops.gui.game_control.celebrity_scene_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:47Z
- Symbols: 174
- Resources: 0

## Runtime symbols

### holiday_ops.gui.game_control.celebrity_scene_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "CONFIG_NAME", 
    "CelebrityConsts", 
    "CelebrityQuestTokenParts", 
    "CelebritySceneController", 
    "Event", 
    "EventManager", 
    "HolidayOps", 
    "ICelebritySceneController", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getCelebrityMarathonQuests", 
    "getCelebrityQuestByFullID", 
    "getCelebrityQuestCount", 
    "getCelebrityTokens", 
    "getHolidayOpsSetting", 
    "iterAllTypeCelebrityActiveQuestsIDs", 
    "logging", 
    "typing"
  ]
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CONFIG_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CONFIG_NAME", 
    "QUEST_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "COMMANDER", 
    "DAY", 
    "DECAL", 
    "DIGIT_SEPARATOR", 
    "FULL_REWARD", 
    "FULL_SEAL", 
    "FULL_SEAL_TOKEN", 
    "INSCRIPTION", 
    "MARATHON_MASTERY_PREFIX", 
    "MARATHON_PREFIX", 
    "PREFIX", 
    "QUEST", 
    "QUEST_IDS", 
    "QUEST_TYPES", 
    "REROLL", 
    "REROLL_TOKEN", 
    "REWARD", 
    "REWARDS", 
    "SEAL", 
    "SEAL_TOKEN", 
    "SEPARATOR", 
    "STYLE", 
    "TYPE", 
    "_CelebrityQuestTokenParts__splitQuestID", 
    "getFullQuestIDSortKey", 
    "getFullQuestInfo", 
    "getFullQuestOrderInfo", 
    "getTypeFromFullQuestID", 
    "isBattleQuestID", 
    "isCelebrityFullQuestID", 
    "isDayQuestID", 
    "isRerollQuestsID", 
    "isRewardQuestID", 
    "makeQuestID", 
    "makeQuestIDFromDigits", 
    "makeQuestIDFromFullQuestID", 
    "makeQuestRerollToken", 
    "makeQuestRerollTokenByFullQuestID", 
    "makeRewardsQuestIDFromFullQuestID", 
    "makeRewardsQuestIDFromQuestID", 
    "makeUpcomingRewardsQuestID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "questID", 
      "partsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "3"
    ], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.getFullQuestIDSortKey

- Kind: method
- Signature: (cls, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.getFullQuestInfo

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.getFullQuestOrderInfo

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "fullQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.getTypeFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "fullQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isBattleQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isCelebrityFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "fullQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isDayQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isRerollQuestsID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isRewardQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestID

- Kind: method
- Signature: (cls, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestIDFromDigits

- Kind: method
- Signature: (cls, typeNum, questNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "typeNum", 
      "questNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "fullQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestRerollToken

- Kind: method
- Signature: (cls, questInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "fullQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "fullQuestID", 
      "fullReward"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID

- Kind: method
- Signature: (cls, questID, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "questID", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "dayNum", 
      "fullReward"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_CelebritySceneController__completedDayQuestsMask", 
    "_CelebritySceneController__completedQuestsCount", 
    "_CelebritySceneController__destroy", 
    "_CelebritySceneController__eventsCache", 
    "_CelebritySceneController__eventsManager", 
    "_CelebritySceneController__isInChallengeView", 
    "_CelebritySceneController__itemsCache", 
    "_CelebritySceneController__lobbyContext", 
    "_CelebritySceneController__marathonQuests", 
    "_CelebritySceneController__onServerSettingsChange", 
    "_CelebritySceneController__onSyncCompleted", 
    "_CelebritySceneController__quests", 
    "_CelebritySceneController__questsCount", 
    "_CelebritySceneController__subscribe", 
    "_CelebritySceneController__tokens", 
    "_CelebritySceneController__unsubscribe", 
    "_CelebritySceneController__updateQuests", 
    "completedDayQuestsMask", 
    "completedQuestsCount", 
    "fini", 
    "fullyCompletedDayQuestsMask", 
    "fullyCompletedQuestsCount", 
    "hasNewCompletedQuests", 
    "isCelebrityQuestsCompleted", 
    "isChallengeCompleted", 
    "isInChallengeView", 
    "marathonQuests", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onEnterChallenge", 
    "onExitChallenge", 
    "onLobbyInited", 
    "quests", 
    "questsCount", 
    "tokens"
  ], 
  "bases": [
    "holiday_ops.skeletons.game_control.ICelebritySceneController"
  ]
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/celebrity_scene_controller.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/celebrity_scene_controller.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__onSyncCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/celebrity_scene_controller.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/celebrity_scene_controller.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/celebrity_scene_controller.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__updateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/celebrity_scene_controller.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.completedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.completedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/celebrity_scene_controller.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.fullyCompletedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.fullyCompletedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.hasNewCompletedQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.isCelebrityQuestsCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.isChallengeCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.isInChallengeView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.marathonQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/celebrity_scene_controller.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/celebrity_scene_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onEnterChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/celebrity_scene_controller.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onExitChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/celebrity_scene_controller.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onLobbyInited

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/celebrity_scene_controller.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.quests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.questsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.tokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### holiday_ops.gui.game_control.celebrity_scene_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.celebrity_scene_controller.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.EventManager"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.HolidayOps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "completedDayQuestsMask", 
    "completedQuestsCount", 
    "fullyCompletedDayQuestsMask", 
    "fullyCompletedQuestsCount", 
    "hasNewCompletedQuests", 
    "isChallengeCompleted", 
    "isInChallengeView", 
    "marathonQuests", 
    "onEnterChallenge", 
    "onExitChallenge", 
    "onQuestsUpdated", 
    "quests", 
    "questsCount", 
    "tokens"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.completedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.completedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.fullyCompletedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.fullyCompletedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.hasNewCompletedQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.isChallengeCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.isInChallengeView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.marathonQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.onEnterChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.onExitChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.quests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.questsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.tokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller._logger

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

### holiday_ops.gui.game_control.celebrity_scene_controller.getCelebrityMarathonQuests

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

### holiday_ops.gui.game_control.celebrity_scene_controller.getCelebrityQuestByFullID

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

### holiday_ops.gui.game_control.celebrity_scene_controller.getCelebrityQuestCount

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

### holiday_ops.gui.game_control.celebrity_scene_controller.getCelebrityTokens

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

### holiday_ops.gui.game_control.celebrity_scene_controller.getHolidayOpsSetting

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settingName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/holiday_ops_helper.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.celebrity_scene_controller.iterAllTypeCelebrityActiveQuestsIDs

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

- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.getFullQuestInfo (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isBattleQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isDayQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isRerollQuestsID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isRewardQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__destroy (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__onServerSettingsChange (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__onSyncCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__subscribe (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__unsubscribe (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__updateQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.isCelebrityQuestsCompleted (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController — INHERITS → holiday_ops.skeletons.game_control.ICelebritySceneController (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.EventManager — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.EventManager.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.EventManager — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.EventManager.register (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.EventManager — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.EventManager.hasAnyListener (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.Event — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.Event.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.HolidayOps — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.init (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.start (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.update (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — DECLARES_PROPERTY → holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.gui.game_control.celebrity_scene_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.game_control.celebrity_scene_controller — IMPORTS → logging (Runtime module namespace reference)
- holiday_ops.gui.game_control.celebrity_scene_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:47Z | runtime_introspection | Read-only REPL inventory: 174 symbols and 169 relationships.

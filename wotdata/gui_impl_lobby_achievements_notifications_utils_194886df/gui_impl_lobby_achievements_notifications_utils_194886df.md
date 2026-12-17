# gui.impl.lobby.achievements.notifications_utils runtime API

- Module: gui.impl.lobby.achievements.notifications_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:17Z
- Symbols: 122
- Resources: 0

## Runtime symbols

### gui.impl.lobby.achievements.notifications_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ABCMeta", 
    "AchievementsLayoutStates", 
    "FLAG_STATUS", 
    "IAchievements20Controller", 
    "IItemsCache", 
    "ILobbyContext", 
    "NotificationsRuleProcessor", 
    "WTRStageChecker", 
    "_NotificationAchievementEditingEnabled", 
    "_NotificationChangeRank", 
    "_NotificationNewMedal", 
    "_NotificationNewSummaryPage", 
    "_NotificationRatingEnabled", 
    "_NotificationRule", 
    "_logger", 
    "abstractmethod", 
    "buildRules", 
    "dependency", 
    "getNormalizedValue", 
    "getStagesOfWTR", 
    "isEditingEnabled", 
    "isLayoutEnabled", 
    "isSummaryEnabled", 
    "isWTREnabled", 
    "logging", 
    "weakref"
  ]
}

### gui.impl.lobby.achievements.notifications_utils.ABCMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_invalidation_counter", 
    "_dump_registry", 
    "register"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

### gui.impl.lobby.achievements.notifications_utils.ABCMeta._dump_registry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ABCMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "file"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/abc.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.ABCMeta.register

- Kind: method
- Signature: (cls, subclass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ABCMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subclass"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/abc.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.AchievementsLayoutStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AUTO", 
    "MANUAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.achievements.notifications_utils.FLAG_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "SET", 
    "UNSET", 
    "VISITED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "getAchievementEditingEnabledStatus", 
    "getAchievementsTabCounter", 
    "getFirstEntryStatus", 
    "getInitialBattleCount", 
    "getMaxWtrPoints", 
    "getMedalAddedStatus", 
    "getMedalCountInfo", 
    "getPrevAchievementsList", 
    "getRatingCalculatedStatus", 
    "getRatingChangedStatus", 
    "getWtrPrevPoints", 
    "getWtrPrevPointsNotification", 
    "getWtrPrevRank", 
    "getWtrPrevSubRank", 
    "onRankDecrease", 
    "onRankIncrease", 
    "onSummaryPageVisited", 
    "onUpdate", 
    "setAchievementEditingEnabledStatus", 
    "setFirstEntryStatus", 
    "setInitialBattleCount", 
    "setMaxWtrPoints", 
    "setMedalAddedStatus", 
    "setMedalCountInfo", 
    "setPrevAchievementsList", 
    "setRatingCalculatedStatus", 
    "setRatingChangedStatus", 
    "setWtrPrevPoints", 
    "setWtrPrevPointsNotification", 
    "setWtrPrevRank", 
    "setWtrPrevSubRank", 
    "showEditAvailable", 
    "showNewSummaryEnabled", 
    "showRankedComplete", 
    "showRatingChanged", 
    "showRatingUpgrade"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getAchievementEditingEnabledStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getAchievementsTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getFirstEntryStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getInitialBattleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getMaxWtrPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getMedalAddedStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getMedalCountInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getPrevAchievementsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getRatingCalculatedStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getRatingChangedStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getWtrPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getWtrPrevPointsNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getWtrPrevRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getWtrPrevSubRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.onSummaryPageVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setAchievementEditingEnabledStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setFirstEntryStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setInitialBattleCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setMaxWtrPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setMedalAddedStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setMedalCountInfo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setPrevAchievementsList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setRatingCalculatedStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setRatingChangedStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setWtrPrevPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setWtrPrevPointsNotification

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4752, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setWtrPrevRank

- Kind: method
- Signature: (self, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setWtrPrevSubRank

- Kind: method
- Signature: (self, subRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subRank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showEditAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showNewSummaryEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showRankedComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showRatingChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showRatingUpgrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.IItemsCache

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

### gui.impl.lobby.achievements.notifications_utils.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IItemsCache"
}

### gui.impl.lobby.achievements.notifications_utils.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IItemsCache", 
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

### gui.impl.lobby.achievements.notifications_utils.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IItemsCache", 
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

### gui.impl.lobby.achievements.notifications_utils.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IItemsCache"
}

### gui.impl.lobby.achievements.notifications_utils.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IItemsCache", 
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

### gui.impl.lobby.achievements.notifications_utils.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IItemsCache", 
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

### gui.impl.lobby.achievements.notifications_utils.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.IItemsCache"
}

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext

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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext"
}

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.ILobbyContext", 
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

### gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fini", 
    "process", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor.process

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.WTRStageChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_flatStages", 
    "_stagesRatingsCache", 
    "getStage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.achievements.notifications_utils.WTRStageChecker.getStage

- Kind: method
- Signature: (self, wtr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils.WTRStageChecker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wtr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/WTRStageChecker.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "do", 
    "prereq", 
    "req"
  ], 
  "bases": [
    "gui.impl.lobby.achievements.notifications_utils._NotificationRule"
  ]
}

### gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled.do

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled.prereq

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled.req

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "do", 
    "prereq", 
    "req"
  ], 
  "bases": [
    "gui.impl.lobby.achievements.notifications_utils._NotificationRule"
  ]
}

### gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank.do

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank.prereq

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank.req

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "do", 
    "prereq", 
    "req"
  ], 
  "bases": [
    "gui.impl.lobby.achievements.notifications_utils._NotificationRule"
  ]
}

### gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal.do

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal.prereq

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal.req

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "do", 
    "prereq", 
    "req"
  ], 
  "bases": [
    "gui.impl.lobby.achievements.notifications_utils._NotificationRule"
  ]
}

### gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage.do

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage.prereq

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage.req

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "do", 
    "prereq", 
    "req"
  ], 
  "bases": [
    "gui.impl.lobby.achievements.notifications_utils._NotificationRule"
  ]
}

### gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled.do

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled.prereq

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled.req

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._NotificationRule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache", 
    "_lobbyContext", 
    "do", 
    "prereq", 
    "req"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.achievements.notifications_utils._NotificationRule.do

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationRule", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._NotificationRule.prereq

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationRule", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._NotificationRule.req

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.notifications_utils._NotificationRule", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.achievements.notifications_utils.abstractmethod

- Kind: function
- Signature: (funcobj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "funcobj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/abc.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.buildRules

- Kind: function
- Signature: (ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctrl"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/notifications_utils.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.getNormalizedValue

- Kind: function
- Signature: (targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.achievements.notifications_utils.getStagesOfWTR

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

### gui.impl.lobby.achievements.notifications_utils.isEditingEnabled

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

### gui.impl.lobby.achievements.notifications_utils.isLayoutEnabled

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

### gui.impl.lobby.achievements.notifications_utils.isSummaryEnabled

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

### gui.impl.lobby.achievements.notifications_utils.isWTREnabled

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

- gui.impl.lobby.achievements.notifications_utils.ABCMeta — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ABCMeta._dump_registry (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ABCMeta — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ABCMeta.register (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ABCMeta — INHERITS → __builtin__.type (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils.AchievementsLayoutStates — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils.FLAG_STATUS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getAchievementEditingEnabledStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getAchievementsTabCounter (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getFirstEntryStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getInitialBattleCount (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getMaxWtrPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getMedalAddedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getMedalCountInfo (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getPrevAchievementsList (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getRatingCalculatedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getRatingChangedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getWtrPrevPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getWtrPrevPointsNotification (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getWtrPrevRank (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.getWtrPrevSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.onSummaryPageVisited (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setAchievementEditingEnabledStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setFirstEntryStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setInitialBattleCount (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setMaxWtrPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setMedalAddedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setMedalCountInfo (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setPrevAchievementsList (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setRatingCalculatedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setRatingChangedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setWtrPrevPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setWtrPrevPointsNotification (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setWtrPrevRank (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.setWtrPrevSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showEditAvailable (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showNewSummaryEnabled (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showRankedComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showRatingChanged (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller.showRatingUpgrade (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IAchievements20Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils.IItemsCache — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IItemsCache — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IItemsCache — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IItemsCache — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.achievements.notifications_utils.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.achievements.notifications_utils.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.achievements.notifications_utils.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.achievements.notifications_utils.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.achievements.notifications_utils.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.achievements.notifications_utils.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.achievements.notifications_utils.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.achievements.notifications_utils.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor.fini (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor.process (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor.start (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor.stop (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.NotificationsRuleProcessor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils.WTRStageChecker — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils.WTRStageChecker.getStage (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils.WTRStageChecker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled.do (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled.prereq (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled.req (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationAchievementEditingEnabled — INHERITS → gui.impl.lobby.achievements.notifications_utils._NotificationRule (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank.do (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank.prereq (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank.req (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationChangeRank — INHERITS → gui.impl.lobby.achievements.notifications_utils._NotificationRule (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal.do (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal.prereq (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal.req (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationNewMedal — INHERITS → gui.impl.lobby.achievements.notifications_utils._NotificationRule (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage.do (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage.prereq (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage.req (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationNewSummaryPage — INHERITS → gui.impl.lobby.achievements.notifications_utils._NotificationRule (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled.do (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled.prereq (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled.req (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationRatingEnabled — INHERITS → gui.impl.lobby.achievements.notifications_utils._NotificationRule (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils._NotificationRule — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils._NotificationRule.do (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationRule — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils._NotificationRule.prereq (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationRule — DECLARES_METHOD → gui.impl.lobby.achievements.notifications_utils._NotificationRule.req (Runtime class dictionary)
- gui.impl.lobby.achievements.notifications_utils._NotificationRule — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.notifications_utils — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.achievements.notifications_utils — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.achievements.notifications_utils — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.achievements.notifications_utils — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:17Z | runtime_introspection | Read-only REPL inventory: 122 symbols and 116 relationships.

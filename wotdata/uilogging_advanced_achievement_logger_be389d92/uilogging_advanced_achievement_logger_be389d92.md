# uilogging.advanced_achievement.logger runtime API

- Module: uilogging.advanced_achievement.logger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:53Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### uilogging.advanced_achievement.logger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AdvancedAchievementActions", 
    "AdvancedAchievementEarningLogger", 
    "AdvancedAchievementInfoKeys", 
    "AdvancedAchievementKeys", 
    "AdvancedAchievementLogger", 
    "AdvancedAchievementMetricsLoger", 
    "AdvancedAchievementRewardLogger", 
    "AdvancedAchievementStates", 
    "AdvancedAchievementSubcategory", 
    "AdvancedAchievementViewKey", 
    "FEATURE", 
    "IAchievementsController", 
    "MetricsLogger", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "dependency", 
    "getAchievementByID", 
    "noexcept"
  ]
}

### uilogging.advanced_achievement.logger.AdvancedAchievementActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLICK", 
    "DISPLAY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "logNotificationClick", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger"
  ]
}

### uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger.logNotificationClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger.onViewOpen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "parentScreen", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/advanced_achievement/logger.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.AdvancedAchievementInfoKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ANOTHER_PLAYER", 
    "MULTIPLE", 
    "PLAYER", 
    "SINGLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.advanced_achievement.logger.AdvancedAchievementKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ACHIEVEMENT_CARD", 
    "ANOTHER_PLAYER", 
    "EARNING_NOTIFICATION", 
    "SUBCATEGORY", 
    "UPCOMING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.advanced_achievement.logger.AdvancedAchievementLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_AdvancedAchievementLogger__SUBCATEGORY", 
    "_AdvancedAchievementLogger__achievementsController", 
    "_AdvancedAchievementLogger__getStateInfo", 
    "_parentViewKey", 
    "logCardClick", 
    "logCategoryClick", 
    "logClick", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger"
  ]
}

### uilogging.advanced_achievement.logger.AdvancedAchievementLogger._AdvancedAchievementLogger__getStateInfo

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/advanced_achievement/logger.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.AdvancedAchievementLogger.logCardClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.advanced_achievement.logger.AdvancedAchievementLogger.logCategoryClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.advanced_achievement.logger.AdvancedAchievementLogger.logClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementLogger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "parentScreen", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/advanced_achievement/logger.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.AdvancedAchievementLogger.onViewOpen

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "logClick", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger.logClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "parentScreen", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/advanced_achievement/logger.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger.onViewOpen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "parentScreen", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/advanced_achievement/logger.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.AdvancedAchievementRewardLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_parentViewKey", 
    "logRewardClick"
  ], 
  "bases": [
    "uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger"
  ]
}

### uilogging.advanced_achievement.logger.AdvancedAchievementRewardLogger.logRewardClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementRewardLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.advanced_achievement.logger.AdvancedAchievementStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMPLETED", 
    "IN_PROGRESS", 
    "NO_PROGRESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.advanced_achievement.logger.AdvancedAchievementSubcategory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CUSTOMIZATION", 
    "NATIONS", 
    "TROPHY", 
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

### uilogging.advanced_achievement.logger.AdvancedAchievementViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CATALOG", 
    "EARNING", 
    "HANGAR", 
    "NOTIFICATION_CENTER", 
    "PLAYER_COLLECTION", 
    "REWARD_SCREEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.advanced_achievement.logger.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.advanced_achievement.logger.IAchievementsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "getAchievementByID", 
    "getCurrentScore", 
    "getMainAdvancedAchievementsPageVisited", 
    "getPrevAchievementsScore", 
    "getPrevCategoryData", 
    "getPrevPlayerCollectionProgress", 
    "getPrevTrophy", 
    "getProgress", 
    "getSeenTrophiesAdvancedAchievements", 
    "getShowHint", 
    "getTotalAchievementsCount", 
    "getTotalScore", 
    "getTotalUnseenAdvancedAchievementsCount", 
    "getTrophiesAchievements", 
    "getTrophiesAchievementsScore", 
    "getUnseenAdvancedAchievements", 
    "getUnseenAdvancedAchievementsCount", 
    "getUnseenTrophiesAdvancedAchievementsCount", 
    "initUnseenAdvancedAchievements", 
    "onNewAchievementsEarned", 
    "onUnseenAchievementsUpdate", 
    "onUpdate", 
    "seeUnseenAdvancedAchievement", 
    "seeUnseenTrophiesAdvancedAchievement", 
    "setMainAdvancedAchievementsPageVisited", 
    "setPrevAchievementsScore", 
    "setPrevCategoryData", 
    "setPrevPlayerCollectionProgress", 
    "setPrevTrophy", 
    "setShowHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### uilogging.advanced_achievement.logger.IAchievementsController.getAchievementByID

- Kind: method
- Signature: (self, achievementID, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementID", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.getCurrentScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.getMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.getPrevAchievementsScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.getPrevCategoryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.getPrevPlayerCollectionProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.getPrevTrophy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.getProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.getSeenTrophiesAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.getShowHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.getTotalAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.getTotalScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.getTotalUnseenAdvancedAchievementsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.getTrophiesAchievements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.getTrophiesAchievementsScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.getUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.getUnseenAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "achievementID", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.initUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.seeUnseenAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "achievementID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.seeUnseenTrophiesAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "achievementID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.setMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.setPrevAchievementsScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.setPrevCategoryData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.setPrevPlayerCollectionProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.setPrevTrophy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.IAchievementsController.setShowHint

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.MetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### uilogging.advanced_achievement.logger.MetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.MetricsLogger", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel", 
      "timeLimit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20", 
      "0.0"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### uilogging.advanced_achievement.logger.getAchievementByID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "achievementID", 
      "achievementCategory", 
      "dossierDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/advanced_achievements_client/getters.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.advanced_achievement.logger.noexcept

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 51, 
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

- uilogging.advanced_achievement.logger.AdvancedAchievementActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger — DECLARES_METHOD → uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger.logNotificationClick (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger — DECLARES_METHOD → uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger.onViewOpen (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger — INHERITS → uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementInfoKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementLogger — DECLARES_METHOD → uilogging.advanced_achievement.logger.AdvancedAchievementLogger._AdvancedAchievementLogger__getStateInfo (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementLogger — DECLARES_METHOD → uilogging.advanced_achievement.logger.AdvancedAchievementLogger.logCardClick (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementLogger — DECLARES_METHOD → uilogging.advanced_achievement.logger.AdvancedAchievementLogger.logCategoryClick (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementLogger — DECLARES_METHOD → uilogging.advanced_achievement.logger.AdvancedAchievementLogger.logClick (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementLogger — DECLARES_METHOD → uilogging.advanced_achievement.logger.AdvancedAchievementLogger.onViewOpen (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementLogger — INHERITS → uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger — DECLARES_METHOD → uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger.logClick (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger — DECLARES_METHOD → uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger.onViewOpen (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementRewardLogger — DECLARES_METHOD → uilogging.advanced_achievement.logger.AdvancedAchievementRewardLogger.logRewardClick (Runtime class dictionary)
- uilogging.advanced_achievement.logger.AdvancedAchievementRewardLogger — INHERITS → uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementStates — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementSubcategory — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logger.AdvancedAchievementViewKey — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.getAchievementByID (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.getCurrentScore (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.getMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.getPrevAchievementsScore (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.getPrevCategoryData (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.getPrevPlayerCollectionProgress (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.getPrevTrophy (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.getProgress (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.getSeenTrophiesAdvancedAchievements (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.getShowHint (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.getTotalAchievementsCount (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.getTotalScore (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.getTotalUnseenAdvancedAchievementsCount (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.getTrophiesAchievements (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.getTrophiesAchievementsScore (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.getUnseenAdvancedAchievements (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.getUnseenAdvancedAchievementsCount (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.initUnseenAdvancedAchievements (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.seeUnseenAdvancedAchievement (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.seeUnseenTrophiesAdvancedAchievement (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.setMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.setPrevAchievementsScore (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.setPrevCategoryData (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.setPrevPlayerCollectionProgress (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.setPrevTrophy (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — DECLARES_METHOD → uilogging.advanced_achievement.logger.IAchievementsController.setShowHint (Runtime class dictionary)
- uilogging.advanced_achievement.logger.IAchievementsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- uilogging.advanced_achievement.logger.MetricsLogger — DECLARES_METHOD → uilogging.advanced_achievement.logger.MetricsLogger.log (Runtime class dictionary)
- uilogging.advanced_achievement.logger.MetricsLogger — DECLARES_METHOD → uilogging.advanced_achievement.logger.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.advanced_achievement.logger.MetricsLogger — DECLARES_METHOD → uilogging.advanced_achievement.logger.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.advanced_achievement.logger.MetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.advanced_achievement.logger — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:53Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 53 relationships.

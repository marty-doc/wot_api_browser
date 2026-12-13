# uilogging.advanced_achievement.logger runtime API

- Module: uilogging.advanced_achievement.logger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:06Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### uilogging.advanced_achievement.logger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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
  "attribute_count": 13, 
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
  "attribute_count": 6, 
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
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger"
}

### uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger.onViewOpen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementEarningLogger"
}

### uilogging.advanced_achievement.logger.AdvancedAchievementInfoKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "attribute_count": 16, 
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
  "attribute_count": 12, 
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
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementLogger"
}

### uilogging.advanced_achievement.logger.AdvancedAchievementLogger.logCardClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementLogger"
}

### uilogging.advanced_achievement.logger.AdvancedAchievementLogger.logCategoryClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementLogger"
}

### uilogging.advanced_achievement.logger.AdvancedAchievementLogger.logClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementLogger"
}

### uilogging.advanced_achievement.logger.AdvancedAchievementLogger.onViewOpen

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementLogger"
}

### uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger"
}

### uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger.onViewOpen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger"
}

### uilogging.advanced_achievement.logger.AdvancedAchievementRewardLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "uilogging.advanced_achievement.logger.AdvancedAchievementRewardLogger"
}

### uilogging.advanced_achievement.logger.AdvancedAchievementStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "attribute_count": 15, 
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
  "attribute_count": 17, 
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
  "attribute_count": 32, 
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
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.getCurrentScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.getMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.getPrevAchievementsScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.getPrevCategoryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.getPrevPlayerCollectionProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.getPrevTrophy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.getProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.getSeenTrophiesAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.getShowHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.getTotalAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.getTotalScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.getTotalUnseenAdvancedAchievementsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.getTrophiesAchievements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.getTrophiesAchievementsScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.getUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.getUnseenAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.initUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.seeUnseenAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.seeUnseenTrophiesAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.setMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.setPrevAchievementsScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.setPrevCategoryData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.setPrevPlayerCollectionProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.setPrevTrophy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.IAchievementsController.setShowHint

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.IAchievementsController"
}

### uilogging.advanced_achievement.logger.MetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "uilogging.advanced_achievement.logger.MetricsLogger"
}

### uilogging.advanced_achievement.logger.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.MetricsLogger"
}

### uilogging.advanced_achievement.logger.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.advanced_achievement.logger.MetricsLogger"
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
  "callable": true
}

### uilogging.advanced_achievement.logger.noexcept

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:37:06Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 53 relationships.

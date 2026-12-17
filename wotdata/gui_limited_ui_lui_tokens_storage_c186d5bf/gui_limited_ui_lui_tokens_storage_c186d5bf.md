# gui.limited_ui.lui_tokens_storage runtime API

- Module: gui.limited_ui.lui_tokens_storage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:25Z
- Symbols: 358
- Resources: 0

## Runtime symbols

### gui.limited_ui.lui_tokens_storage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "BATTLE_MODE_VEHICLE_TAGS", 
    "CACHE_SYNC_REASON", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "IAchievementsController", 
    "IBattleMattersController", 
    "IBattlePassController", 
    "IEventsCache", 
    "IGoodiesCache", 
    "IItemsCache", 
    "LimitedUICondition", 
    "LimitedUITokenInfo", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "PM_BRANCH", 
    "REQ_CRITERIA", 
    "_AdvancedAchievementsCount", 
    "_BattleCountCondition", 
    "_BattleMattersCompletedQuests", 
    "_BattlePassPoints", 
    "_BluePrintsAvailability", 
    "_DailyMissionsCompletedCount", 
    "_MinNonPremiumVehicleLevel", 
    "_MinUnlockedVehicleLevel", 
    "_MinVehicleLevel", 
    "_PermanentFalse", 
    "_PermanentTrue", 
    "_PersonalMissionsActive", 
    "_PersonalReservesAvailability", 
    "_REGISTER_TOKENS", 
    "_VEHICLE_LEVEL_TOKENS", 
    "_VehicleCondition", 
    "_VehicleInventoryCondition", 
    "_VehicleInventoryUpdater", 
    "_WereRealMoneyExpenses", 
    "chain", 
    "collectLimitedUITokens", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_playerEvents", 
    "getTokensInfo", 
    "getTypeOfCompactDescr", 
    "itervalues", 
    "namedtuple", 
    "registerLimitedUITokens", 
    "typing"
  ]
}

### gui.limited_ui.lui_tokens_storage.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_tokens_storage.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.limited_ui.lui_tokens_storage.IAchievementsController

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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getAchievementByID

- Kind: method
- Signature: (self, achievementID, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getCurrentScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getPrevAchievementsScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getPrevCategoryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getPrevPlayerCollectionProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getPrevTrophy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getSeenTrophiesAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getShowHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getTotalAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getTotalScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getTotalUnseenAdvancedAchievementsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getTrophiesAchievements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getTrophiesAchievementsScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getUnseenAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.initUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.seeUnseenAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.seeUnseenTrophiesAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.setMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.setPrevAchievementsScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.setPrevCategoryData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.setPrevPlayerCollectionProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.setPrevTrophy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IAchievementsController.setShowHint

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IAchievementsController", 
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

### gui.limited_ui.lui_tokens_storage.IBattleMattersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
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
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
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
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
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
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController"
}

### gui.limited_ui.lui_tokens_storage.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattleMattersController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questsData", 
      "clientCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 112, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc", 
      "needPlacesWithoutPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "29", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "level", 
      "awardType", 
      "needSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "awardType", 
      "chapterId", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterId", 
      "awardType", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanGroupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isWaiting"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IEventsCache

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

### gui.limited_ui.lui_tokens_storage.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

### gui.limited_ui.lui_tokens_storage.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

### gui.limited_ui.lui_tokens_storage.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

### gui.limited_ui.lui_tokens_storage.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

### gui.limited_ui.lui_tokens_storage.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache", 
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

### gui.limited_ui.lui_tokens_storage.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.IEventsCache"
}

### gui.limited_ui.lui_tokens_storage.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "demountKitID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "discoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mentoringLicenseID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recertificationFormID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.IItemsCache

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

### gui.limited_ui.lui_tokens_storage.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.IItemsCache"
}

### gui.limited_ui.lui_tokens_storage.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IItemsCache", 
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

### gui.limited_ui.lui_tokens_storage.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IItemsCache", 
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

### gui.limited_ui.lui_tokens_storage.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.IItemsCache"
}

### gui.limited_ui.lui_tokens_storage.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IItemsCache", 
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

### gui.limited_ui.lui_tokens_storage.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.IItemsCache", 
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

### gui.limited_ui.lui_tokens_storage.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.IItemsCache"
}

### gui.limited_ui.lui_tokens_storage.LimitedUICondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_LimitedUICondition__isActive", 
    "_LimitedUICondition__subscribe", 
    "_LimitedUICondition__tokenID", 
    "_LimitedUICondition__unsubscribe", 
    "_LimitedUICondition__value", 
    "_clear", 
    "_getCallbacks", 
    "_getEvents", 
    "_getValue", 
    "_update", 
    "activate", 
    "deactivate", 
    "finalize", 
    "initialize", 
    "onConditionValueUpdated", 
    "tokenID", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_tokens_storage.LimitedUICondition._LimitedUICondition__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.LimitedUICondition._LimitedUICondition__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.LimitedUICondition._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.LimitedUICondition._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.LimitedUICondition._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.LimitedUICondition._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.LimitedUICondition._update

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.limited_ui.lui_tokens_storage.LimitedUICondition.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.LimitedUICondition.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.LimitedUICondition.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.LimitedUICondition.initialize

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.LimitedUICondition.tokenID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
}

### gui.limited_ui.lui_tokens_storage.LimitedUICondition.value

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUICondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

LimitedUITokenInfo(tokenID, clazz, args)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "clazz", 
    "tokenID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new LimitedUITokenInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new LimitedUITokenInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo.args

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo"
}

### gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo.clazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo"
}

### gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo.tokenID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo"
}

### gui.limited_ui.lui_tokens_storage.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.limited_ui.lui_tokens_storage.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.limited_ui.lui_tokens_storage.PM_BRANCH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._AdvancedAchievementsCount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_AdvancedAchievementsCount__advAchmntCtrl", 
    "_getEvents", 
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

### gui.limited_ui.lui_tokens_storage._AdvancedAchievementsCount._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._AdvancedAchievementsCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._AdvancedAchievementsCount._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._AdvancedAchievementsCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._BattleCountCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BattleCountCondition__itemsCache", 
    "_BattleCountCondition__onSyncCompleted", 
    "_getEvents", 
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

### gui.limited_ui.lui_tokens_storage._BattleCountCondition._BattleCountCondition__onSyncCompleted

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._BattleCountCondition", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._BattleCountCondition._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._BattleCountCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._BattleCountCondition._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._BattleCountCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BattleMattersCompletedQuests__battleMattersController", 
    "_BattleMattersCompletedQuests__eventsCache", 
    "_getEvents", 
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

### gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._BattlePassPoints

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BattlePassPoints__battlePass", 
    "_getEvents", 
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

### gui.limited_ui.lui_tokens_storage._BattlePassPoints._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._BattlePassPoints", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._BattlePassPoints._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._BattlePassPoints", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._BluePrintsAvailability

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BluePrintsAvailability__itemsCache", 
    "_getCallbacks", 
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

### gui.limited_ui.lui_tokens_storage._BluePrintsAvailability._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._BluePrintsAvailability", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._BluePrintsAvailability._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._BluePrintsAvailability", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_DailyMissionsCompletedCount__eventsCache", 
    "_getEvents", 
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

### gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._MinNonPremiumVehicleLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_makeCriteria"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage._MinVehicleLevel"
  ]
}

### gui.limited_ui.lui_tokens_storage._MinNonPremiumVehicleLevel._makeCriteria

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._MinNonPremiumVehicleLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_MinUnlockedVehicleLevel__onUnlocksUpdate", 
    "_getCallbacks", 
    "_makeCriteria"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage._VehicleCondition"
  ]
}

### gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel._MinUnlockedVehicleLevel__onUnlocksUpdate

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlocks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel._makeCriteria

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._MinVehicleLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_makeCriteria"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition"
  ]
}

### gui.limited_ui.lui_tokens_storage._MinVehicleLevel._makeCriteria

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._MinVehicleLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._PermanentFalse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

### gui.limited_ui.lui_tokens_storage._PermanentFalse._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._PermanentFalse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._PermanentTrue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

### gui.limited_ui.lui_tokens_storage._PermanentTrue._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._PermanentTrue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._PersonalMissionsActive

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_PersonalMissionsActive__eventsCache", 
    "_getEvents", 
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

### gui.limited_ui.lui_tokens_storage._PersonalMissionsActive._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._PersonalMissionsActive", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._PersonalMissionsActive._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._PersonalMissionsActive", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_PersonalReservesAvailability__goodiesCache", 
    "_PersonalReservesAvailability__itemsCache", 
    "_getEvents", 
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

### gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._REGISTER_TOKENS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.tuple"
}

### gui.limited_ui.lui_tokens_storage._VEHICLE_LEVEL_TOKENS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.tuple"
}

### gui.limited_ui.lui_tokens_storage._VehicleCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_VehicleCondition__criteria", 
    "_VehicleCondition__itemsCache", 
    "_getValue", 
    "_makeCriteria", 
    "criteria", 
    "initialize"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

### gui.limited_ui.lui_tokens_storage._VehicleCondition._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleCondition._makeCriteria

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleCondition.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleCondition"
}

### gui.limited_ui.lui_tokens_storage._VehicleCondition.initialize

- Kind: method
- Signature: (self, level, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_VehicleInventoryCondition__vehicleUpdater", 
    "_clear", 
    "_getEvents", 
    "_getValue", 
    "activate", 
    "deactivate", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage._VehicleCondition"
  ]
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition.initialize

- Kind: method
- Signature: (self, level, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_VehicleInventoryUpdater__activate", 
    "_VehicleInventoryUpdater__clearCache", 
    "_VehicleInventoryUpdater__deactivate", 
    "_VehicleInventoryUpdater__itemsCache", 
    "_VehicleInventoryUpdater__update", 
    "_VehicleInventoryUpdater__updateActivity", 
    "_VehicleInventoryUpdater__updateCache", 
    "_instance", 
    "clear", 
    "getInstance", 
    "getValue", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater._VehicleInventoryUpdater__activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater._VehicleInventoryUpdater__clearCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater._VehicleInventoryUpdater__deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater._VehicleInventoryUpdater__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater._VehicleInventoryUpdater__updateActivity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater._VehicleInventoryUpdater__updateCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater.getInstance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater.getValue

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater.subscribe

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater.unsubscribe

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_WereRealMoneyExpenses__REAL_MONEY_EXPENSES_ENTITLEMENT", 
    "_WereRealMoneyExpenses__itemsCache", 
    "_WereRealMoneyExpenses__updateEntitlements", 
    "_getCallbacks", 
    "_getValue"
  ], 
  "bases": [
    "gui.limited_ui.lui_tokens_storage.LimitedUICondition"
  ]
}

### gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses._WereRealMoneyExpenses__updateEntitlements

- Kind: method
- Signature: (self, entitlements)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entitlements"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.limited_ui.lui_tokens_storage.collectLimitedUITokens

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
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.limited_ui.lui_tokens_storage.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.limited_ui.lui_tokens_storage.getTokensInfo

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/limited_ui/lui_tokens_storage.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.getTypeOfCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.limited_ui.lui_tokens_storage.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.limited_ui.lui_tokens_storage.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.limited_ui.lui_tokens_storage.registerLimitedUITokens

- Kind: function
- Signature: (tokensInfos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tokensInfos"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 791, 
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

- gui.limited_ui.lui_tokens_storage.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.getAchievementByID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.getCurrentScore (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.getMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.getPrevAchievementsScore (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.getPrevCategoryData (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.getPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.getPrevTrophy (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.getProgress (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.getSeenTrophiesAdvancedAchievements (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.getShowHint (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.getTotalAchievementsCount (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.getTotalScore (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.getTotalUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.getTrophiesAchievements (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.getTrophiesAchievementsScore (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.getUnseenAdvancedAchievements (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.getUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.initUnseenAdvancedAchievements (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.seeUnseenAdvancedAchievement (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.seeUnseenTrophiesAdvancedAchievement (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.setMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.setPrevAchievementsScore (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.setPrevCategoryData (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.setPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.setPrevTrophy (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IAchievementsController.setShowHint (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IAchievementsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.fini (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.init (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.isActive (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — DECLARES_PROPERTY → gui.limited_ui.lui_tokens_storage.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getState (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isActive (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isBought (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isPaused (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isVisible (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.clear (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.fini (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getActions (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getCompensation (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getGroups (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getItemAction (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getRentAction (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.init (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.start (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.stop (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IEventsCache.update (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_PROPERTY → gui.limited_ui.lui_tokens_storage.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_PROPERTY → gui.limited_ui.lui_tokens_storage.IEventsCache.isStarted (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_PROPERTY → gui.limited_ui.lui_tokens_storage.IEventsCache.prefetcher (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_PROPERTY → gui.limited_ui.lui_tokens_storage.IEventsCache.questsProgress (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.IEventsCache — DECLARES_PROPERTY → gui.limited_ui.lui_tokens_storage.IEventsCache.waitForSync (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IGoodiesCache.clear (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IGoodiesCache.fini (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IGoodiesCache.init (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.IItemsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IItemsCache.fini (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IItemsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IItemsCache.init (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IItemsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IItemsCache — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.IItemsCache.update (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.IItemsCache — DECLARES_PROPERTY → gui.limited_ui.lui_tokens_storage.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.IItemsCache — DECLARES_PROPERTY → gui.limited_ui.lui_tokens_storage.IItemsCache.items (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.IItemsCache — DECLARES_PROPERTY → gui.limited_ui.lui_tokens_storage.IItemsCache.waitForSync (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.LimitedUICondition._LimitedUICondition__subscribe (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.LimitedUICondition._LimitedUICondition__unsubscribe (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.LimitedUICondition._clear (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.LimitedUICondition._getCallbacks (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.LimitedUICondition._getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.LimitedUICondition._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.LimitedUICondition._update (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.LimitedUICondition.activate (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.LimitedUICondition.deactivate (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.LimitedUICondition.finalize (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.LimitedUICondition.initialize (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.LimitedUICondition.value (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition — DECLARES_PROPERTY → gui.limited_ui.lui_tokens_storage.LimitedUICondition.tokenID (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.LimitedUICondition — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo._asdict (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo._make (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo._replace (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo — DECLARES_PROPERTY → gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo.args (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo — DECLARES_PROPERTY → gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo.clazz (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo — DECLARES_PROPERTY → gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo.tokenID (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage.LimitedUITokenInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._AdvancedAchievementsCount — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._AdvancedAchievementsCount._getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._AdvancedAchievementsCount — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._AdvancedAchievementsCount._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._AdvancedAchievementsCount — INHERITS → gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._BattleCountCondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._BattleCountCondition._BattleCountCondition__onSyncCompleted (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._BattleCountCondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._BattleCountCondition._getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._BattleCountCondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._BattleCountCondition._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._BattleCountCondition — INHERITS → gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests._getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._BattleMattersCompletedQuests — INHERITS → gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._BattlePassPoints — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._BattlePassPoints._getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._BattlePassPoints — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._BattlePassPoints._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._BattlePassPoints — INHERITS → gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._BluePrintsAvailability — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._BluePrintsAvailability._getCallbacks (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._BluePrintsAvailability — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._BluePrintsAvailability._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._BluePrintsAvailability — INHERITS → gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount._getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._DailyMissionsCompletedCount — INHERITS → gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._MinNonPremiumVehicleLevel — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._MinNonPremiumVehicleLevel._makeCriteria (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._MinNonPremiumVehicleLevel — INHERITS → gui.limited_ui.lui_tokens_storage._MinVehicleLevel (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel._MinUnlockedVehicleLevel__onUnlocksUpdate (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel._getCallbacks (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel._makeCriteria (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._MinUnlockedVehicleLevel — INHERITS → gui.limited_ui.lui_tokens_storage._VehicleCondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._MinVehicleLevel — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._MinVehicleLevel._makeCriteria (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._MinVehicleLevel — INHERITS → gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._PermanentFalse — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._PermanentFalse._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._PermanentFalse — INHERITS → gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._PermanentTrue — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._PermanentTrue._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._PermanentTrue — INHERITS → gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._PersonalMissionsActive — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._PersonalMissionsActive._getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._PersonalMissionsActive — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._PersonalMissionsActive._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._PersonalMissionsActive — INHERITS → gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability._getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._PersonalReservesAvailability — INHERITS → gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._VehicleCondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleCondition._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleCondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleCondition._makeCriteria (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleCondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleCondition.initialize (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleCondition — DECLARES_PROPERTY → gui.limited_ui.lui_tokens_storage._VehicleCondition.criteria (Runtime property descriptor)
- gui.limited_ui.lui_tokens_storage._VehicleCondition — INHERITS → gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition._clear (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition._getEvents (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition.activate (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition.deactivate (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition.finalize (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition.initialize (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryCondition — INHERITS → gui.limited_ui.lui_tokens_storage._VehicleCondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater._VehicleInventoryUpdater__activate (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater._VehicleInventoryUpdater__clearCache (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater._VehicleInventoryUpdater__deactivate (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater._VehicleInventoryUpdater__update (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater._VehicleInventoryUpdater__updateActivity (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater._VehicleInventoryUpdater__updateCache (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater.clear (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater.getInstance (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater.getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater.subscribe (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater.unsubscribe (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._VehicleInventoryUpdater — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses._WereRealMoneyExpenses__updateEntitlements (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses._getCallbacks (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses — DECLARES_METHOD → gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses._getValue (Runtime class dictionary)
- gui.limited_ui.lui_tokens_storage._WereRealMoneyExpenses — INHERITS → gui.limited_ui.lui_tokens_storage.LimitedUICondition (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.limited_ui.lui_tokens_storage — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.limited_ui.lui_tokens_storage — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.limited_ui.lui_tokens_storage — IMPORTS → Event (Runtime module namespace reference)
- gui.limited_ui.lui_tokens_storage — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.limited_ui.lui_tokens_storage — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:25Z | runtime_introspection | Read-only REPL inventory: 358 symbols and 350 relationships.

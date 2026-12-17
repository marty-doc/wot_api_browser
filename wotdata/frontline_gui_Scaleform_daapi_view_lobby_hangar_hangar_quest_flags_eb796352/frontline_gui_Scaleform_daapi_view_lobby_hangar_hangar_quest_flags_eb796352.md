# frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags runtime API

- Module: frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:57Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseQuestFlagsGetter", 
    "BattleQuestsFlag", 
    "EpicQuestFlagsGetter", 
    "HANGAR_HEADER_QUESTS", 
    "IEpicBattleMetaGameController", 
    "ONE_DAY", 
    "QuestFlagTypes", 
    "R", 
    "TOOLTIPS_CONSTANTS", 
    "_EpicQuestsFlag", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getActiveQuestLabel", 
    "headerQuestFormatterVo", 
    "icons", 
    "registerQuestFlag", 
    "registerQuestFlags", 
    "time_utils", 
    "wrapQuestGroup"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ALL_QUEST_FLAGS", 
    "_BaseQuestFlagsGetter__getAllQuestFlags", 
    "_SUPPORTED_FLAGS", 
    "_isQuestFlagsVisible", 
    "getVO", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter._BaseQuestFlagsGetter__getAllQuestFlags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/quest_flags_getters.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter._isQuestFlagsVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/quest_flags_getters.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter.getVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/quest_flags_getters.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter.showQuestsInfo

- Kind: method
- Signature: (cls, questType, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "questType", 
      "questID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/quest_flags_getters.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_QUEST_TYPE", 
    "_getLabelAndFlagType", 
    "_getQuests", 
    "_limitedUIController", 
    "_questController", 
    "formatQuests", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag._getLabelAndFlagType

- Kind: method
- Signature: (cls, totalCount, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "totalCount", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/quest_flags.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag._getQuests

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/quest_flags.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag.formatQuests

- Kind: method
- Signature: (cls, vehicle, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/quest_flags.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag.showQuestsInfo

- Kind: method
- Signature: (cls, questType, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "questType", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/quest_flags.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.EpicQuestFlagsGetter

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

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.HANGAR_HEADER_QUESTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "HANGAR_QUEST_FLAG_LINKAGE", 
    "QUEST_GROUP_BATTLE_PASS", 
    "QUEST_GROUP_COMMON", 
    "QUEST_GROUP_EVENTS", 
    "QUEST_GROUP_MARATHON", 
    "QUEST_GROUP_PERSONAL", 
    "QUEST_GROUP_RANKED_DAILY", 
    "QUEST_TYPE_BATTLE_ROYALE", 
    "QUEST_TYPE_COMMON", 
    "QUEST_TYPE_EVENT", 
    "QUEST_TYPE_MAPBOX", 
    "QUEST_TYPE_MARATHON", 
    "QUEST_TYPE_PERSONAL_PM2", 
    "QUEST_TYPE_PERSONAL_REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "skillIDArray", 
      "vehicleCD", 
      "callback", 
      "classVehs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showDefaultTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.QuestFlagTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "EPIC", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.QuestFlagTypes", 
    "constants_utils.ConstInjector"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._EpicQuestsFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_EpicQuestsFlag__epicController", 
    "formatQuests"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._EpicQuestsFlag.formatQuests

- Kind: method
- Signature: (cls, vehicle, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._EpicQuestsFlag", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/hangar/hangar_quest_flags.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.getActiveQuestLabel

- Kind: function
- Signature: (total, completed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "total", 
      "completed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/flag_helpers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.headerQuestFormatterVo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 12, 
    "argument_names": [
      "enable", 
      "icon", 
      "label", 
      "questType", 
      "flag", 
      "flagDisabled", 
      "stateIcon", 
      "questID", 
      "isReward", 
      "tooltip", 
      "isTooltipSpecial", 
      "isTooltipWulf"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "False", 
      "", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/flag_helpers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.registerQuestFlag

- Kind: function
- Signature: (questFlagType, flagCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "questFlagType", 
      "flagCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.registerQuestFlags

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
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/hangar/hangar_quest_flags.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.wrapQuestGroup

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "groupID", 
      "icon", 
      "quests", 
      "isRightSide"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/flag_helpers.py", 
    "first_line": 55, 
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

- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter._BaseQuestFlagsGetter__getAllQuestFlags (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter._isQuestFlagsVisible (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter.getVO (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter.showQuestsInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BaseQuestFlagsGetter — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.IQuestFlagsGetter (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag._getLabelAndFlagType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag._getQuests (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag.formatQuests (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag.showQuestsInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.BattleQuestsFlag — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.EpicQuestFlagsGetter — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters.BaseQuestFlagsGetter (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.HANGAR_HEADER_QUESTS — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.QuestFlagTypes — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.QuestFlagTypes — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants.QuestFlagTypes (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._EpicQuestsFlag — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._EpicQuestsFlag.formatQuests (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags._EpicQuestsFlag — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags — IMPORTS → helpers.dependency (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.hangar.hangar_quest_flags — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:57Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 100 relationships.

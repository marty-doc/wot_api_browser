# frontline.gui.impl.lobby.tooltips.level_reserves_tooltip runtime API

- Module: frontline.gui.impl.lobby.tooltips.level_reserves_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:31Z
- Symbols: 113
- Resources: 0

## Runtime symbols

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IEpicBattleMetaGameController", 
    "LevelReservesTooltip", 
    "LevelReservesTooltipModel", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency"
  ]
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController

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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController", 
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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_LevelReservesTooltip__epicController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/tooltips/level_reserves_tooltip.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip"
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getHasOptionalReserves", 
    "getLevels", 
    "getLevelsType", 
    "setHasOptionalReserves", 
    "setLevels"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/tooltips/level_reserves_tooltip_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.getHasOptionalReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/tooltips/level_reserves_tooltip_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.getLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/tooltips/level_reserves_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.getLevelsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/tooltips/level_reserves_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.setHasOptionalReserves

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/tooltips/level_reserves_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.setLevels

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/tooltips/level_reserves_tooltip_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings"
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings"
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings"
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings"
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — DECLARES_PROPERTY → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.getHasOptionalReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.getLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.getLevelsType (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.setHasOptionalReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.setLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip — DECLARES_PROPERTY → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewFlags — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewFlags.getViewType (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings — DECLARES_METHOD → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.clear (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.flags (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.model (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.proxy (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:31Z | runtime_introspection | Read-only REPL inventory: 113 symbols and 116 relationships.

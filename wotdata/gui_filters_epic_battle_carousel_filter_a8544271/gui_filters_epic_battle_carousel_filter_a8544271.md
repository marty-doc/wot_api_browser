# gui.filters.epic_battle_carousel_filter runtime API

- Module: gui.filters.epic_battle_carousel_filter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:10Z
- Symbols: 94
- Resources: 0

## Runtime symbols

### gui.filters.epic_battle_carousel_filter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CarouselFilter", 
    "EPICBATTLE_CAROUSEL_FILTER_1", 
    "EPICBATTLE_CAROUSEL_FILTER_2", 
    "EPICBATTLE_CAROUSEL_FILTER_3", 
    "EPICBATTLE_CAROUSEL_FILTER_CLIENT_1", 
    "EPICBATTLE_CAROUSEL_FILTER_CLIENT_2", 
    "EpicBattleCarouselFilter", 
    "IEpicBattleMetaGameController", 
    "dependency"
  ]
}

### gui.filters.epic_battle_carousel_filter.CarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CarouselFilter__getCurrentVehicleClasses", 
    "_CarouselFilter__resetRoles", 
    "_getFromServerStorage", 
    "_saveToServer", 
    "_setCriteriaGroups", 
    "load", 
    "save", 
    "settingsCore", 
    "switch"
  ], 
  "bases": [
    "gui.filters.carousel_filter._CarouselFilter"
  ]
}

### gui.filters.epic_battle_carousel_filter.CarouselFilter._CarouselFilter__getCurrentVehicleClasses

- Kind: method
- Signature: (self, updateDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.CarouselFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updateDict"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.epic_battle_carousel_filter.CarouselFilter._CarouselFilter__resetRoles

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.CarouselFilter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.epic_battle_carousel_filter.CarouselFilter._getFromServerStorage

- Kind: method
- Signature: (self, defaultFilters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.CarouselFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultFilters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.epic_battle_carousel_filter.CarouselFilter._saveToServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.CarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.epic_battle_carousel_filter.CarouselFilter._setCriteriaGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.CarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.epic_battle_carousel_filter.CarouselFilter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.CarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.epic_battle_carousel_filter.CarouselFilter.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.CarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.epic_battle_carousel_filter.CarouselFilter.switch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.CarouselFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "save"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.filters.epic_battle_carousel_filter.EPICBATTLE_CAROUSEL_FILTER_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.epic_battle_carousel_filter.EPICBATTLE_CAROUSEL_FILTER_2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.epic_battle_carousel_filter.EPICBATTLE_CAROUSEL_FILTER_3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.epic_battle_carousel_filter.EPICBATTLE_CAROUSEL_FILTER_CLIENT_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.epic_battle_carousel_filter.EPICBATTLE_CAROUSEL_FILTER_CLIENT_2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.epic_battle_carousel_filter.EpicBattleCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_EpicBattleCarouselFilter__epicController"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController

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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController"
}

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

### gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.filters.epic_battle_carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.CarouselFilter._CarouselFilter__getCurrentVehicleClasses (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.CarouselFilter._CarouselFilter__resetRoles (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.CarouselFilter._getFromServerStorage (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.CarouselFilter._saveToServer (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.CarouselFilter._setCriteriaGroups (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.CarouselFilter.load (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.CarouselFilter.save (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.CarouselFilter.switch (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.CarouselFilter — INHERITS → gui.filters.carousel_filter._CarouselFilter (Runtime class __bases__)
- gui.filters.epic_battle_carousel_filter.EpicBattleCarouselFilter — INHERITS → gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_METHOD → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.filters.epic_battle_carousel_filter.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.filters.epic_battle_carousel_filter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:10Z | runtime_introspection | Read-only REPL inventory: 94 symbols and 90 relationships.

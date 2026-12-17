# gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel runtime API

- Module: gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:38Z
- Symbols: 126
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EpicBattleCarouselDataProvider", 
    "EpicBattleCarouselFilter", 
    "EpicBattleTankCarousel", 
    "IEpicBattleMetaGameController", 
    "TankCarousel", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_EpicBattleCarouselDataProvider__buildSeparatorItems", 
    "_EpicBattleCarouselDataProvider__epicController", 
    "_EpicBattleCarouselDataProvider__getLevelInfo", 
    "_EpicBattleCarouselDataProvider__isHintsShown", 
    "_buildVehicle", 
    "_buildVehicleItems", 
    "_getFrontIndices", 
    "_getSupplyIndices", 
    "_isSuitableForQueue", 
    "_vehicleComparisonKey", 
    "applyFilter", 
    "clear", 
    "collection", 
    "getCurrentVehiclesCount", 
    "getIndexToScroll", 
    "updateVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.carousel_data_provider.HangarCarouselDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider._EpicBattleCarouselDataProvider__buildSeparatorItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider._EpicBattleCarouselDataProvider__getLevelInfo

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider._EpicBattleCarouselDataProvider__isHintsShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider._buildVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider._buildVehicleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider._getFrontIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider._getSupplyIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider._isSuitableForQueue

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider._vehicleComparisonKey

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider.applyFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceApply"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider.getCurrentVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider.getIndexToScroll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider.updateVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehiclesCDs", 
      "filterCriteria", 
      "forceUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/carousel_data_provider.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselFilter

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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleTankCarousel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DISABLED_FILTERS", 
    "_EpicBattleTankCarousel__epicController", 
    "_getInitialFilterVO", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleTankCarousel._getInitialFilterVO

- Kind: method
- Signature: (self, contexts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleTankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contexts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/tank_carousel.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleTankCarousel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/epicBattle/tank_carousel.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController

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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_TankCarousel__onFittingUpdate", 
    "_TankCarousel__onInventoryUpdate", 
    "_TankCarousel__onServerSettingChanged", 
    "_TankCarousel__onViewLoaded", 
    "_dispose", 
    "_getFilters", 
    "_getFiltersPopoverAlias", 
    "_getFiltersVisible", 
    "_getInitialFilterVO", 
    "_onCarouselSettingsChange", 
    "_onServerSettingChanged", 
    "_populate", 
    "_updateDynamicFilters", 
    "buyRentPromotion", 
    "buySlot", 
    "buyTank", 
    "getCarouselAlias", 
    "hasCustomization", 
    "hasRoles", 
    "itemsCache", 
    "lobbyContext", 
    "restoreCtrl", 
    "restoreTank", 
    "selectTelecomRentalVehicle", 
    "setFilter", 
    "setRowCount", 
    "updateAvailability", 
    "updateParams", 
    "updateVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._TankCarousel__onFittingUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._TankCarousel__onInventoryUpdate

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._TankCarousel__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._TankCarousel__onViewLoaded

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._getFiltersPopoverAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._getFiltersVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._getInitialFilterVO

- Kind: method
- Signature: (self, contexts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contexts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._onCarouselSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._onServerSettingChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "skipVehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._updateDynamicFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.buyRentPromotion

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.buySlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.buyTank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.getCarouselAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.hasCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.hasRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.restoreTank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.selectTelecomRentalVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.setFilter

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.setRowCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.updateAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.updateParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.updateVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicles", 
      "filterCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 93, 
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

- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider._EpicBattleCarouselDataProvider__buildSeparatorItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider._EpicBattleCarouselDataProvider__getLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider._EpicBattleCarouselDataProvider__isHintsShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider._buildVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider._getFrontIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider._getSupplyIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider._isSuitableForQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider.getCurrentVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider.getIndexToScroll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider.updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselDataProvider — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.carousel_data_provider.HangarCarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleCarouselFilter — INHERITS → gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleTankCarousel._getInitialFilterVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleTankCarousel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.EpicBattleTankCarousel — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._TankCarousel__onFittingUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._TankCarousel__onInventoryUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._TankCarousel__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._TankCarousel__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._getFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._getFiltersPopoverAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._getFiltersVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._getInitialFilterVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._onCarouselSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel._updateDynamicFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.buyRentPromotion (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.buySlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.buyTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.getCarouselAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.hasCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.hasRoles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.restoreTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.selectTelecomRentalVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.setRowCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.updateAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.updateParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel.updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel.TankCarousel — INHERITS → gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.epicBattle.tank_carousel — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:38Z | runtime_introspection | Read-only REPL inventory: 126 symbols and 127 relationships.

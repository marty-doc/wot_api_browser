# gui.impl.lobby.mode_selector.items.epic_mode_selector_item runtime API

- Module: gui.impl.lobby.mode_selector.items.epic_mode_selector_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:16Z
- Symbols: 114
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BattlePassState", 
    "EpicModeSelectorItem", 
    "IEpicBattleMetaGameController", 
    "ModeSelectorCardTypes", 
    "ModeSelectorEpicModel", 
    "ModeSelectorLegacyItem", 
    "ModeSelectorRewardID", 
    "R", 
    "backport", 
    "dependency", 
    "isRomanNumberForbidden", 
    "setBattlePassState", 
    "showFrontlineInfoWindow", 
    "showHangar", 
    "time_formatters", 
    "time_utils", 
    "toRangeString", 
    "toRomanRangeString"
  ]
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.BattlePassState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "NEW", 
    "NONE", 
    "STATIC", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_EpicModeSelectorItem__epicController", 
    "_EpicModeSelectorItem__fillViewModel", 
    "_EpicModeSelectorItem__onEpicUpdate", 
    "_EpicModeSelectorItem__onEventEnded", 
    "_EpicModeSelectorItem__resetViewModel", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_isInfoIconVisible", 
    "_onDisposing", 
    "_onInitializing", 
    "handleClick", 
    "handleInfoPageClick", 
    "isSelectable", 
    "isVisible"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._EpicModeSelectorItem__fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._EpicModeSelectorItem__onEpicUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._EpicModeSelectorItem__onEventEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._EpicModeSelectorItem__resetViewModel

- Kind: method
- Signature: (vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._isInfoIconVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._onDisposing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem.handleClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem.handleInfoPageClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/epic_mode_selector_item.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController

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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController"
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorCardTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "DEFAULT", 
    "EPIC_BATTLE", 
    "FUN_RANDOM", 
    "MAPBOX", 
    "RANDOM", 
    "RANKED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorCardTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorCardTypes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_card_types.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getWidgetType", 
    "widget"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_normal_card_model.ModeSelectorNormalCardModel"
  ]
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_epic_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel.getWidgetType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_epic_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel.widget

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel"
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem.modeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorRewardID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ATTACHMENT", 
    "BONES", 
    "BOUNTY_EQUIPMENT", 
    "CREDITS", 
    "CREW", 
    "EXPERIENCE", 
    "EXPERIMENTAL_EQUIPMENT", 
    "IMPROVED_EQUIPMENT", 
    "LOOT_BOXES", 
    "OTHER", 
    "PROGRESSION_STYLE", 
    "RANDOM", 
    "STYLE", 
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

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.isRomanNumberForbidden

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.setBattlePassState

- Kind: function
- Signature: (itemVM)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemVM"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/__init__.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.showFrontlineInfoWindow

- Kind: function
- Signature: (autoscrollSection=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "autoscrollSection"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.showHangar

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
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.toRangeString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "sequence", 
      "step", 
      "itemDelimiter", 
      "rangeDelimiter"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "1", 
      ", ", 
      "-"
    ], 
    "filename": "scripts/client/gui/shared/formatters/ranges.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.epic_mode_selector_item.toRomanRangeString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "sequence", 
      "step", 
      "itemDelimiter", 
      "rangeDelimiter"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "1", 
      ", ", 
      "-"
    ], 
    "filename": "scripts/client/gui/shared/formatters/ranges.py", 
    "first_line": 13, 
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

- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.BattlePassState — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._EpicModeSelectorItem__fillViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._EpicModeSelectorItem__onEpicUpdate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._EpicModeSelectorItem__onEventEnded (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._EpicModeSelectorItem__resetViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem.handleClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem.handleInfoPageClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem.isVisible (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.EpicModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorCardTypes — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorCardTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorCardTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel.getWidgetType (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel.widget (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorEpicModel — INHERITS → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_normal_card_model.ModeSelectorNormalCardModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorLegacyItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item.ModeSelectorRewardID — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item — IMPORTS → gui.shared.formatters.time_formatters (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.epic_mode_selector_item — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:16Z | runtime_introspection | Read-only REPL inventory: 114 symbols and 112 relationships.

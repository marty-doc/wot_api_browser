# gui.impl.lobby.mode_selector.items runtime API

- Module: gui.impl.lobby.mode_selector.items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T23:00:26Z
- Symbols: 166
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mode_selector.items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountSettings", 
    "BATTLE_PASS_SEASON_ID", 
    "BattlePassState", 
    "IBattlePassController", 
    "MODE_SELECTOR_BATTLE_PASS_SHOWN", 
    "PREBATTLE_ACTION_NAME", 
    "_arenaBonusTypeByModeName", 
    "base_item", 
    "dependency", 
    "epic_mode_selector_item", 
    "items_constants", 
    "mapbox_mode_selector_item", 
    "random_mode_selector_item", 
    "ranked_mode_selector_item", 
    "resetBattlePassStateForItem", 
    "saveBattlePassStateForItem", 
    "saveBattlePassStateForItems", 
    "setBattlePassState", 
    "spec_mode_selector_item", 
    "strongholds_mode_selector_item", 
    "trainings_mode_selector_item", 
    "typing", 
    "winback_mode_selector_item"
  ]
}

### gui.impl.lobby.mode_selector.items.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.impl.lobby.mode_selector.items.AccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.AccountSettings"
}

### gui.impl.lobby.mode_selector.items.BATTLE_PASS_SEASON_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.mode_selector.items.BattlePassState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### gui.impl.lobby.mode_selector.items.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 114, 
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

### gui.impl.lobby.mode_selector.items.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.IBattlePassController"
}

### gui.impl.lobby.mode_selector.items.MODE_SELECTOR_BATTLE_PASS_SHOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.mode_selector.items.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.mode_selector.items.resetBattlePassStateForItem

- Kind: function
- Signature: (itemVM)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.mode_selector.items.saveBattlePassStateForItem

- Kind: function
- Signature: (modeSelectorItem, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.mode_selector.items.saveBattlePassStateForItems

- Kind: function
- Signature: (itemList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.mode_selector.items.setBattlePassState

- Kind: function
- Signature: (itemVM)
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

- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.BattlePassState — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items — IMPORTS → gui.impl.lobby.mode_selector.items.base_item (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items — IMPORTS → gui.impl.lobby.mode_selector.items.epic_mode_selector_item (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items — IMPORTS → gui.impl.lobby.mode_selector.items.items_constants (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items — IMPORTS → gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items — IMPORTS → gui.impl.lobby.mode_selector.items.random_mode_selector_item (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items — IMPORTS → gui.impl.lobby.mode_selector.items.ranked_mode_selector_item (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items — IMPORTS → gui.impl.lobby.mode_selector.items.spec_mode_selector_item (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items — IMPORTS → gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items — IMPORTS → gui.impl.lobby.mode_selector.items.trainings_mode_selector_item (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items — IMPORTS → gui.impl.lobby.mode_selector.items.winback_mode_selector_item (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:26Z | runtime_introspection | Read-only REPL inventory: 166 symbols and 170 relationships.

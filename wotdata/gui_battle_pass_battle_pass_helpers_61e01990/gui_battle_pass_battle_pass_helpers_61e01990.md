# gui.battle_pass.battle_pass_helpers runtime API

- Module: gui.battle_pass.battle_pass_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:30Z
- Symbols: 374
- Resources: 0

## Runtime symbols

### gui.battle_pass.battle_pass_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 118, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountSettings", 
    "AttachmentsPreviewFeature", 
    "AttachmentsSetTokenBonus", 
    "BUY_ANIMATIONS_WAS_SHOWN", 
    "BattlePassConsts", 
    "BattlePassMediaPatterns", 
    "BattlePassStorageKeys", 
    "BattlePassTankmenSource", 
    "ChapterType", 
    "Currency", 
    "EXTRA_CHAPTERS_VIDEO_SHOWN", 
    "Enum", 
    "FinalReward", 
    "GUI_ITEM_TYPE", 
    "GUI_SETTINGS", 
    "HOLIDAY_SEASON_OFFSET", 
    "IBattlePassController", 
    "ICustomizationService", 
    "IItemsCache", 
    "INDICES", 
    "IS_BATTLE_PASS_COLLECTION_SEEN", 
    "IS_BATTLE_PASS_EXTRA_START_NOTIFICATION_SEEN", 
    "IS_BATTLE_PASS_START_ANIMATION_SEEN", 
    "IS_BATTLE_PASS_START_NOTIFICATION_SEEN", 
    "ItemPackEntry", 
    "ItemPackType", 
    "LAST_BATTLE_PASS_CYCLES_SEEN", 
    "LAST_BATTLE_PASS_POINTS_SEEN", 
    "PriceModel", 
    "PriceModelBuilder", 
    "QUEUE_TYPE", 
    "R", 
    "TANKMAN_BONUS_NAME", 
    "TabID", 
    "TokenPositions", 
    "VEHPREVIEW_CONSTANTS", 
    "VehiclesBonus", 
    "_BATTLE_PASS_PRICE_CURRENCY_PRIORITY", 
    "_CUSTOMIZATION_BONUS_NAME", 
    "_logger", 
    "_updateClientSettings", 
    "_updateServerSettings", 
    "absolute_import", 
    "asBPVideoName", 
    "copy", 
    "dependency", 
    "extractCompensationMoney", 
    "fillBattlePassCompoundPrice", 
    "findFirst", 
    "first", 
    "g_prbLoader", 
    "getAllFinalRewards", 
    "getAttachmentsSetInfoForChapter", 
    "getAttachmentsSetTokenForChapter", 
    "getBattlePassSetting", 
    "getBattlePassUrl", 
    "getChapterForTankmenScreen", 
    "getChapterType", 
    "getCompoundPriceDefaultID", 
    "getDataByTankman", 
    "getExtraInfoPageURL", 
    "getExtraVideoURL", 
    "getFinalTankmen", 
    "getFormattedTimeLeft", 
    "getInfoPageURL", 
    "getIntroSlidesNames", 
    "getIntroVideoURL", 
    "getMainChaptersNumbers", 
    "getNationGroups", 
    "getOfferTokenByGift", 
    "getPointsInfoStringID", 
    "getReceivedTankmenCount", 
    "getRecruitInfo", 
    "getRecruitNation", 
    "getRewardSourceByType", 
    "getStyleForChapter", 
    "getStyleInfoForChapter", 
    "getSupportedArenaBonusTypeFor", 
    "getSupportedCurrentArenaBonusType", 
    "getTankmanFirstNationGroup", 
    "getTankmanInfo", 
    "getTankmenShopPackages", 
    "getTimeExpirations", 
    "getVehicleInfoForChapter", 
    "isBattlePassActiveSeason", 
    "isExtraIntroVideoEnabled", 
    "isIntroEnabled", 
    "isIntroVideoEnabled", 
    "isPostProgressionChapter", 
    "isSeasonEndingSoon", 
    "itertools", 
    "logging", 
    "makeChapterMediaName", 
    "makeProgressionStyleMediaName", 
    "namedtuple", 
    "nations", 
    "parseAttachmentsSetToken", 
    "replace_none_kwargs", 
    "showAttachmentsSetPreview", 
    "showBPFullscreenVideo", 
    "showBattlePassStyleProgressionPreview", 
    "showFinalRewardPreviewBattlePassState", 
    "showStylePreview", 
    "showVehicleHubOverview", 
    "time_formatters", 
    "time_utils", 
    "typing", 
    "updateBattlePassSettings", 
    "updateBuyAnimationFlag", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.battle_pass.battle_pass_helpers.ARENA_BONUS_TYPE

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

### gui.battle_pass.battle_pass_helpers.AccountSettings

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

### gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AccountSettings"
}

### gui.battle_pass.battle_pass_helpers.AttachmentsPreviewFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_PASS", 
    "CHALLENGES", 
    "OPEN_BUNDLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_pass.battle_pass_helpers.AttachmentsSetTokenBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "NAME", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### gui.battle_pass.battle_pass_helpers.AttachmentsSetTokenBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.AttachmentsSetTokenBonus"
}

### gui.battle_pass.battle_pass_helpers.BUY_ANIMATIONS_WAS_SHOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_helpers.BattlePassConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FAKE_QUEST_ID", 
    "FREE_MASK", 
    "MINIMAL_CHAPTER_NUMBER", 
    "PAID_MASK", 
    "RARE_REWARD_TAG", 
    "REWARD_BOTH", 
    "REWARD_FREE", 
    "REWARD_PAID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_helpers.BattlePassMediaPatterns

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CHAPTER", 
    "LEVEL", 
    "MEDIA", 
    "PART", 
    "STYLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.battle_pass.battle_pass_helpers.BattlePassStorageKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DAILY_QUESTS_INTRO_SHOWN", 
    "FLAGS_VERSION", 
    "FLAGS_VERSION_HOLIDAY", 
    "INTRO_SHOWN", 
    "INTRO_VIDEO_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_pass.battle_pass_helpers.BattlePassTankmenSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "PROGRESSION", 
    "SHOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_helpers.ChapterType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "COMMON", 
    "EXTRA", 
    "HOLIDAY", 
    "POST_PROGRESSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.battle_pass.battle_pass_helpers.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_pass.battle_pass_helpers.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.Currency"
}

### gui.battle_pass.battle_pass_helpers.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.Currency"
}

### gui.battle_pass.battle_pass_helpers.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.Currency"
}

### gui.battle_pass.battle_pass_helpers.EXTRA_CHAPTERS_VIDEO_SHOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_helpers.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_helpers.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.Enum"
}

### gui.battle_pass.battle_pass_helpers.FinalReward

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ATTACHMENTS_SET", 
    "BATTLE_QUEST", 
    "PROGRESSIVE_STYLE", 
    "STYLE", 
    "TANKMAN", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.battle_pass.battle_pass_helpers.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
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

### gui.battle_pass.battle_pass_helpers.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.battle_pass.battle_pass_helpers.HOLIDAY_SEASON_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController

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

### gui.battle_pass.battle_pass_helpers.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IBattlePassController"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ICustomizationService"
}

### gui.battle_pass.battle_pass_helpers.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.battle_pass.battle_pass_helpers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.IItemsCache"
}

### gui.battle_pass.battle_pass_helpers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IItemsCache"
}

### gui.battle_pass.battle_pass_helpers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IItemsCache"
}

### gui.battle_pass.battle_pass_helpers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.IItemsCache"
}

### gui.battle_pass.battle_pass_helpers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IItemsCache"
}

### gui.battle_pass.battle_pass_helpers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.IItemsCache"
}

### gui.battle_pass.battle_pass_helpers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.IItemsCache"
}

### gui.battle_pass.battle_pass_helpers.IS_BATTLE_PASS_COLLECTION_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_helpers.IS_BATTLE_PASS_EXTRA_START_NOTIFICATION_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_helpers.IS_BATTLE_PASS_START_ANIMATION_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_helpers.IS_BATTLE_PASS_START_NOTIFICATION_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_helpers.ItemPackEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ItemPackEntry(type, id, count, groupID, compensation, iconSource, title, description, extra)

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compensation", 
    "count", 
    "description", 
    "extra", 
    "groupID", 
    "iconSource", 
    "id", 
    "title", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_pass.battle_pass_helpers.ItemPackEntry._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

### gui.battle_pass.battle_pass_helpers.ItemPackEntry._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ItemPackEntry object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

### gui.battle_pass.battle_pass_helpers.ItemPackEntry._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ItemPackEntry object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

### gui.battle_pass.battle_pass_helpers.ItemPackEntry.compensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

### gui.battle_pass.battle_pass_helpers.ItemPackEntry.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

### gui.battle_pass.battle_pass_helpers.ItemPackEntry.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

### gui.battle_pass.battle_pass_helpers.ItemPackEntry.extra

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

### gui.battle_pass.battle_pass_helpers.ItemPackEntry.groupID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

### gui.battle_pass.battle_pass_helpers.ItemPackEntry.iconSource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

### gui.battle_pass.battle_pass_helpers.ItemPackEntry.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

### gui.battle_pass.battle_pass_helpers.ItemPackEntry.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

### gui.battle_pass.battle_pass_helpers.ItemPackEntry.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.ItemPackEntry"
}

### gui.battle_pass.battle_pass_helpers.ItemPackType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 92, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ATTACHMENT", 
    "BADGE", 
    "BLUEPRINT", 
    "BLUEPRINT_ANY", 
    "BLUEPRINT_INTELEGENCE_DATA", 
    "BLUEPRINT_NATIONAL", 
    "BLUEPRINT_NATIONAL_ANY", 
    "BLUEPRINT_NATIONAL_RANDOM", 
    "CAMOUFLAGE_ALL", 
    "CAMOUFLAGE_DESERT", 
    "CAMOUFLAGE_SUMMER", 
    "CAMOUFLAGE_WINTER", 
    "CREW_100", 
    "CREW_50", 
    "CREW_75", 
    "CREW_BOOK", 
    "CREW_BOOK_BROCHURE", 
    "CREW_BOOK_BROCHURE_RANDOM", 
    "CREW_BOOK_CREW_BOOK", 
    "CREW_BOOK_GUIDE", 
    "CREW_BOOK_GUIDE_RANDOM", 
    "CREW_BOOK_MANUAL_RANDOM", 
    "CREW_BOOK_PERSONAL_BOOK", 
    "CREW_BOOK_RANDOM", 
    "CREW_BOOK_UNIVERSAL_BOOK", 
    "CREW_BOOK_UNIVERSAL_BROCHURE", 
    "CREW_BOOK_UNIVERSAL_GUIDE", 
    "CREW_BUNDLE", 
    "CREW_CUSTOM", 
    "CUSTOM_BATTLE_PASS_POINTS", 
    "CUSTOM_BPCOIN", 
    "CUSTOM_CREDITS", 
    "CUSTOM_CREW_100", 
    "CUSTOM_CRYSTAL", 
    "CUSTOM_EQUIP_COIN", 
    "CUSTOM_EQUIP_COIN_EXTERNAL", 
    "CUSTOM_EVENT_COIN", 
    "CUSTOM_EVENT_COIN_EXTERNAL", 
    "CUSTOM_FREE_XP", 
    "CUSTOM_GOLD", 
    "CUSTOM_PREMIUM", 
    "CUSTOM_PREMIUM_PLUS", 
    "CUSTOM_REFERRAL_CREW", 
    "CUSTOM_SEVERAL_SLOTS", 
    "CUSTOM_SLOT", 
    "CUSTOM_SUPPLY_POINT", 
    "CUSTOM_X3_CREW_BONUS", 
    "CUSTOM_X5_BATTLE_BONUS", 
    "DECAL_1", 
    "DECAL_2", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KITS", 
    "FRONTLINE_TOKEN", 
    "GOODIE_CREDITS", 
    "GOODIE_CREW_EXPERIENCE", 
    "GOODIE_EXPERIENCE", 
    "GOODIE_FREE_AND_CREW_EXPERIENCE", 
    "GOODIE_FREE_EXPERIENCE", 
    "GOODIE_FRONTLINE_EXPERIENCE", 
    "GOODIE_GOLD", 
    "GOODIE_RECERTIFICATIONFORM", 
    "ITEM_CREW_SKIN", 
    "ITEM_DEVICE", 
    "ITEM_EQUIPMENT", 
    "ITEM_SHELL", 
    "MODIFICATION", 
    "OFFER", 
    "OFFER_BATTLE_BOOSTER", 
    "OFFER_BROCHURE", 
    "PAINT_ALL", 
    "PAINT_DESERT", 
    "PAINT_SUMMER", 
    "PAINT_WINTER", 
    "PERSONAL_NUMBER", 
    "PLAYER_BADGE", 
    "PROJECTION_DECAL", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "SINGLE_ACHIEVEMENTS", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN_INFO", 
    "VEHICLE", 
    "VEHICLE_AT_SPG", 
    "VEHICLE_HEAVY", 
    "VEHICLE_LIGHT", 
    "VEHICLE_MEDIUM", 
    "VEHICLE_SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_pass.battle_pass_helpers.LAST_BATTLE_PASS_CYCLES_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_helpers.LAST_BATTLE_PASS_POINTS_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_helpers.PriceModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getDefPrice", 
    "getDefPriceType", 
    "getDiscount", 
    "getDiscountType", 
    "getPrice", 
    "getPriceID", 
    "getPriceType", 
    "setDefPrice", 
    "setDiscount", 
    "setPrice", 
    "setPriceID"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.battle_pass.battle_pass_helpers.PriceModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

### gui.battle_pass.battle_pass_helpers.PriceModel.getDefPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

### gui.battle_pass.battle_pass_helpers.PriceModel.getDefPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

### gui.battle_pass.battle_pass_helpers.PriceModel.getDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

### gui.battle_pass.battle_pass_helpers.PriceModel.getDiscountType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

### gui.battle_pass.battle_pass_helpers.PriceModel.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

### gui.battle_pass.battle_pass_helpers.PriceModel.getPriceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

### gui.battle_pass.battle_pass_helpers.PriceModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

### gui.battle_pass.battle_pass_helpers.PriceModel.setDefPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

### gui.battle_pass.battle_pass_helpers.PriceModel.setDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

### gui.battle_pass.battle_pass_helpers.PriceModel.setPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

### gui.battle_pass.battle_pass_helpers.PriceModel.setPriceID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModel"
}

### gui.battle_pass.battle_pass_helpers.PriceModelBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_getCurrencyIterator", 
    "clearPriceModel", 
    "fillPriceItemModel", 
    "fillPriceModel", 
    "fillPriceModelByItemPrice", 
    "getPriceModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_helpers.PriceModelBuilder._createPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModelBuilder"
}

### gui.battle_pass.battle_pass_helpers.PriceModelBuilder._getCurrencyIterator

- Kind: method
- Signature: (cls, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModelBuilder"
}

### gui.battle_pass.battle_pass_helpers.PriceModelBuilder.clearPriceModel

- Kind: method
- Signature: (cls, priceModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModelBuilder"
}

### gui.battle_pass.battle_pass_helpers.PriceModelBuilder.fillPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModelBuilder"
}

### gui.battle_pass.battle_pass_helpers.PriceModelBuilder.fillPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModelBuilder"
}

### gui.battle_pass.battle_pass_helpers.PriceModelBuilder.fillPriceModelByItemPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModelBuilder"
}

### gui.battle_pass.battle_pass_helpers.PriceModelBuilder.getPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.PriceModelBuilder"
}

### gui.battle_pass.battle_pass_helpers.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.battle_pass.battle_pass_helpers.TANKMAN_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_helpers.TabID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BASE_VEHICLE", 
    "NONE", 
    "PERSONAL_NUMBER_VEHICLE", 
    "STYLE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.battle_pass.battle_pass_helpers.TokenPositions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TokenPositions(free, paid)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "free", 
    "paid"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_pass.battle_pass_helpers.TokenPositions._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.TokenPositions"
}

### gui.battle_pass.battle_pass_helpers.TokenPositions._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TokenPositions object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.TokenPositions"
}

### gui.battle_pass.battle_pass_helpers.TokenPositions._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TokenPositions object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.TokenPositions"
}

### gui.battle_pass.battle_pass_helpers.TokenPositions.free

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.TokenPositions"
}

### gui.battle_pass.battle_pass_helpers.TokenPositions.paid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_helpers.TokenPositions"
}

### gui.battle_pass.battle_pass_helpers.VEHPREVIEW_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "BATTLE_BONUS", 
    "BOTTOM_PANEL_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_PY_ALIAS", 
    "BOTTOM_PANEL_PY_ALIAS", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_LINKAGE", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_PY_ALIAS", 
    "BOTTOM_PANEL_TRADE_IN_LINKAGE", 
    "BOTTOM_PANEL_TRADE_IN_PY_ALIAS", 
    "BOTTOM_PANEL_WELL", 
    "BOTTOM_PANEL_WELL_PY_ALIAS", 
    "BOTTOM_PANEL_WOT_PLUS_LINKAGE", 
    "BROWSE_LINKAGE", 
    "COLLECTIBLE", 
    "COLLECTIBLE_WITHOUT_MODULES", 
    "CREDIT_BONUS", 
    "CREW_BONUS", 
    "CREW_INFO_DATA_CLASS_NAME", 
    "CREW_INFO_LINKAGE", 
    "CREW_TAB_INJECT", 
    "ELITE_FACT_SHEET_DATA_CLASS_NAME", 
    "ELITE_FACT_SHEET_LINKAGE", 
    "FACT_SHEET_DATA_CLASS_NAME", 
    "FACT_SHEET_LINKAGE", 
    "MODULES_LINKAGE", 
    "MODULES_PY_ALIAS", 
    "PARAMETERS_PY_ALIAS", 
    "REGULAR", 
    "REPLACE_BONUS", 
    "TOP_PANEL_TABS_LINKAGE", 
    "TOP_PANEL_TABS_PY_ALIAS", 
    "TRADE_OFF_WIDGET_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus._VehiclesBonus__getVehicleVO

- Kind: method
- Signature: (self, vehicle, vehicleInfo, iconGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.checkIsCompensatedVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.compensation

- Kind: method
- Signature: (self, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentBattles

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentCycle

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentDays

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentSeason

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentWins

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.getTmanRoleLevel

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.getVehiclesCrewBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.isNonZeroCompensation

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.isRentVehicle

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers.VehiclesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_helpers.VehiclesBonus"
}

### gui.battle_pass.battle_pass_helpers._CUSTOMIZATION_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_helpers._logger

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

### gui.battle_pass.battle_pass_helpers._updateClientSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers._updateServerSettings

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.asBPVideoName

- Kind: function
- Signature: (filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.extractCompensationMoney

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.fillBattlePassCompoundPrice

- Kind: function
- Signature: (compoundPriceModel, compoundPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getAllFinalRewards

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getAttachmentsSetInfoForChapter

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getAttachmentsSetTokenForChapter

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getBattlePassSetting

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getBattlePassUrl

- Kind: function
- Signature: (urlPathName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getChapterForTankmenScreen

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getChapterType

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getCompoundPriceDefaultID

- Kind: function
- Signature: (compoundPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getDataByTankman

- Kind: function
- Signature: (tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getExtraInfoPageURL

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getExtraVideoURL

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getFinalTankmen

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getFormattedTimeLeft

- Kind: function
- Signature: (seconds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getInfoPageURL

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getIntroSlidesNames

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getIntroVideoURL

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getMainChaptersNumbers

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getNationGroups

- Kind: function
- Signature: (nationID, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getOfferTokenByGift

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getPointsInfoStringID

- Kind: function
- Signature: (gameMode=1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getReceivedTankmenCount

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getRecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getRecruitNation

- Kind: function
- Signature: (recruitInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getRewardSourceByType

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getStyleForChapter

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getStyleInfoForChapter

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getSupportedArenaBonusTypeFor

- Kind: function
- Signature: (queueType, isInUnit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getSupportedCurrentArenaBonusType

- Kind: function
- Signature: (queueType=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getTankmanFirstNationGroup

- Kind: function
- Signature: (tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getTankmanInfo

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getTankmenShopPackages

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getTimeExpirations

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.getVehicleInfoForChapter

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.isBattlePassActiveSeason

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.isExtraIntroVideoEnabled

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.isIntroEnabled

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.isIntroVideoEnabled

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.isPostProgressionChapter

- Kind: function
- Signature: (chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.isSeasonEndingSoon

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.makeChapterMediaName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.makeProgressionStyleMediaName

- Kind: function
- Signature: (chapterID, styleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.parseAttachmentsSetToken

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.replace_none_kwargs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_helpers.showAttachmentsSetPreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.showBPFullscreenVideo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.showBattlePassStyleProgressionPreview

- Kind: function
- Signature: (vehCD, style, descr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.showFinalRewardPreviewBattlePassState

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.showStylePreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.showVehicleHubOverview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.updateBattlePassSettings

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.updateBuyAnimationFlag

- Kind: function
- Signature: (chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_helpers.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings._getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings._readSection (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings._setValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.clearCache (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.convert (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getCounters (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getFilter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getManualData (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getSettings (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.setCounters (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.setFilter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.setManualData (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.setSettings (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.AttachmentsPreviewFeature — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.AttachmentsSetTokenBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.AttachmentsSetTokenBonus.isShowInGUI (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.AttachmentsSetTokenBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.BattlePassConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.BattlePassMediaPatterns — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.BattlePassMediaPatterns — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.BattlePassStorageKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.BattlePassTankmenSource — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.ChapterType — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.ChapterType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.Currency — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.Currency.convertExternal (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.Currency — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.Currency.currencyExternalName (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.Currency — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.Currency.currencyInternalName (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.Enum — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.Enum._convert (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.FinalReward — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.FinalReward — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getState (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isActive (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isBought (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isPaused (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isVisible (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.buyItems (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.createCtx (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.fini (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getCtx (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getItems (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getPaints (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getStyles (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.sellItem (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_PROPERTY → gui.battle_pass.battle_pass_helpers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — DECLARES_PROPERTY → gui.battle_pass.battle_pass_helpers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.IItemsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IItemsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IItemsCache.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IItemsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IItemsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.IItemsCache.update (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.IItemsCache — DECLARES_PROPERTY → gui.battle_pass.battle_pass_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.IItemsCache — DECLARES_PROPERTY → gui.battle_pass.battle_pass_helpers.IItemsCache.items (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.IItemsCache — DECLARES_PROPERTY → gui.battle_pass.battle_pass_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ItemPackEntry._asdict (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ItemPackEntry._make (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.ItemPackEntry._replace (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry — DECLARES_PROPERTY → gui.battle_pass.battle_pass_helpers.ItemPackEntry.compensation (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry — DECLARES_PROPERTY → gui.battle_pass.battle_pass_helpers.ItemPackEntry.count (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry — DECLARES_PROPERTY → gui.battle_pass.battle_pass_helpers.ItemPackEntry.description (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry — DECLARES_PROPERTY → gui.battle_pass.battle_pass_helpers.ItemPackEntry.extra (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry — DECLARES_PROPERTY → gui.battle_pass.battle_pass_helpers.ItemPackEntry.groupID (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry — DECLARES_PROPERTY → gui.battle_pass.battle_pass_helpers.ItemPackEntry.iconSource (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry — DECLARES_PROPERTY → gui.battle_pass.battle_pass_helpers.ItemPackEntry.id (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry — DECLARES_PROPERTY → gui.battle_pass.battle_pass_helpers.ItemPackEntry.title (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry — DECLARES_PROPERTY → gui.battle_pass.battle_pass_helpers.ItemPackEntry.type (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.ItemPackEntry — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.ItemPackType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.PriceModelBuilder — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModelBuilder — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModelBuilder._getCurrencyIterator (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModelBuilder — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModelBuilder.clearPriceModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModelBuilder — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModelBuilder — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModelBuilder — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModelBuilder.fillPriceModelByItemPrice (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModelBuilder — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModelBuilder.getPriceModel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModelBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.PriceModel — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModel._initialize (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModel.getDefPrice (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModel.getDefPriceType (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModel.getDiscount (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModel.getDiscountType (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModel.getPrice (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModel.getPriceID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModel.getPriceType (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModel.setDefPrice (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModel.setDiscount (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModel.setPrice (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.PriceModel.setPriceID (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.PriceModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.TabID — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.TokenPositions — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.TokenPositions._asdict (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.TokenPositions — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.TokenPositions._make (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.TokenPositions — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.TokenPositions._replace (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.TokenPositions — DECLARES_PROPERTY → gui.battle_pass.battle_pass_helpers.TokenPositions.free (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.TokenPositions — DECLARES_PROPERTY → gui.battle_pass.battle_pass_helpers.TokenPositions.paid (Runtime property descriptor)
- gui.battle_pass.battle_pass_helpers.TokenPositions — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.VEHPREVIEW_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.compensation (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.format (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.formatValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.formattedList (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.getIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.getIconLabel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentBattles (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentCycle (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentDays (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentInfo (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentSeason (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.getRentWins (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.getVehicles (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_helpers.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.battle_pass.battle_pass_helpers.VehiclesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers.replace_none_kwargs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_pass.battle_pass_helpers — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.battle_pass.battle_pass_helpers — IMPORTS → copy (Runtime module namespace reference)
- gui.battle_pass.battle_pass_helpers — IMPORTS → gui.shared.formatters.time_formatters (Runtime module namespace reference)
- gui.battle_pass.battle_pass_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_pass.battle_pass_helpers — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.battle_pass.battle_pass_helpers — IMPORTS → itertools (Runtime module namespace reference)
- gui.battle_pass.battle_pass_helpers — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_pass.battle_pass_helpers — IMPORTS → nations (Runtime module namespace reference)
- gui.battle_pass.battle_pass_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:26Z | runtime_introspection | Read-only REPL inventory: 374 symbols and 311 relationships.
- 2026-12-13T12:19:30Z | runtime_introspection | Read-only REPL inventory: 374 symbols and 311 relationships.

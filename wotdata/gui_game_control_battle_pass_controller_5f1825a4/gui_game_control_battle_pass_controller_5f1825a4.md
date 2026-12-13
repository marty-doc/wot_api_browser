# gui.game_control.battle_pass_controller runtime API

- Module: gui.game_control.battle_pass_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:59Z
- Symbols: 528
- Resources: 0

## Runtime symbols

### gui.game_control.battle_pass_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 72, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BATTLE_PASS_CHOICE_REWARD_OFFER_GIFT_TOKENS", 
    "BATTLE_PASS_CONFIG_NAME", 
    "BATTLE_PASS_OFFER_TOKEN_PREFIX", 
    "BATTLE_PASS_PDATA_KEY", 
    "BATTLE_PASS_SELECT_BONUS_NAME", 
    "BATTLE_PASS_STYLE_PROGRESS_BONUS_NAME", 
    "BP_TANKMEN_ENTITLEMENT_TAG_PREFIX", 
    "BattlePassActivateChapterProcessor", 
    "BattlePassAwardsManager", 
    "BattlePassConfig", 
    "BattlePassConsts", 
    "BattlePassController", 
    "BattlePassRewardLogic", 
    "BattlePassState", 
    "BattlePassStateMachine", 
    "BattleRoyaleTopPoints", 
    "ChapterState", 
    "Event", 
    "EventManager", 
    "EventsHandler", 
    "IBattlePassController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "ISettingsCore", 
    "ISpecialSoundCtrl", 
    "NON_CHAPTER_ID", 
    "NON_VEH_CD", 
    "OFFERS_ENABLED_KEY", 
    "PointsDifference", 
    "QUEUE_TYPE", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "SimpleNotifier", 
    "TankmenEntitlementsCache", 
    "TopPoints", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "awardsFactory", 
    "bisect", 
    "deepcopy", 
    "dependency", 
    "division", 
    "findFirst", 
    "first", 
    "g_playerEvents", 
    "getBattlePassPassTokenName", 
    "getMaxAvalable3DStyleProgressInChapter", 
    "getOfferTokenByGift", 
    "getPointsInfoStringID", 
    "getRecruitInfo", 
    "getTankmanFirstNationGroup", 
    "groupby", 
    "isPostProgressionChapter", 
    "iteritems", 
    "itervalues", 
    "logging", 
    "namedtuple", 
    "range", 
    "serverSettingsChangeListener", 
    "time_utils", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "zip"
  ]
}

### gui.game_control.battle_pass_controller.ARENA_BONUS_TYPE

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

### gui.game_control.battle_pass_controller.BATTLE_PASS_CHOICE_REWARD_OFFER_GIFT_TOKENS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.tuple"
}

### gui.game_control.battle_pass_controller.BATTLE_PASS_CONFIG_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.battle_pass_controller.BATTLE_PASS_OFFER_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.game_control.battle_pass_controller.BATTLE_PASS_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.battle_pass_controller.BATTLE_PASS_SELECT_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.battle_pass_controller.BATTLE_PASS_STYLE_PROGRESS_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.battle_pass_controller.BP_TANKMEN_ENTITLEMENT_TAG_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BattlePassActivateChapterProcessor__WAITING_TEXT", 
    "_BattlePassActivateChapterProcessor__battlePassController", 
    "_BattlePassActivateChapterProcessor__pushSuccessMessage", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor._BattlePassActivateChapterProcessor__pushSuccessMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor"
}

### gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor"
}

### gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor"
}

### gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor"
}

### gui.game_control.battle_pass_controller.BattlePassAwardsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassAwardsManager__bonusesLayoutController", 
    "composeBonuses", 
    "getBigIcon", 
    "hideInvisible", 
    "init", 
    "sortBonuses", 
    "uniteTokenBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.battle_pass_controller.BattlePassAwardsManager.composeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassAwardsManager"
}

### gui.game_control.battle_pass_controller.BattlePassAwardsManager.getBigIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassAwardsManager"
}

### gui.game_control.battle_pass_controller.BattlePassAwardsManager.hideInvisible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassAwardsManager"
}

### gui.game_control.battle_pass_controller.BattlePassAwardsManager.init

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassAwardsManager"
}

### gui.game_control.battle_pass_controller.BattlePassAwardsManager.sortBonuses

- Kind: method
- Signature: (cls, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassAwardsManager"
}

### gui.game_control.battle_pass_controller.BattlePassAwardsManager.uniteTokenBonuses

- Kind: method
- Signature: (cls, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassAwardsManager"
}

### gui.game_control.battle_pass_controller.BattlePassConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 65, 
  "attribute_names": [
    "REWARD_IDX", 
    "TAGS_IDX", 
    "bonusPointsList", 
    "capBonus", 
    "capBonusForVehTypeCompDescr", 
    "capBonusList", 
    "chapters", 
    "currentCollectionId", 
    "finalOfferTime", 
    "getAllRegularChaptersStarterPack", 
    "getAvailableStyles", 
    "getBattlePassCost", 
    "getChapter", 
    "getChapterBorders", 
    "getChapterExpireTimestamp", 
    "getChapterIDs", 
    "getChapterLevels", 
    "getChapterRewards", 
    "getChapterStarterPack", 
    "getChapterStyleID", 
    "getExtraChapterIds", 
    "getFreeReward", 
    "getMainChapterIds", 
    "getMaxChapterLevel", 
    "getMaxChapterPoints", 
    "getPaidReward", 
    "getRegularChapterIds", 
    "getRewardByMask", 
    "getRewardByType", 
    "getRewardTypes", 
    "getSeasonRewards", 
    "getSpecialVehicles", 
    "getSpecialVehiclesByGameMode", 
    "getTags", 
    "getTankmenScreens", 
    "isActive", 
    "isBuyingAllowed", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isPaused", 
    "isPostProgressionPresent", 
    "isRegularChapter", 
    "isSeasonTimeOver", 
    "isSpecialVehicle", 
    "iterRewardRanges", 
    "mode", 
    "points", 
    "postProgressionChapterID", 
    "postProgressionCycleLength", 
    "seasonFinish", 
    "seasonID", 
    "seasonNum", 
    "seasonStart", 
    "vehCDCaps", 
    "vehLevelCaps", 
    "vehicleCapacity", 
    "vehicleContribution"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.battle_pass_controller.BattlePassConfig.bonusPointsList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.capBonus

- Kind: method
- Signature: (self, vehLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.capBonusForVehTypeCompDescr

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.capBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.chapters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.currentCollectionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.finalOfferTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getAllRegularChaptersStarterPack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getAvailableStyles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getChapterBorders

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getChapterExpireTimestamp

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getChapterLevels

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getChapterRewards

- Kind: method
- Signature: (self, chapterID, rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getChapterStyleID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getExtraChapterIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getFreeReward

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getMainChapterIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getMaxChapterLevel

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getMaxChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getPaidReward

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getRegularChapterIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getRewardByMask

- Kind: method
- Signature: (self, chapterID, level, rewardMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getRewardByType

- Kind: method
- Signature: (self, chapterID, level, rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getSeasonRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getSpecialVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getSpecialVehiclesByGameMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getTags

- Kind: method
- Signature: (self, chapterID, level, rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.isActive

- Kind: method
- Signature: (self, curTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.isBuyingAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.isGameModeEnabled

- Kind: method
- Signature: (self, gameMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.isHoliday

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.isPostProgressionPresent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.isRegularChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.isSeasonTimeOver

- Kind: method
- Signature: (self, curTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.isSpecialVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.iterRewardRanges

- Kind: method
- Signature: (prevLvl, newLvl, rewardMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.mode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.points

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.postProgressionChapterID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.postProgressionCycleLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.seasonFinish

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.seasonID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.seasonNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.seasonStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.vehCDCaps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.vehLevelCaps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.vehicleCapacity

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConfig.vehicleContribution

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassConfig"
}

### gui.game_control.battle_pass_controller.BattlePassConsts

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

### gui.game_control.battle_pass_controller.BattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 139, 
  "attribute_names": [
    "_BattlePassController__bonusPointsDiffList", 
    "_BattlePassController__checkIfRewardIsToken", 
    "_BattlePassController__clearFields", 
    "_BattlePassController__doesAnyChapterFitCriteria", 
    "_BattlePassController__getConfig", 
    "_BattlePassController__getPackedBonusPointsList", 
    "_BattlePassController__getTankmenTagForRequest", 
    "_BattlePassController__getTimeToExtraChapterExpired", 
    "_BattlePassController__getTimeToNotifySeasonChanged", 
    "_BattlePassController__getTimeUntilStart", 
    "_BattlePassController__isBPTankmanToken", 
    "_BattlePassController__itemsCache", 
    "_BattlePassController__lobbyContext", 
    "_BattlePassController__offersProvider", 
    "_BattlePassController__onConfigChanged", 
    "_BattlePassController__onNotifyExtraChapterExpired", 
    "_BattlePassController__onNotifySeasonChanged", 
    "_BattlePassController__onOffersStateChanged", 
    "_BattlePassController__onOffersUpdated", 
    "_BattlePassController__onResponse", 
    "_BattlePassController__onSyncCompleted", 
    "_BattlePassController__onTokensUpdate", 
    "_BattlePassController__settingsCore", 
    "_BattlePassController__specialSounds", 
    "_BattlePassController__stop", 
    "_BattlePassController__tankmenCache", 
    "_BattlePassController__updateChapterToTankmenScreen", 
    "_BattlePassController__updateSettingsStorage", 
    "_BattlePassController__updateSpecialTankmen", 
    "_BattlePassController__updateVoicedTankmenGroupNames", 
    "_BattlePassController__validateOffers", 
    "_getEvents", 
    "activateChapter", 
    "canChooseAnyReward", 
    "fini", 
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
    "init", 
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
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IBattlePassController", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__bonusPointsDiffList

- Kind: method
- Signature: (vehTypeCompDescr, config, gameMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__checkIfRewardIsToken

- Kind: method
- Signature: (bonusName, reward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__clearFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__doesAnyChapterFitCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__getPackedBonusPointsList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__getTankmenTagForRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__getTimeToExtraChapterExpired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__getTimeToNotifySeasonChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__getTimeUntilStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__isBPTankmanToken

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onConfigChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onNotifyExtraChapterExpired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onNotifySeasonChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onOffersStateChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onOffersUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onResponse

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onSyncCompleted

- Kind: method
- Signature: (self, _, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onTokensUpdate

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__updateChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__updateSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__updateSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__updateVoicedTankmenGroupNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__validateOffers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.activateChapter

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassController"
}

### gui.game_control.battle_pass_controller.BattlePassRewardLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_BattlePassRewardLogic__battlePassController", 
    "_BattlePassRewardLogic__getChapterFromRewardsToChoose", 
    "_BattlePassRewardLogic__getValidRewardsToChoose", 
    "_BattlePassRewardLogic__itemsCache", 
    "_BattlePassRewardLogic__machine", 
    "_BattlePassRewardLogic__startAfterTurningOnMachine", 
    "extendRewards", 
    "getChosenStyleChapter", 
    "getLeftRewardsCount", 
    "getRewardsToChoose", 
    "hasActiveFlow", 
    "hasRewardToChoose", 
    "postClosePreview", 
    "postPreviewOpen", 
    "postStateEvent", 
    "postStringEvent", 
    "setChapterForStyle", 
    "start", 
    "startManualFlow", 
    "startRewardFlow", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.battle_pass_controller.BattlePassRewardLogic._BattlePassRewardLogic__getChapterFromRewardsToChoose

- Kind: method
- Signature: (rewardsToChoose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

### gui.game_control.battle_pass_controller.BattlePassRewardLogic._BattlePassRewardLogic__getValidRewardsToChoose

- Kind: method
- Signature: (self, rewardsToChoose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.extendRewards

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.getChosenStyleChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.getLeftRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.getRewardsToChoose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.hasActiveFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.hasRewardToChoose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.postClosePreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.postPreviewOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.postStateEvent

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.postStringEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.setChapterForStyle

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.startManualFlow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.startRewardFlow

- Kind: method
- Signature: (self, rewards, data, packageRewards, starterPack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

### gui.game_control.battle_pass_controller.BattlePassRewardLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassRewardLogic"
}

### gui.game_control.battle_pass_controller.BattlePassState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BASE", 
    "COMPLETED", 
    "PAUSED", 
    "POST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "_BattlePassStateMachine__chapterStyle", 
    "_BattlePassStateMachine__data", 
    "_BattlePassStateMachine__hasAnyReward", 
    "_BattlePassStateMachine__hasChoiceOption", 
    "_BattlePassStateMachine__hasStyleReward", 
    "_BattlePassStateMachine__hasVideo", 
    "_BattlePassStateMachine__manualFlow", 
    "_BattlePassStateMachine__packageRewards", 
    "_BattlePassStateMachine__rewards", 
    "_BattlePassStateMachine__rewardsToChoose", 
    "_BattlePassStateMachine__starterPack", 
    "_Node__counter", 
    "choice", 
    "clearChapterStyle", 
    "clearManualFlow", 
    "clearSelf", 
    "configure", 
    "extendRewards", 
    "getChosenStyleChapter", 
    "getLeftRewardsCount", 
    "getRewardsData", 
    "getRewardsToChoose", 
    "hasActiveFlow", 
    "hasRewardToChoose", 
    "lobby", 
    "post", 
    "removeRewardToChoose", 
    "reward", 
    "saveRewards", 
    "setChapterForStyle", 
    "setManualFlow", 
    "stop", 
    "video"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine"
  ]
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine._BattlePassStateMachine__hasAnyReward

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine._BattlePassStateMachine__hasChoiceOption

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine._BattlePassStateMachine__hasStyleReward

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine._BattlePassStateMachine__hasVideo

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.choice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.clearChapterStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.clearManualFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.clearSelf

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.configure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.extendRewards

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.getChosenStyleChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.getLeftRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.getRewardsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.getRewardsToChoose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.hasActiveFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.hasRewardToChoose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.lobby

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.post

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.removeRewardToChoose

- Kind: method
- Signature: (self, tokenID, isTaken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.reward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.saveRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.setChapterForStyle

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.setManualFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattlePassStateMachine.video

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattlePassStateMachine"
}

### gui.game_control.battle_pass_controller.BattleRoyaleTopPoints

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BattleRoyaleTopPoints(label, points)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "label", 
    "points"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.battle_pass_controller.BattleRoyaleTopPoints._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattleRoyaleTopPoints"
}

### gui.game_control.battle_pass_controller.BattleRoyaleTopPoints._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BattleRoyaleTopPoints object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattleRoyaleTopPoints"
}

### gui.game_control.battle_pass_controller.BattleRoyaleTopPoints._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BattleRoyaleTopPoints object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.BattleRoyaleTopPoints"
}

### gui.game_control.battle_pass_controller.BattleRoyaleTopPoints.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattleRoyaleTopPoints"
}

### gui.game_control.battle_pass_controller.BattleRoyaleTopPoints.points

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.BattleRoyaleTopPoints"
}

### gui.game_control.battle_pass_controller.ChapterState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "NOT_STARTED", 
    "PAUSED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.battle_pass_controller.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.game_control.battle_pass_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.Event"
}

### gui.game_control.battle_pass_controller.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.battle_pass_controller.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.EventManager"
}

### gui.game_control.battle_pass_controller.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.EventManager"
}

### gui.game_control.battle_pass_controller.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.EventManager"
}

### gui.game_control.battle_pass_controller.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.battle_pass_controller.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.EventsHandler"
}

### gui.game_control.battle_pass_controller.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.EventsHandler"
}

### gui.game_control.battle_pass_controller.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.EventsHandler"
}

### gui.game_control.battle_pass_controller.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.EventsHandler"
}

### gui.game_control.battle_pass_controller.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.EventsHandler"
}

### gui.game_control.battle_pass_controller.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.EventsHandler"
}

### gui.game_control.battle_pass_controller.IBattlePassController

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

### gui.game_control.battle_pass_controller.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IBattlePassController"
}

### gui.game_control.battle_pass_controller.IItemsCache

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

### gui.game_control.battle_pass_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.IItemsCache"
}

### gui.game_control.battle_pass_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IItemsCache"
}

### gui.game_control.battle_pass_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IItemsCache"
}

### gui.game_control.battle_pass_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.IItemsCache"
}

### gui.game_control.battle_pass_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IItemsCache"
}

### gui.game_control.battle_pass_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IItemsCache"
}

### gui.game_control.battle_pass_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.IItemsCache"
}

### gui.game_control.battle_pass_controller.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.battle_pass_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ILobbyContext"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.IOffersDataProvider"
}

### gui.game_control.battle_pass_controller.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.battle_pass_controller.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISettingsCore"
}

### gui.game_control.battle_pass_controller.ISpecialSoundCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.battle_pass_controller.ISpecialSoundCtrl.arenaMusicSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.ISpecialSoundCtrl"
}

### gui.game_control.battle_pass_controller.ISpecialSoundCtrl.checkTagForSpecialVoice

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISpecialSoundCtrl"
}

### gui.game_control.battle_pass_controller.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISpecialSoundCtrl"
}

### gui.game_control.battle_pass_controller.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISpecialSoundCtrl"
}

### gui.game_control.battle_pass_controller.ISpecialSoundCtrl.setPlayerVehicle

- Kind: method
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.ISpecialSoundCtrl"
}

### gui.game_control.battle_pass_controller.ISpecialSoundCtrl.specialVoice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.ISpecialSoundCtrl"
}

### gui.game_control.battle_pass_controller.NON_CHAPTER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.battle_pass_controller.NON_VEH_CD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.battle_pass_controller.OFFERS_ENABLED_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.battle_pass_controller.PointsDifference

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PointsDifference(bonus, top, textID)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonus", 
    "textID", 
    "top"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.battle_pass_controller.PointsDifference._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.PointsDifference"
}

### gui.game_control.battle_pass_controller.PointsDifference._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PointsDifference object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.PointsDifference"
}

### gui.game_control.battle_pass_controller.PointsDifference._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PointsDifference object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.PointsDifference"
}

### gui.game_control.battle_pass_controller.PointsDifference.bonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.PointsDifference"
}

### gui.game_control.battle_pass_controller.PointsDifference.textID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.PointsDifference"
}

### gui.game_control.battle_pass_controller.PointsDifference.top

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.PointsDifference"
}

### gui.game_control.battle_pass_controller.QUEUE_TYPE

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

### gui.game_control.battle_pass_controller.RECRUIT_TMAN_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.game_control.battle_pass_controller.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.game_control.battle_pass_controller.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.SimpleNotifier"
}

### gui.game_control.battle_pass_controller.TankmenEntitlementsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_TankmenEntitlementsCache__balanceCache", 
    "_TankmenEntitlementsCache__createEntitlementFromResponse", 
    "_TankmenEntitlementsCache__createFilter", 
    "_TankmenEntitlementsCache__createFilterByTags", 
    "_TankmenEntitlementsCache__isSyncing", 
    "_TankmenEntitlementsCache__request", 
    "_TankmenEntitlementsCache__web", 
    "clear", 
    "getBalance", 
    "update", 
    "updateWithDelay"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.battle_pass_controller.TankmenEntitlementsCache._TankmenEntitlementsCache__createEntitlementFromResponse

- Kind: method
- Signature: (self, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.TankmenEntitlementsCache"
}

### gui.game_control.battle_pass_controller.TankmenEntitlementsCache._TankmenEntitlementsCache__createFilter

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.TankmenEntitlementsCache"
}

### gui.game_control.battle_pass_controller.TankmenEntitlementsCache._TankmenEntitlementsCache__createFilterByTags

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.TankmenEntitlementsCache"
}

### gui.game_control.battle_pass_controller.TankmenEntitlementsCache._TankmenEntitlementsCache__request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.TankmenEntitlementsCache"
}

### gui.game_control.battle_pass_controller.TankmenEntitlementsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.TankmenEntitlementsCache"
}

### gui.game_control.battle_pass_controller.TankmenEntitlementsCache.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.TankmenEntitlementsCache"
}

### gui.game_control.battle_pass_controller.TankmenEntitlementsCache.update

- Kind: method
- Signature: (self, entitlementsFilter, onResponseCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.TankmenEntitlementsCache"
}

### gui.game_control.battle_pass_controller.TankmenEntitlementsCache.updateWithDelay

- Kind: method
- Signature: (self, filter, onResponseCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.TankmenEntitlementsCache"
}

### gui.game_control.battle_pass_controller.TopPoints

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TopPoints(label, winPoint, losePoint)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "label", 
    "losePoint", 
    "winPoint"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.battle_pass_controller.TopPoints._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.TopPoints"
}

### gui.game_control.battle_pass_controller.TopPoints._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TopPoints object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.TopPoints"
}

### gui.game_control.battle_pass_controller.TopPoints._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TopPoints object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.TopPoints"
}

### gui.game_control.battle_pass_controller.TopPoints.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.TopPoints"
}

### gui.game_control.battle_pass_controller.TopPoints.losePoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.TopPoints"
}

### gui.game_control.battle_pass_controller.TopPoints.winPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.TopPoints"
}

### gui.game_control.battle_pass_controller._logger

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

### gui.game_control.battle_pass_controller.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.battle_pass_controller.awardsFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.battle_pass_controller.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.battle_pass_controller.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.battle_pass_controller.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.battle_pass_controller.g_playerEvents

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

### gui.game_control.battle_pass_controller.getBattlePassPassTokenName

- Kind: function
- Signature: (season, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.battle_pass_controller.getMaxAvalable3DStyleProgressInChapter

- Kind: function
- Signature: (seasonID, chapter, tokensIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.battle_pass_controller.getOfferTokenByGift

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.battle_pass_controller.getPointsInfoStringID

- Kind: function
- Signature: (gameMode=1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.battle_pass_controller.getRecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.battle_pass_controller.getTankmanFirstNationGroup

- Kind: function
- Signature: (tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.battle_pass_controller.groupby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

groupby(iterable[, keyfunc]) -> create an iterator which returns
(key, sub-iterator) grouped by each value of key(value).


Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.battle_pass_controller.isPostProgressionChapter

- Kind: function
- Signature: (chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.battle_pass_controller.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.battle_pass_controller.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.battle_pass_controller.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.battle_pass_controller.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### gui.game_control.battle_pass_controller.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.range"
}

### gui.game_control.battle_pass_controller.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.range"
}

### gui.game_control.battle_pass_controller.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.battle_pass_controller.range"
}

### gui.game_control.battle_pass_controller.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.range"
}

### gui.game_control.battle_pass_controller.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.range"
}

### gui.game_control.battle_pass_controller.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.battle_pass_controller.range"
}

### gui.game_control.battle_pass_controller.serverSettingsChangeListener

- Kind: function
- Signature: (*configKeys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.battle_pass_controller.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.battle_pass_controller.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.battle_pass_controller.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor._BattlePassActivateChapterProcessor__pushSuccessMessage (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor._errorHandler (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor._request (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor._successHandler (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassActivateChapterProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.game_control.battle_pass_controller.BattlePassAwardsManager — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassAwardsManager.composeBonuses (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassAwardsManager — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassAwardsManager.getBigIcon (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassAwardsManager — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassAwardsManager.hideInvisible (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassAwardsManager — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassAwardsManager.init (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassAwardsManager — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassAwardsManager.sortBonuses (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassAwardsManager — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassAwardsManager.uniteTokenBonuses (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassAwardsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.bonusPointsList (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.capBonus (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.capBonusForVehTypeCompDescr (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.capBonusList (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getAllRegularChaptersStarterPack (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getAvailableStyles (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getBattlePassCost (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getChapterBorders (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getChapterExpireTimestamp (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getChapterIDs (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getChapterLevels (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getChapterRewards (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getChapterStarterPack (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getChapterStyleID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getExtraChapterIds (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getFreeReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getMainChapterIds (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getMaxChapterLevel (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getMaxChapterPoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getPaidReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getRegularChapterIds (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getRewardByMask (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getRewardByType (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getRewardTypes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getSeasonRewards (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getSpecialVehicles (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getSpecialVehiclesByGameMode (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getTags (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.getTankmenScreens (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.isActive (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.isBuyingAllowed (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.isDisabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.isEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.isExtraChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.isGameModeEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.isPaused (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.isRegularChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.isSeasonTimeOver (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.isSpecialVehicle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.iterRewardRanges (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.vehicleCapacity (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassConfig.vehicleContribution (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassConfig.chapters (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassConfig.currentCollectionId (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassConfig.finalOfferTime (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassConfig.isHoliday (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassConfig.isPostProgressionPresent (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassConfig.mode (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassConfig.points (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassConfig.postProgressionChapterID (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassConfig.postProgressionCycleLength (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassConfig.seasonFinish (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassConfig.seasonID (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassConfig.seasonNum (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassConfig.seasonStart (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassConfig.vehCDCaps (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassConfig.vehLevelCaps (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.BattlePassConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__bonusPointsDiffList (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__checkIfRewardIsToken (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__clearFields (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__doesAnyChapterFitCriteria (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__getConfig (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__getPackedBonusPointsList (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__getTankmenTagForRequest (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__getTimeToExtraChapterExpired (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__getTimeToNotifySeasonChanged (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__getTimeUntilStart (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__isBPTankmanToken (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onConfigChanged (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onNotifyExtraChapterExpired (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onNotifySeasonChanged (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onOffersStateChanged (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onOffersUpdated (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onResponse (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onSyncCompleted (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__onTokensUpdate (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__stop (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__updateChapterToTankmenScreen (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__updateSettingsStorage (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__updateSpecialTankmen (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__updateVoicedTankmenGroupNames (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._BattlePassController__validateOffers (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController._getEvents (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.activateChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.fini (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getChapterConfig (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getChapterIDs (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getChapterIndex (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getChapterState (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getFreePoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getLevelPoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getLevelProgression (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getRewardLogic (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getRewardTypes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getSeasonID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getSeasonNum (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getSingleAward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getState (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getStylesConfig (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.hasExtra (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.init (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isActive (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isBought (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isChapterActive (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isChapterExists (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isCompleted (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isDisabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isExtraChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isFinalLevel (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isHoliday (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isPaused (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isRareLevel (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isValidBattleType (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isVisible (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.onDisconnected (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.onLobbyInited (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.takeAllRewards (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassController — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.game_control.battle_pass_controller.BattlePassController — INHERITS → skeletons.gui.game_control.IBattlePassController (Runtime class __bases__)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassRewardLogic._BattlePassRewardLogic__getChapterFromRewardsToChoose (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassRewardLogic._BattlePassRewardLogic__getValidRewardsToChoose (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassRewardLogic.extendRewards (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassRewardLogic.getChosenStyleChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassRewardLogic.getLeftRewardsCount (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassRewardLogic.getRewardsToChoose (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassRewardLogic.hasActiveFlow (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassRewardLogic.hasRewardToChoose (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassRewardLogic.postClosePreview (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassRewardLogic.postPreviewOpen (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassRewardLogic.postStateEvent (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassRewardLogic.postStringEvent (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassRewardLogic.setChapterForStyle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassRewardLogic.start (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassRewardLogic.startManualFlow (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassRewardLogic.startRewardFlow (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassRewardLogic.stop (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassRewardLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine._BattlePassStateMachine__hasAnyReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine._BattlePassStateMachine__hasChoiceOption (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine._BattlePassStateMachine__hasStyleReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine._BattlePassStateMachine__hasVideo (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine.clearChapterStyle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine.clearManualFlow (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine.clearSelf (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine.configure (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine.extendRewards (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine.getChosenStyleChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine.getLeftRewardsCount (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine.getRewardsData (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine.getRewardsToChoose (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine.hasActiveFlow (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine.hasRewardToChoose (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine.post (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine.removeRewardToChoose (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine.saveRewards (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine.setChapterForStyle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine.setManualFlow (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattlePassStateMachine.stop (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassStateMachine.choice (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassStateMachine.lobby (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassStateMachine.reward (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattlePassStateMachine.video (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattlePassStateMachine — INHERITS → frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gui.game_control.battle_pass_controller.BattlePassState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.BattleRoyaleTopPoints — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattleRoyaleTopPoints._asdict (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattleRoyaleTopPoints — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattleRoyaleTopPoints._make (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattleRoyaleTopPoints — DECLARES_METHOD → gui.game_control.battle_pass_controller.BattleRoyaleTopPoints._replace (Runtime class dictionary)
- gui.game_control.battle_pass_controller.BattleRoyaleTopPoints — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattleRoyaleTopPoints.label (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattleRoyaleTopPoints — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.BattleRoyaleTopPoints.points (Runtime property descriptor)
- gui.game_control.battle_pass_controller.BattleRoyaleTopPoints — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.battle_pass_controller.ChapterState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.battle_pass_controller.EventManager — DECLARES_METHOD → gui.game_control.battle_pass_controller.EventManager.clear (Runtime class dictionary)
- gui.game_control.battle_pass_controller.EventManager — DECLARES_METHOD → gui.game_control.battle_pass_controller.EventManager.register (Runtime class dictionary)
- gui.game_control.battle_pass_controller.EventManager — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.battle_pass_controller.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.EventsHandler — DECLARES_METHOD → gui.game_control.battle_pass_controller.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.game_control.battle_pass_controller.EventsHandler — DECLARES_METHOD → gui.game_control.battle_pass_controller.EventsHandler._getEvents (Runtime class dictionary)
- gui.game_control.battle_pass_controller.EventsHandler — DECLARES_METHOD → gui.game_control.battle_pass_controller.EventsHandler._getListeners (Runtime class dictionary)
- gui.game_control.battle_pass_controller.EventsHandler — DECLARES_METHOD → gui.game_control.battle_pass_controller.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.game_control.battle_pass_controller.EventsHandler — DECLARES_METHOD → gui.game_control.battle_pass_controller.EventsHandler._subscribe (Runtime class dictionary)
- gui.game_control.battle_pass_controller.EventsHandler — DECLARES_METHOD → gui.game_control.battle_pass_controller.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.game_control.battle_pass_controller.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.Event — DECLARES_METHOD → gui.game_control.battle_pass_controller.Event.clear (Runtime class dictionary)
- gui.game_control.battle_pass_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getState (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isActive (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isBought (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isPaused (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isVisible (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — DECLARES_METHOD → gui.game_control.battle_pass_controller.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.battle_pass_controller.IItemsCache — DECLARES_METHOD → gui.game_control.battle_pass_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IItemsCache — DECLARES_METHOD → gui.game_control.battle_pass_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IItemsCache — DECLARES_METHOD → gui.game_control.battle_pass_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IItemsCache — DECLARES_METHOD → gui.game_control.battle_pass_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.battle_pass_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.battle_pass_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.battle_pass_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.battle_pass_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.battle_pass_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.battle_pass_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.fini (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.init (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.start (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.stop (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.battle_pass_controller.IOffersDataProvider.update (Runtime class dictionary)
- gui.game_control.battle_pass_controller.IOffersDataProvider — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.game_control.battle_pass_controller.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.battle_pass_controller.ISettingsCore — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.battle_pass_controller.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.ISpecialSoundCtrl — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISpecialSoundCtrl — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISpecialSoundCtrl — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISpecialSoundCtrl — DECLARES_METHOD → gui.game_control.battle_pass_controller.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- gui.game_control.battle_pass_controller.ISpecialSoundCtrl — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- gui.game_control.battle_pass_controller.ISpecialSoundCtrl — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- gui.game_control.battle_pass_controller.ISpecialSoundCtrl — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.battle_pass_controller.PointsDifference — DECLARES_METHOD → gui.game_control.battle_pass_controller.PointsDifference._asdict (Runtime class dictionary)
- gui.game_control.battle_pass_controller.PointsDifference — DECLARES_METHOD → gui.game_control.battle_pass_controller.PointsDifference._make (Runtime class dictionary)
- gui.game_control.battle_pass_controller.PointsDifference — DECLARES_METHOD → gui.game_control.battle_pass_controller.PointsDifference._replace (Runtime class dictionary)
- gui.game_control.battle_pass_controller.PointsDifference — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.PointsDifference.bonus (Runtime property descriptor)
- gui.game_control.battle_pass_controller.PointsDifference — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.PointsDifference.textID (Runtime property descriptor)
- gui.game_control.battle_pass_controller.PointsDifference — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.PointsDifference.top (Runtime property descriptor)
- gui.game_control.battle_pass_controller.PointsDifference — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.battle_pass_controller.SimpleNotifier — DECLARES_METHOD → gui.game_control.battle_pass_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.battle_pass_controller.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.battle_pass_controller.TankmenEntitlementsCache — DECLARES_METHOD → gui.game_control.battle_pass_controller.TankmenEntitlementsCache._TankmenEntitlementsCache__createEntitlementFromResponse (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TankmenEntitlementsCache — DECLARES_METHOD → gui.game_control.battle_pass_controller.TankmenEntitlementsCache._TankmenEntitlementsCache__createFilter (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TankmenEntitlementsCache — DECLARES_METHOD → gui.game_control.battle_pass_controller.TankmenEntitlementsCache._TankmenEntitlementsCache__createFilterByTags (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TankmenEntitlementsCache — DECLARES_METHOD → gui.game_control.battle_pass_controller.TankmenEntitlementsCache._TankmenEntitlementsCache__request (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TankmenEntitlementsCache — DECLARES_METHOD → gui.game_control.battle_pass_controller.TankmenEntitlementsCache.clear (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TankmenEntitlementsCache — DECLARES_METHOD → gui.game_control.battle_pass_controller.TankmenEntitlementsCache.getBalance (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TankmenEntitlementsCache — DECLARES_METHOD → gui.game_control.battle_pass_controller.TankmenEntitlementsCache.update (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TankmenEntitlementsCache — DECLARES_METHOD → gui.game_control.battle_pass_controller.TankmenEntitlementsCache.updateWithDelay (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TankmenEntitlementsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.TopPoints — DECLARES_METHOD → gui.game_control.battle_pass_controller.TopPoints._asdict (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TopPoints — DECLARES_METHOD → gui.game_control.battle_pass_controller.TopPoints._make (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TopPoints — DECLARES_METHOD → gui.game_control.battle_pass_controller.TopPoints._replace (Runtime class dictionary)
- gui.game_control.battle_pass_controller.TopPoints — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.TopPoints.label (Runtime property descriptor)
- gui.game_control.battle_pass_controller.TopPoints — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.TopPoints.losePoint (Runtime property descriptor)
- gui.game_control.battle_pass_controller.TopPoints — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.TopPoints.winPoint (Runtime property descriptor)
- gui.game_control.battle_pass_controller.TopPoints — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.battle_pass_controller.groupby — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller.range — DECLARES_METHOD → gui.game_control.battle_pass_controller.range._newrange__getitem_slice (Runtime class dictionary)
- gui.game_control.battle_pass_controller.range — DECLARES_METHOD → gui.game_control.battle_pass_controller.range.count (Runtime class dictionary)
- gui.game_control.battle_pass_controller.range — DECLARES_METHOD → gui.game_control.battle_pass_controller.range.index (Runtime class dictionary)
- gui.game_control.battle_pass_controller.range — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.range.start (Runtime property descriptor)
- gui.game_control.battle_pass_controller.range — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.range.step (Runtime property descriptor)
- gui.game_control.battle_pass_controller.range — DECLARES_PROPERTY → gui.game_control.battle_pass_controller.range.stop (Runtime property descriptor)
- gui.game_control.battle_pass_controller.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.game_control.battle_pass_controller.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.battle_pass_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.battle_pass_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.battle_pass_controller — IMPORTS → bisect (Runtime module namespace reference)
- gui.game_control.battle_pass_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.battle_pass_controller — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.game_control.battle_pass_controller — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.battle_pass_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:43Z | runtime_introspection | Read-only REPL inventory: 528 symbols and 502 relationships.

# web.web_client_api.battle_pass runtime API

- Module: web.web_client_api.battle_pass
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:12Z
- Symbols: 131
- Resources: 0

## Runtime symbols

### web.web_client_api.battle_pass

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "BattlePassWebApi", 
    "BattlePassWebApiMixin", 
    "EVENT_BUS_SCOPE", 
    "Field", 
    "IBattlePassController", 
    "R", 
    "W2CSchema", 
    "WebCommandException", 
    "_R_VIEWS", 
    "_ShowViewSchema", 
    "_VIEWS_COMMANDS", 
    "_VIEWS_IDS", 
    "_isValidChapterID", 
    "_isValidTankman", 
    "_isValidViewID", 
    "_logger", 
    "absolute_import", 
    "basestring", 
    "chain", 
    "dependency", 
    "events", 
    "formatBattlePassInfo", 
    "g_eventBus", 
    "logging", 
    "showBattlePass", 
    "showBattlePassTankmenVoiceover", 
    "showShop", 
    "viewitems", 
    "w2c", 
    "w2capi"
  ]
}

### web.web_client_api.battle_pass.BattlePassWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassWebApi__battlePass", 
    "_BattlePassWebApi__getTankmenScreenID", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "finishBattlePassPurchase", 
    "getHandlers", 
    "handleGetInfo", 
    "handleShowView", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.battle_pass.BattlePassWebApi._BattlePassWebApi__getTankmenScreenID

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.BattlePassWebApi"
}

### web.web_client_api.battle_pass.BattlePassWebApi.finishBattlePassPurchase

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.BattlePassWebApi"
}

### web.web_client_api.battle_pass.BattlePassWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.BattlePassWebApi"
}

### web.web_client_api.battle_pass.BattlePassWebApi.handleGetInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.BattlePassWebApi"
}

### web.web_client_api.battle_pass.BattlePassWebApi.handleShowView

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.BattlePassWebApi"
}

### web.web_client_api.battle_pass.BattlePassWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "openBattlePassMainProgression", 
    "openBattlePassMainWithBuy", 
    "openBattlePassMainWithBuyLevels"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.battle_pass.BattlePassWebApiMixin.openBattlePassMainProgression

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.BattlePassWebApiMixin"
}

### web.web_client_api.battle_pass.BattlePassWebApiMixin.openBattlePassMainWithBuy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.BattlePassWebApiMixin"
}

### web.web_client_api.battle_pass.BattlePassWebApiMixin.openBattlePassMainWithBuyLevels

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.BattlePassWebApiMixin"
}

### web.web_client_api.battle_pass.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.battle_pass.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.battle_pass.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.Field"
}

### web.web_client_api.battle_pass.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.Field"
}

### web.web_client_api.battle_pass.IBattlePassController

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

### web.web_client_api.battle_pass.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.battle_pass.IBattlePassController"
}

### web.web_client_api.battle_pass.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.battle_pass.WebCommandException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### web.web_client_api.battle_pass._ShowViewSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "chapter_id", 
    "id", 
    "tankman"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.battle_pass._isValidChapterID

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.battle_pass._isValidTankman

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.battle_pass._isValidViewID

- Kind: function
- Signature: (_, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.battle_pass._logger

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

### web.web_client_api.battle_pass.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.battle_pass.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.battle_pass.formatBattlePassInfo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.battle_pass.showBattlePass

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.battle_pass.showBattlePassTankmenVoiceover

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.battle_pass.showShop

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.battle_pass.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.battle_pass.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.battle_pass.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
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

- web.web_client_api.battle_pass.BattlePassWebApiMixin — DECLARES_METHOD → web.web_client_api.battle_pass.BattlePassWebApiMixin.openBattlePassMainProgression (Runtime class dictionary)
- web.web_client_api.battle_pass.BattlePassWebApiMixin — DECLARES_METHOD → web.web_client_api.battle_pass.BattlePassWebApiMixin.openBattlePassMainWithBuy (Runtime class dictionary)
- web.web_client_api.battle_pass.BattlePassWebApiMixin — DECLARES_METHOD → web.web_client_api.battle_pass.BattlePassWebApiMixin.openBattlePassMainWithBuyLevels (Runtime class dictionary)
- web.web_client_api.battle_pass.BattlePassWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.battle_pass.BattlePassWebApi — DECLARES_METHOD → web.web_client_api.battle_pass.BattlePassWebApi._BattlePassWebApi__getTankmenScreenID (Runtime class dictionary)
- web.web_client_api.battle_pass.BattlePassWebApi — DECLARES_METHOD → web.web_client_api.battle_pass.BattlePassWebApi.finishBattlePassPurchase (Runtime class dictionary)
- web.web_client_api.battle_pass.BattlePassWebApi — DECLARES_METHOD → web.web_client_api.battle_pass.BattlePassWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.battle_pass.BattlePassWebApi — DECLARES_METHOD → web.web_client_api.battle_pass.BattlePassWebApi.handleGetInfo (Runtime class dictionary)
- web.web_client_api.battle_pass.BattlePassWebApi — DECLARES_METHOD → web.web_client_api.battle_pass.BattlePassWebApi.handleShowView (Runtime class dictionary)
- web.web_client_api.battle_pass.BattlePassWebApi — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.battle_pass.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.battle_pass.Field — DECLARES_METHOD → web.web_client_api.battle_pass.Field.hasType (Runtime class dictionary)
- web.web_client_api.battle_pass.Field — DECLARES_METHOD → web.web_client_api.battle_pass.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.battle_pass.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.activateChapter (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getChapterConfig (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getChapterIDs (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getChapterIndex (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getChapterState (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getFreePoints (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getLevelPoints (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getLevelProgression (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getRewardLogic (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getRewardTypes (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getSeasonID (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getSeasonNum (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getSingleAward (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getState (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getStylesConfig (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.hasExtra (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isActive (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isBought (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isChapterActive (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isChapterExists (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isCompleted (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isDisabled (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isEnabled (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isExtraChapter (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isFinalLevel (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isHoliday (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isPaused (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isRareLevel (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isValidBattleType (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isVisible (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.takeAllRewards (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.web_client_api.battle_pass.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- web.web_client_api.battle_pass.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.battle_pass.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.battle_pass.WebCommandException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- web.web_client_api.battle_pass._ShowViewSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.battle_pass.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.battle_pass.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.battle_pass — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- web.web_client_api.battle_pass — IMPORTS → gui.shared.events (Runtime module namespace reference)
- web.web_client_api.battle_pass — IMPORTS → helpers.dependency (Runtime module namespace reference)
- web.web_client_api.battle_pass — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:12Z | runtime_introspection | Read-only REPL inventory: 131 symbols and 123 relationships.

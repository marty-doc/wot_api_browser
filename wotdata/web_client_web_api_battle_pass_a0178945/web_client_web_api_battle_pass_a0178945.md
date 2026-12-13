# web.client_web_api.battle_pass runtime API

- Module: web.client_web_api.battle_pass
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:09Z
- Symbols: 123
- Resources: 0

## Runtime symbols

### web.client_web_api.battle_pass

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BattlePassEventHandler", 
    "C2WHandler", 
    "EventsHandler", 
    "IBattlePassController", 
    "absolute_import", 
    "c2w", 
    "dependency", 
    "formatBattlePassInfo"
  ]
}

### web.client_web_api.battle_pass.BattlePassEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattlePassEventHandler__battlePass", 
    "_BattlePassEventHandler__sendInfo", 
    "_getEvents", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler", 
    "helpers.events_handler.EventsHandler"
  ]
}

### web.client_web_api.battle_pass.BattlePassEventHandler._BattlePassEventHandler__sendInfo

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.BattlePassEventHandler"
}

### web.client_web_api.battle_pass.BattlePassEventHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.BattlePassEventHandler"
}

### web.client_web_api.battle_pass.BattlePassEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.BattlePassEventHandler"
}

### web.client_web_api.battle_pass.BattlePassEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.BattlePassEventHandler"
}

### web.client_web_api.battle_pass.C2WHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.client_web_api.battle_pass.C2WHandler._C2WHandler__cachePrevious

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.C2WHandler"
}

### web.client_web_api.battle_pass.C2WHandler._C2WHandler__hashedEvent

- Kind: method
- Signature: (webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.C2WHandler"
}

### web.client_web_api.battle_pass.C2WHandler._C2WHandler__isDuplicate

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.C2WHandler"
}

### web.client_web_api.battle_pass.C2WHandler._sendWebEvent

- Kind: method
- Signature: (self, webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.C2WHandler"
}

### web.client_web_api.battle_pass.C2WHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.C2WHandler"
}

### web.client_web_api.battle_pass.C2WHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.C2WHandler"
}

### web.client_web_api.battle_pass.C2WHandler.preventIdentical

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.battle_pass.C2WHandler"
}

### web.client_web_api.battle_pass.EventsHandler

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

### web.client_web_api.battle_pass.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.EventsHandler"
}

### web.client_web_api.battle_pass.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.EventsHandler"
}

### web.client_web_api.battle_pass.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.EventsHandler"
}

### web.client_web_api.battle_pass.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.EventsHandler"
}

### web.client_web_api.battle_pass.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.EventsHandler"
}

### web.client_web_api.battle_pass.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.EventsHandler"
}

### web.client_web_api.battle_pass.IBattlePassController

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

### web.client_web_api.battle_pass.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController"
}

### web.client_web_api.battle_pass.c2w

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.client_web_api.battle_pass.formatBattlePassInfo

- Kind: function
- Signature: (*args, **kwargs)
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

- web.client_web_api.battle_pass.BattlePassEventHandler — DECLARES_METHOD → web.client_web_api.battle_pass.BattlePassEventHandler._BattlePassEventHandler__sendInfo (Runtime class dictionary)
- web.client_web_api.battle_pass.BattlePassEventHandler — DECLARES_METHOD → web.client_web_api.battle_pass.BattlePassEventHandler._getEvents (Runtime class dictionary)
- web.client_web_api.battle_pass.BattlePassEventHandler — DECLARES_METHOD → web.client_web_api.battle_pass.BattlePassEventHandler.fini (Runtime class dictionary)
- web.client_web_api.battle_pass.BattlePassEventHandler — DECLARES_METHOD → web.client_web_api.battle_pass.BattlePassEventHandler.init (Runtime class dictionary)
- web.client_web_api.battle_pass.BattlePassEventHandler — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- web.client_web_api.battle_pass.BattlePassEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.battle_pass.C2WHandler — DECLARES_METHOD → web.client_web_api.battle_pass.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.battle_pass.C2WHandler — DECLARES_METHOD → web.client_web_api.battle_pass.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.battle_pass.C2WHandler — DECLARES_METHOD → web.client_web_api.battle_pass.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.battle_pass.C2WHandler — DECLARES_METHOD → web.client_web_api.battle_pass.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.battle_pass.C2WHandler — DECLARES_METHOD → web.client_web_api.battle_pass.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.battle_pass.C2WHandler — DECLARES_METHOD → web.client_web_api.battle_pass.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.battle_pass.C2WHandler — DECLARES_PROPERTY → web.client_web_api.battle_pass.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.battle_pass.C2WHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- web.client_web_api.battle_pass.EventsHandler — DECLARES_METHOD → web.client_web_api.battle_pass.EventsHandler._getCallbacks (Runtime class dictionary)
- web.client_web_api.battle_pass.EventsHandler — DECLARES_METHOD → web.client_web_api.battle_pass.EventsHandler._getEvents (Runtime class dictionary)
- web.client_web_api.battle_pass.EventsHandler — DECLARES_METHOD → web.client_web_api.battle_pass.EventsHandler._getListeners (Runtime class dictionary)
- web.client_web_api.battle_pass.EventsHandler — DECLARES_METHOD → web.client_web_api.battle_pass.EventsHandler._getRestrictions (Runtime class dictionary)
- web.client_web_api.battle_pass.EventsHandler — DECLARES_METHOD → web.client_web_api.battle_pass.EventsHandler._subscribe (Runtime class dictionary)
- web.client_web_api.battle_pass.EventsHandler — DECLARES_METHOD → web.client_web_api.battle_pass.EventsHandler._unsubscribe (Runtime class dictionary)
- web.client_web_api.battle_pass.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.activateChapter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterConfig (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterIDs (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterIndex (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterState (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getFreePoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getLevelPoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getLevelProgression (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getRewardLogic (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getRewardTypes (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSeasonID (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSeasonNum (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSingleAward (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getState (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getStylesConfig (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.hasExtra (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isActive (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isBought (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isChapterActive (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isChapterExists (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isCompleted (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isDisabled (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isEnabled (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isExtraChapter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isFinalLevel (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isHoliday (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isPaused (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isRareLevel (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isValidBattleType (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isVisible (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.takeAllRewards (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.client_web_api.battle_pass — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:09Z | runtime_introspection | Read-only REPL inventory: 123 symbols and 122 relationships.

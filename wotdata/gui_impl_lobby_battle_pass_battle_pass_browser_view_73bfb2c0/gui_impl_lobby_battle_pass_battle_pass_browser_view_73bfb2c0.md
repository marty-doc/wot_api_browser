# gui.impl.lobby.battle_pass.battle_pass_browser_view runtime API

- Module: gui.impl.lobby.battle_pass.battle_pass_browser_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:53:58Z
- Symbols: 139
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_pass.battle_pass_browser_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BattlePassBrowserView", 
    "BattlePassWebApi", 
    "IBattlePassController", 
    "SoundStateWebApi", 
    "WebView", 
    "absolute_import", 
    "dependency", 
    "sound_web_api", 
    "switchHangarOverlaySoundFilter", 
    "ui_web_api", 
    "webApiCollection"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattlePassBrowserView__battlePassController", 
    "_BattlePassBrowserView__onSettingsChange", 
    "_dispose", 
    "_populate", 
    "webHandlers"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebView"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView._BattlePassBrowserView__onSettingsChange

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView.webHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi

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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi._BattlePassWebApi__getTankmenScreenID

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi.finishBattlePassPurchase

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi.handleGetInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi.handleShowView

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController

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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ON_EXIT_STATES", 
    "_soundStateFini", 
    "getHandlers", 
    "setSoundState", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi._soundStateFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi.setSoundState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_WebView__browserCtrl", 
    "_WebView__handleBrowserClose", 
    "_WebView__loadBrowser", 
    "_WebView__loadBrowserAS", 
    "_WebView__showBrowser", 
    "_WebView__updateSkipEscape", 
    "_dispose", 
    "_getUrl", 
    "_onError", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "_refresh", 
    "getBackUrl", 
    "getBrowser", 
    "onCloseBtnClick", 
    "onEscapePress", 
    "onFocusChange", 
    "viewSize", 
    "webHandlers", 
    "webHandlersReplacements"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__handleBrowserClose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__loadBrowser

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__loadBrowserAS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__showBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__updateSkipEscape

- Kind: method
- Signature: (self, skipEscape)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._getUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._onError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.getBackUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.getBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.onCloseBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.onEscapePress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.onFocusChange

- Kind: method
- Signature: (self, hasFocus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.viewSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.webHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.webHandlersReplacements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.switchHangarOverlaySoundFilter

- Kind: function
- Signature: (on=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.webApiCollection

- Kind: function
- Signature: (*apiProviders)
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

- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView._BattlePassBrowserView__onSettingsChange (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView._dispose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView._populate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView.webHandlers (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView — INHERITS → gui.Scaleform.daapi.view.lobby.shared.web_view.WebView (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi._BattlePassWebApi__getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi.finishBattlePassPurchase (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi.getHandlers (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi.handleGetInfo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi.handleShowView (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi._soundStateFini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi.getHandlers (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi.setSoundState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__handleBrowserClose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__loadBrowser (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__loadBrowserAS (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__showBrowser (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__updateSkipEscape (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._dispose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._getUrl (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._onError (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._onRegisterFlashComponent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._onUnregisterFlashComponent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._populate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._refresh (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.getBackUrl (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.getBrowser (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.onCloseBtnClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.onEscapePress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.onFocusChange (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.viewSize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.webHandlers (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.webHandlersReplacements (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — INHERITS → gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_browser_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.battle_pass_browser_view — IMPORTS → web.web_client_api.sound (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.battle_pass_browser_view — IMPORTS → web.web_client_api.ui (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:53:58Z | runtime_introspection | Read-only REPL inventory: 139 symbols and 139 relationships.

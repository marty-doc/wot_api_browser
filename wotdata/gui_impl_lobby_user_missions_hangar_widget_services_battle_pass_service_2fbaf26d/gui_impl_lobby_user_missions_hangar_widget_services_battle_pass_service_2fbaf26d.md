# gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:59Z
- Symbols: 121
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BattlePassService", 
    "Event", 
    "IBattlePassController", 
    "IBattlePassService", 
    "ServiceEvents", 
    "absolute_import", 
    "dependency", 
    "g_prbLoader"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassService__battlePassController", 
    "_isValidBattleTypeForBattlePass", 
    "_onBattlePassEvent", 
    "finalize", 
    "isVisible", 
    "onPrbEntitySwitched", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService", 
    "gui.impl.lobby.user_missions.hangar_widget.services.service_events.ServiceEvents"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService._isValidBattleTypeForBattlePass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService._onBattlePassEvent

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController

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

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "finalize", 
    "isVisible", 
    "onBattlePassChanged", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ServiceEvents__onAccountBecomeNonPlayer", 
    "_ServiceEvents__onLobbyInited", 
    "startListening", 
    "startServiceEvents", 
    "stopListening", 
    "stopServiceEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents._ServiceEvents__onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents._ServiceEvents__onLobbyInited

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents.startServiceEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents"
}

### gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents.stopServiceEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService._isValidBattleTypeForBattlePass (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService._onBattlePassEvent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService — INHERITS → gui.impl.lobby.user_missions.hangar_widget.services.IBattlePassService (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.BattlePassService — INHERITS → gui.impl.lobby.user_missions.hangar_widget.services.service_events.ServiceEvents (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.IBattlePassService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents._ServiceEvents__onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents._ServiceEvents__onLobbyInited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents.startServiceEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents.stopServiceEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service.ServiceEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.battle_pass_service — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:24:59Z | runtime_introspection | Read-only REPL inventory: 121 symbols and 123 relationships.

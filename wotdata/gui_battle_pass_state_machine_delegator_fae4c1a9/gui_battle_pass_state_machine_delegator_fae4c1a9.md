# gui.battle_pass.state_machine.delegator runtime API

- Module: gui.battle_pass.state_machine.delegator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:27Z
- Symbols: 134
- Resources: 0

## Runtime symbols

### gui.battle_pass.state_machine.delegator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BPReason", 
    "BattlePassRewardLogic", 
    "IBattlePassController", 
    "IItemsCache", 
    "StateEvent", 
    "StateMachineEventID", 
    "StringEvent", 
    "absolute_import", 
    "dependency", 
    "separateRewards", 
    "typing"
  ]
}

### gui.battle_pass.state_machine.delegator.BPReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE", 
    "DEFAULT", 
    "INVOICE", 
    "PURCHASE_BATTLE_PASS", 
    "PURCHASE_BATTLE_PASS_LEVELS", 
    "PURCHASE_BATTLE_PASS_MULTIPLE", 
    "PURCHASE_BATTLE_PASS_WITH_LEVELS", 
    "PURCHASE_REASONS", 
    "REASONS_WITH_STARTER_PACK", 
    "SELECT_CHAPTER", 
    "SELECT_REWARD", 
    "STYLE_UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic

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

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic._BattlePassRewardLogic__getChapterFromRewardsToChoose

- Kind: method
- Signature: (rewardsToChoose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic._BattlePassRewardLogic__getValidRewardsToChoose

- Kind: method
- Signature: (self, rewardsToChoose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.extendRewards

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.getChosenStyleChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.getLeftRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.getRewardsToChoose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.hasActiveFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.hasRewardToChoose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postClosePreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postPreviewOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postStateEvent

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postStringEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.setChapterForStyle

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.startManualFlow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.startRewardFlow

- Kind: method
- Signature: (self, rewards, data, packageRewards, starterPack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController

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

### gui.battle_pass.state_machine.delegator.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController"
}

### gui.battle_pass.state_machine.delegator.IItemsCache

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

### gui.battle_pass.state_machine.delegator.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache"
}

### gui.battle_pass.state_machine.delegator.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache"
}

### gui.battle_pass.state_machine.delegator.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache"
}

### gui.battle_pass.state_machine.delegator.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache"
}

### gui.battle_pass.state_machine.delegator.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache"
}

### gui.battle_pass.state_machine.delegator.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache"
}

### gui.battle_pass.state_machine.delegator.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache"
}

### gui.battle_pass.state_machine.delegator.StateEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_StateEvent__arguments", 
    "getArgument"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.state_machine.delegator.StateEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.StateEvent"
}

### gui.battle_pass.state_machine.delegator.StateMachineEventID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLOSE_PREVIEW", 
    "OPEN_PREVIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.state_machine.delegator.StringEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_StringEvent__token", 
    "token"
  ], 
  "bases": [
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

### gui.battle_pass.state_machine.delegator.StringEvent.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.delegator.StringEvent"
}

### gui.battle_pass.state_machine.delegator.separateRewards

- Kind: function
- Signature: (rewards)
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

- gui.battle_pass.state_machine.delegator.BPReason — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic._BattlePassRewardLogic__getChapterFromRewardsToChoose (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic._BattlePassRewardLogic__getValidRewardsToChoose (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.extendRewards (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.getChosenStyleChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.getLeftRewardsCount (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.getRewardsToChoose (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.hasActiveFlow (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.hasRewardToChoose (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postClosePreview (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postPreviewOpen (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postStateEvent (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postStringEvent (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.setChapterForStyle (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.start (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.startManualFlow (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.startRewardFlow (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.stop (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getState (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isActive (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isBought (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isPaused (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isVisible (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator.IItemsCache — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IItemsCache.fini (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IItemsCache — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IItemsCache.init (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IItemsCache — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IItemsCache — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IItemsCache.update (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IItemsCache — DECLARES_PROPERTY → gui.battle_pass.state_machine.delegator.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_pass.state_machine.delegator.IItemsCache — DECLARES_PROPERTY → gui.battle_pass.state_machine.delegator.IItemsCache.items (Runtime property descriptor)
- gui.battle_pass.state_machine.delegator.IItemsCache — DECLARES_PROPERTY → gui.battle_pass.state_machine.delegator.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_pass.state_machine.delegator.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator.StateEvent — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.StateEvent.getArgument (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.StateEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator.StateMachineEventID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator.StringEvent — DECLARES_PROPERTY → gui.battle_pass.state_machine.delegator.StringEvent.token (Runtime property descriptor)
- gui.battle_pass.state_machine.delegator.StringEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_pass.state_machine.delegator — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:27Z | runtime_introspection | Read-only REPL inventory: 134 symbols and 134 relationships.

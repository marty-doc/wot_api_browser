# gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter runtime API

- Module: gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:03Z
- Symbols: 302
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BaseBlockPresenter", 
    "DAILY_QUESTS_CONFIG", 
    "IBattlePassController", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWinbackController", 
    "MainRewardTooltip", 
    "OFFERS_ENABLED_KEY", 
    "OffersState", 
    "R", 
    "RewardProgressBlockModel", 
    "RewardProgressBlockPresenter", 
    "RewardProgressTypes", 
    "SelectableRewardTooltip", 
    "WinBackProgress", 
    "WinBackQuestModel", 
    "absolute_import", 
    "dependency", 
    "getDailyEpicQuestToken", 
    "getDailyMissionsBonusPacker", 
    "getLastWinbackQuestData", 
    "getRewardProgressType", 
    "getSortedWinbackQuests", 
    "getWinbackBonusPacker", 
    "getWinbackCompletedQuestsCount", 
    "getWinbackQuestsData", 
    "getWinbackRewardsTimeLeft", 
    "packQuestBonusModelAndTooltipData", 
    "packWinbackBonusModelAndTooltipData", 
    "showWinbackSelectRewardView", 
    "typing", 
    "visitEventsGUI"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_BaseBlockPresenter__onTabChange", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getTooltipData", 
    "_markQuestsAsVisited", 
    "_onLeaveTab", 
    "_onLoaded", 
    "_onSyncCompleted", 
    "createToolTip", 
    "createToolTipContent", 
    "eventsCache", 
    "gameSession", 
    "isInRequiredTab"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._BaseBlockPresenter__onTabChange

- Kind: method
- Signature: (self, ume)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._markQuestsAsVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._onLeaveTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._onLoaded

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter.isInRequiredTab

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.DAILY_QUESTS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_MainRewardTooltip__updateRewards", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip._MainRewardTooltip__updateRewards

- Kind: method
- Signature: (self, model, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip._onLoading

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.OFFERS_ENABLED_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.OffersState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AVAILABLE", 
    "DISABLED", 
    "NO_OFFERS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "epicQuestProgress", 
    "getEpicQuestProgressType", 
    "getProgressType", 
    "getWinBackProgressType", 
    "setProgressType", 
    "winBackProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.epicQuestProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.getEpicQuestProgressType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.getProgressType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.getWinBackProgressType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.setProgressType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.winBackProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createWinbackQuestModel", 
    "_getEvents", 
    "_getWinbackOffersState", 
    "_markQuestsAsVisited", 
    "_onLoading", 
    "_onServerSettingsChanged", 
    "_onSyncCompleted", 
    "_onTakeAllReward", 
    "_onTakeReward", 
    "_onUpdateBattlePassData", 
    "_onWinbackConfigUpdated", 
    "_updateBattlePassData", 
    "_updateCommonData", 
    "_updateEpicQuestProgress", 
    "_updateModel", 
    "_updateOffersData", 
    "_updateWinbackData", 
    "_updateWinbackQuestProgress", 
    "battlePassController", 
    "createToolTipContent", 
    "eventsCache", 
    "itemsCache", 
    "lobbyContext", 
    "progressType", 
    "viewModel", 
    "winbackController"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._createWinbackQuestModel

- Kind: method
- Signature: (self, questNumber, questData, packer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._getWinbackOffersState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._markQuestsAsVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onServerSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onTakeAllReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onTakeReward

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onUpdateBattlePassData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onWinbackConfigUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateBattlePassData

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateCommonData

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateEpicQuestProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateOffersData

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateWinbackData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateWinbackQuestProgress

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter.progressType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DISABLED", 
    "EPICQUEST", 
    "WINBACK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip._onLoading

- Kind: method
- Signature: (self, level, isDiscount, researchDiscount, purchaseDiscount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getIsBattlePassActive", 
    "getOffersState", 
    "getQuests", 
    "getQuestsType", 
    "getTimeLeftToClaim", 
    "onTakeAllRewards", 
    "onTakeReward", 
    "setIsBattlePassActive", 
    "setOffersState", 
    "setQuests", 
    "setTimeLeftToClaim"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.reward_progress.quest_progress_model.QuestProgressModel"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getIsBattlePassActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getOffersState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getQuestsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getTimeLeftToClaim

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.setIsBattlePassActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.setOffersState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.setQuests

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.setTimeLeftToClaim

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getQuestNumber", 
    "getRewards", 
    "getRewardsType", 
    "setQuestNumber", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.getQuestNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.setQuestNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.getDailyEpicQuestToken

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.getDailyMissionsBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.getLastWinbackQuestData

- Kind: function
- Signature: (sortedQuests, winBackData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.getRewardProgressType

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.getSortedWinbackQuests

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.getWinbackBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.getWinbackCompletedQuestsCount

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.getWinbackQuestsData

- Kind: function
- Signature: (sortedQuests, dailyQuestTokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.getWinbackRewardsTimeLeft

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.packQuestBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.packWinbackBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.showWinbackSelectRewardView

- Kind: function
- Signature: (selectableBonusTokens=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.visitEventsGUI

- Kind: function
- Signature: (events)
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

- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._BaseBlockPresenter__onTabChange (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._getTooltipData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._onLeaveTab (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._onLoaded (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter.isInRequiredTab (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter — INHERITS → gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.BaseBlockPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.getQuestType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isFinished (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip._MainRewardTooltip__updateRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.MainRewardTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.OffersState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.getEpicQuestProgressType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.getProgressType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.getWinBackProgressType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.setProgressType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.epicQuestProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel.winBackProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._createWinbackQuestModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._getWinbackOffersState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onTakeAllReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onTakeReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onUpdateBattlePassData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._onWinbackConfigUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateBattlePassData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateCommonData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateEpicQuestProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateOffersData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateWinbackData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter._updateWinbackQuestProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter.progressType (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressBlockPresenter — INHERITS → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.RewardProgressTypes — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.SelectableRewardTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getIsBattlePassActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getOffersState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getQuestsType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.getTimeLeftToClaim (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.setIsBattlePassActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.setOffersState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.setQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress.setTimeLeftToClaim (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackProgress — INHERITS → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.reward_progress.quest_progress_model.QuestProgressModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.getQuestNumber (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.setQuestNumber (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter.WinBackQuestModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.reward_progress_block_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:03Z | runtime_introspection | Read-only REPL inventory: 302 symbols and 289 relationships.

# gui.impl.lobby.tooltips.carousel_vehicle_tooltip runtime API

- Module: gui.impl.lobby.tooltips.carousel_vehicle_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:56Z
- Symbols: 237
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "CarouselVehicleTooltipModel", 
    "CarouselVehicleTooltipView", 
    "DynamicEconomicsPresenter", 
    "IBattlePassController", 
    "IItemsCache", 
    "IRestBonusController", 
    "IWotPlusController", 
    "MARK_ON_GUN_RECORD", 
    "PRE_QUEUE_RESTRICTION", 
    "R", 
    "ViewComponent", 
    "_logger", 
    "backport", 
    "createSimpleTooltip", 
    "dependency", 
    "fillIntsArray", 
    "fillVehicleMechanicsArray", 
    "getCurrentGrade", 
    "getCurrentProgress", 
    "getSupportedCurrentArenaBonusType", 
    "getTypeUserName", 
    "getUnsuitable2queueTooltip", 
    "getVehiclePrestige", 
    "isFreeXpReserveLimitReached", 
    "isMarkOfMasteryAchieved", 
    "logging", 
    "mapGradeIDToUI", 
    "math", 
    "prbEntityProperty", 
    "setCrewSlots", 
    "time_utils", 
    "toRomanRangeString", 
    "typing"
  ]
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "earnings", 
    "getBpEntityValid", 
    "getEarningsType", 
    "getMechanics", 
    "getMechanicsType", 
    "getServiceRecordsType", 
    "getStateLevel", 
    "getStatisticsType", 
    "getStatus", 
    "serviceRecords", 
    "setBpEntityValid", 
    "setMechanics", 
    "setStateLevel", 
    "setStatus", 
    "statistics"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.earnings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getBpEntityValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getEarningsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getMechanics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getMechanicsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getServiceRecordsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getStateLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getStatisticsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.serviceRecords

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.setBpEntityValid

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.setMechanics

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.setStateLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.setStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.statistics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_CarouselVehicleTooltipView__getCurrentArenaBonusType", 
    "_CarouselVehicleTooltipView__prbEntity", 
    "_CarouselVehicleTooltipView__setEarnings", 
    "_CarouselVehicleTooltipView__setServiceRecords", 
    "_CarouselVehicleTooltipView__setStatistics", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_battlePass", 
    "_getBpProgression", 
    "_getChildComponents", 
    "_getDailyXPFactor", 
    "_getIsBpEntityValid", 
    "_getVehicleStatus", 
    "_itemsCache", 
    "_onLoading", 
    "_restBonusCtrl", 
    "_wotPlusCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__getCurrentArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__setEarnings

- Kind: method
- Signature: (self, earningsModel, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__setServiceRecords

- Kind: method
- Signature: (self, serviceRecordsModel, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__setStatistics

- Kind: method
- Signature: (self, statisticsModel, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getBpProgression

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getDailyXPFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getIsBpEntityValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getVehicleStatus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_DynamicEconomicsPresenter__hangarGuiCtrl", 
    "_DynamicEconomicsPresenter__lobbyContext", 
    "_DynamicEconomicsPresenter__onServerSettingsChanged", 
    "_DynamicEconomicsPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._DynamicEconomicsPresenter__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._DynamicEconomicsPresenter__updateModel

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController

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

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache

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

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "dailyXPFactor", 
    "getActualXPFactor", 
    "getDailyResetTime", 
    "getRestBonusExpiryTime", 
    "getXpFactor", 
    "hasActiveBattleQuest", 
    "isRestBonusQuestID", 
    "onUpdated", 
    "restBonusQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.getActualXPFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.getDailyResetTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.getRestBonusExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.getXpFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.hasActiveBattleQuest

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.isRestBonusQuestID

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.restBonusQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.PRE_QUEUE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BAN_IS_SET", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_NO_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MODE_IS_IN_PREANNOUNCE", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "MODE_SEASON_ENDED", 
    "QUALIFICATION_RESULTS_PROCESSING", 
    "UNDEFINED", 
    "VEHICLE_LIMITS", 
    "VEHICLE_WILL_BE_UNLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent"
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip._logger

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

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.createSimpleTooltip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.fillIntsArray

- Kind: function
- Signature: (numbers, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.fillVehicleMechanicsArray

- Kind: function
- Signature: (mechanicsArray, vehicleItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.getCurrentGrade

- Kind: function
- Signature: (currentLvl, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.getCurrentProgress

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.getSupportedCurrentArenaBonusType

- Kind: function
- Signature: (queueType=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.getTypeUserName

- Kind: function
- Signature: (vehType, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.getUnsuitable2queueTooltip

- Kind: function
- Signature: (parent, event, validationResult, resPath, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.getVehiclePrestige

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.isFreeXpReserveLimitReached

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.isMarkOfMasteryAchieved

- Kind: function
- Signature: (markOfMasterVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.mapGradeIDToUI

- Kind: function
- Signature: (gradeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.setCrewSlots

- Kind: function
- Signature: (slots, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tooltips.carousel_vehicle_tooltip.toRomanRangeString

- Kind: function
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

- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getBpEntityValid (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getEarningsType (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getMechanics (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getMechanicsType (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getServiceRecordsType (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getStateLevel (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getStatisticsType (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.getStatus (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.setBpEntityValid (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.setMechanics (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.setStateLevel (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.setStatus (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel — DECLARES_PROPERTY → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.earnings (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel — DECLARES_PROPERTY → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.serviceRecords (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel — DECLARES_PROPERTY → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel.statistics (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__getCurrentArenaBonusType (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__setEarnings (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__setServiceRecords (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__setStatistics (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getBpProgression (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getDailyXPFactor (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getIsBpEntityValid (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._getVehicleStatus (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView — DECLARES_PROPERTY → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView._CarouselVehicleTooltipView__prbEntity (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView — DECLARES_PROPERTY → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._DynamicEconomicsPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._DynamicEconomicsPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter — DECLARES_PROPERTY → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.DynamicEconomicsPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.getActualXPFactor (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.getDailyResetTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.getRestBonusExpiryTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.getXpFactor (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.hasActiveBattleQuest (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.isRestBonusQuestID (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController — DECLARES_PROPERTY → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController — DECLARES_PROPERTY → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController.restBonusQuests (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IRestBonusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.PRE_QUEUE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_METHOD → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip — IMPORTS → math (Runtime module namespace reference)
- gui.impl.lobby.tooltips.carousel_vehicle_tooltip — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:24:56Z | runtime_introspection | Read-only REPL inventory: 237 symbols and 229 relationships.

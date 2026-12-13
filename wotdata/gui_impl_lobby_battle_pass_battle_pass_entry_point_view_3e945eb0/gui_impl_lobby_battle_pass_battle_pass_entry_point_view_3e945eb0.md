# gui.impl.lobby.battle_pass.battle_pass_entry_point_view runtime API

- Module: gui.impl.lobby.battle_pass.battle_pass_entry_point_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:07Z
- Symbols: 182
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BaseBattlePassEntryPointView", 
    "CurrencyBP", 
    "EVENT_BUS_SCOPE", 
    "EventsHandler", 
    "FULL_PROGRESS", 
    "IBattlePassController", 
    "IGlobalListener", 
    "IItemsCache", 
    "ISettingsCore", 
    "R", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_prbLoader", 
    "getSupportedCurrentArenaBonusType", 
    "isPostProgressionChapter", 
    "showBattlePass"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_BaseBattlePassEntryPointView__battlePass", 
    "_BaseBattlePassEntryPointView__itemsCache", 
    "_BaseBattlePassEntryPointView__onAwardViewClose", 
    "_BaseBattlePassEntryPointView__settingsCore", 
    "_addListeners", 
    "_getCurrentArenaBonusType", 
    "_getEvents", 
    "_getListeners", 
    "_getNotChosenRewardCount", 
    "_getQueueType", 
    "_getTooltip", 
    "_onChapterChanged", 
    "_onClick", 
    "_onOffersUpdated", 
    "_onPointsUpdated", 
    "_removeListeners", 
    "_start", 
    "_stop", 
    "_updateData", 
    "battlePassState", 
    "chapterID", 
    "currentLevel", 
    "cycle", 
    "freePoints", 
    "hasExtra", 
    "isBought", 
    "isChapterChosen", 
    "isCompleted", 
    "isHoliday", 
    "isPaused", 
    "isPostProgressionActive", 
    "level", 
    "onPrbEntitySwitched", 
    "progress", 
    "seasonNum"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._BaseBattlePassEntryPointView__onAwardViewClose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getCurrentArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._onChapterChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._onOffersUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._onPointsUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._updateData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.battlePassState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.chapterID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.currentLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.cycle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.freePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.hasExtra

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isBought

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isChapterChosen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isHoliday

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isPaused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.seasonNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.CurrencyBP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BIT", 
    "TALER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EVENT_BUS_SCOPE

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

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler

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

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.FULL_PROGRESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController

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

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache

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

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore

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

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore"
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.getSupportedCurrentArenaBonusType

- Kind: function
- Signature: (queueType=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.isPostProgressionChapter

- Kind: function
- Signature: (chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.battle_pass_entry_point_view.showBattlePass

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

- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._BaseBattlePassEntryPointView__onAwardViewClose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._addListeners (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getCurrentArenaBonusType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getQueueType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._getTooltip (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._onChapterChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._onClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._onOffersUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._onPointsUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._start (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._stop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView._updateData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.battlePassState (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.chapterID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.currentLevel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.cycle (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.freePoints (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.hasExtra (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isBought (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isChapterChosen (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isCompleted (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isHoliday (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isPaused (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.level (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.progress (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView.seasonNum (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.CurrencyBP — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.battle_pass_entry_point_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:53:59Z | runtime_introspection | Read-only REPL inventory: 182 symbols and 184 relationships.

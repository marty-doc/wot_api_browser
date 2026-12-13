# gui.impl.lobby.battle_pass.holiday_final_view runtime API

- Module: gui.impl.lobby.battle_pass.holiday_final_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:08Z
- Symbols: 205
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_pass.holiday_final_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BattlePassAwardsManager", 
    "BattlePassConsts", 
    "BattlePassTankmenSource", 
    "ChapterState", 
    "ChapterStates", 
    "EVENT_BUS_SCOPE", 
    "FinalReward", 
    "FinalRewardTypes", 
    "HolidayFinalPresenter", 
    "HolidayFinalViewModel", 
    "IBattlePassController", 
    "IItemsCache", 
    "R", 
    "TYPE_CHECKING", 
    "ViewComponent", 
    "_CHAPTER_STATES", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "getAllFinalRewards", 
    "getReceivedTankmenCount", 
    "getTankmenShopPackages", 
    "getVehicleInfoForChapter", 
    "isSeasonEndingSoon", 
    "logging", 
    "packBonusModelAndTooltipData", 
    "replaceNoneKwargsModel", 
    "selectVehicleInHangar", 
    "showBattlePassTankmenVoiceover", 
    "showFinalRewardPreviewBattlePassState", 
    "showHangar", 
    "viewitems"
  ]
}

### gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager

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

### gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.composeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager"
}

### gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.getBigIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager"
}

### gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.hideInvisible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager"
}

### gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.init

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager"
}

### gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.sortBonuses

- Kind: method
- Signature: (cls, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager"
}

### gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.uniteTokenBonuses

- Kind: method
- Signature: (cls, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager"
}

### gui.impl.lobby.battle_pass.holiday_final_view.BattlePassConsts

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

### gui.impl.lobby.battle_pass.holiday_final_view.BattlePassTankmenSource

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

### gui.impl.lobby.battle_pass.holiday_final_view.ChapterState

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

### gui.impl.lobby.battle_pass.holiday_final_view.ChapterStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "NOTSTARTED", 
    "PAUSED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.battle_pass.holiday_final_view.EVENT_BUS_SCOPE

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

### gui.impl.lobby.battle_pass.holiday_final_view.FinalReward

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

### gui.impl.lobby.battle_pass.holiday_final_view.FinalRewardTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "STYLE", 
    "TANKMAN", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_HolidayFinalPresenter__battlePass", 
    "_HolidayFinalPresenter__fillModel", 
    "_HolidayFinalPresenter__getFinalRewardType", 
    "_HolidayFinalPresenter__getRewards", 
    "_HolidayFinalPresenter__isTankmenReceived", 
    "_HolidayFinalPresenter__itemsCache", 
    "_HolidayFinalPresenter__onAwardViewClose", 
    "_HolidayFinalPresenter__onBattlePassSettingsChanged", 
    "_HolidayFinalPresenter__onPreview", 
    "_HolidayFinalPresenter__setChapter", 
    "_HolidayFinalPresenter__showHangar", 
    "_HolidayFinalPresenter__showRewards", 
    "_HolidayFinalPresenter__showTankmen", 
    "_HolidayFinalPresenter__takeAllRewards", 
    "_HolidayFinalPresenter__update", 
    "_HolidayFinalPresenter__updateDetailRewards", 
    "_HolidayFinalPresenter__updateRewardChoice", 
    "_HolidayFinalPresenter__updateState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "getTooltipData", 
    "updateInitialData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__getFinalRewardType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__isTankmenReceived

- Kind: method
- Signature: (self, shopPackages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__onAwardViewClose

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__onBattlePassSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__onPreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__setChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__showHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__showRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__showTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__updateDetailRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__updateRewardChoice

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter.updateInitialData

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "BUY_STATE", 
    "FINAL_STATE", 
    "REWARDS_STATE", 
    "SELECTABLE_REWARDS_STATE", 
    "TANKMEN_STATE", 
    "_initialize", 
    "awardsWidget", 
    "getAwardsWidgetType", 
    "getChapterID", 
    "getChapterState", 
    "getCurrentLevel", 
    "getFinalRewardType", 
    "getIsChooseRewardsEnabled", 
    "getIsSeasonEndingSoon", 
    "getNotChosenRewardCount", 
    "getRewardsType", 
    "getState", 
    "onClose", 
    "onPreviewVehicle", 
    "onTakeRewardsClick", 
    "rewards", 
    "setChapterID", 
    "setChapterState", 
    "setCurrentLevel", 
    "setFinalRewardType", 
    "setIsChooseRewardsEnabled", 
    "setIsSeasonEndingSoon", 
    "setNotChosenRewardCount", 
    "setState", 
    "showHangar", 
    "showTankmen"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.awardsWidget

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getAwardsWidgetType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getChapterState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getFinalRewardType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getIsChooseRewardsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getIsSeasonEndingSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.rewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setChapterID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setChapterState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setCurrentLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setFinalRewardType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setIsChooseRewardsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setIsSeasonEndingSoon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setNotChosenRewardCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController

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

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache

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

### gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.holiday_final_view.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent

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

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.holiday_final_view._logger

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

### gui.impl.lobby.battle_pass.holiday_final_view.getAllFinalRewards

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.holiday_final_view.getReceivedTankmenCount

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.holiday_final_view.getTankmenShopPackages

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.holiday_final_view.getVehicleInfoForChapter

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.holiday_final_view.isSeasonEndingSoon

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.holiday_final_view.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.holiday_final_view.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.holiday_final_view.selectVehicleInHangar

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.holiday_final_view.showBattlePassTankmenVoiceover

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.holiday_final_view.showFinalRewardPreviewBattlePassState

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.holiday_final_view.showHangar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.holiday_final_view.viewitems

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

- gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.composeBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.getBigIcon (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.hideInvisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.sortBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager.uniteTokenBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.BattlePassAwardsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.BattlePassConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.BattlePassTankmenSource — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.ChapterStates — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.ChapterState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.FinalRewardTypes — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.FinalReward — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.FinalReward — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__fillModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__getFinalRewardType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__getRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__isTankmenReceived (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__onAwardViewClose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__onBattlePassSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__onPreview (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__setChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__showHangar (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__showRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__showTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__updateDetailRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__updateRewardChoice (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._HolidayFinalPresenter__updateState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter.updateInitialData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getAwardsWidgetType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getFinalRewardType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getIsChooseRewardsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getIsSeasonEndingSoon (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setFinalRewardType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setIsChooseRewardsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setIsSeasonEndingSoon (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.setState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.awardsWidget (Runtime property descriptor)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel.rewards (Runtime property descriptor)
- gui.impl.lobby.battle_pass.holiday_final_view.HolidayFinalViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_pass.holiday_final_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_pass.holiday_final_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.holiday_final_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_pass.holiday_final_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.holiday_final_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.holiday_final_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:00Z | runtime_introspection | Read-only REPL inventory: 205 symbols and 195 relationships.

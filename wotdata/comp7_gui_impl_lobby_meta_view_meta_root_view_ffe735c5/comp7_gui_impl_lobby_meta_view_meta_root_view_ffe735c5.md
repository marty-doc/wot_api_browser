# comp7.gui.impl.lobby.meta_view.meta_root_view runtime API

- Module: comp7.gui.impl.lobby.meta_view.meta_root_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:51Z
- Symbols: 392
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.meta_view.meta_root_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "BaseStateObserver", 
    "COMP7_TOOLTIPS", 
    "Comp7SelectableRewardManager", 
    "IComp7Controller", 
    "IComp7ShopController", 
    "IGuiLoader", 
    "IOffersDataProvider", 
    "LeaderboardPage", 
    "MetaRootView", 
    "MetaRootViews", 
    "ProgressionPage", 
    "R", 
    "RankRewardsPage", 
    "RootViewModel", 
    "SeasonName", 
    "SeasonState", 
    "ShopControllerStatus", 
    "ShopPage", 
    "TabModel", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "WeeklyQuestsPage", 
    "YearState", 
    "YearlyRewardsPage", 
    "YearlyStatisticsPage", 
    "_logger", 
    "absolute_import", 
    "args2params", 
    "comp7_core_model_helpers", 
    "createTooltipData", 
    "dependency", 
    "findFirst", 
    "g_eventDispatcher", 
    "getComp7MetaSoundSpace", 
    "getLobbyStateMachine", 
    "hasUnseenProduct", 
    "logging", 
    "playComp7MetaViewTabSound", 
    "showComp7AllRewardsSelectionWindow", 
    "showComp7MetaRootTab", 
    "showHangar", 
    "typing", 
    "visitor"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.COMP7_TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_CALENDAR_DAY_INFO", 
    "COMP7_GIFT_TOKEN", 
    "COMP7_LOBBY_SET", 
    "COMP7_ROLE_SKILL_LOBBY_TOOLTIP", 
    "COMP7_SELECTABLE_REWARD", 
    "COMP7_SELECTOR_INFO", 
    "COMP7_SELECTOR_UNAVAILABLE_INFO", 
    "TOURNAMENT_COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "TRAINING_COMP7_BATTLE_RESULTS_RATING_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7SelectableRewardManager__getTokenGiftCount", 
    "_FEATURE", 
    "_offersDataProvider", 
    "getBonusOfferToken", 
    "getGiftCount", 
    "getGiftCountPerToken", 
    "getTabTooltipData"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount

- Kind: method
- Signature: (cls, token, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager.getBonusOfferToken

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager.getGiftCount

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager.getGiftCountPerToken

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager.getTabTooltipData

- Kind: method
- Signature: (cls, selectableBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "buyProduct", 
    "getProducts", 
    "hasNewDiscounts", 
    "hasNewProducts", 
    "isShopEnabled", 
    "onDataUpdated", 
    "onShopStateChanged", 
    "validateCachedProducts"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.buyProduct

- Kind: method
- Signature: (self, productCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.getProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.hasNewDiscounts

- Kind: method
- Signature: (self, newRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.hasNewProducts

- Kind: method
- Signature: (self, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.isShopEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.validateCachedProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider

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

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_LeaderboardPage__comp7Controller", 
    "_LeaderboardPage__connectionMgr", 
    "_LeaderboardPage__elitePosition", 
    "_LeaderboardPage__getRecordModel", 
    "_LeaderboardPage__getTableRecords", 
    "_LeaderboardPage__isResultExpected", 
    "_LeaderboardPage__lastUpdateTime", 
    "_LeaderboardPage__loadingStateManager", 
    "_LeaderboardPage__onRanksConfigChanged", 
    "_LeaderboardPage__onRefresh", 
    "_LeaderboardPage__requestRecords", 
    "_LeaderboardPage__requestedPageData", 
    "_LeaderboardPage__updateCommonRemoteData", 
    "_LeaderboardPage__updateData", 
    "_LeaderboardPage__updatePersonalData", 
    "_LeaderboardPage__updateRecords", 
    "_getEvents", 
    "createContextMenu", 
    "createToolTipContent", 
    "finalize", 
    "initialize", 
    "pageId", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__getRecordModel

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__getTableRecords

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__isResultExpected

- Kind: method
- Signature: (self, generation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__onRanksConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__onRefresh

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__requestRecords

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__updateCommonRemoteData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__updatePersonalData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__updateRecords

- Kind: method
- Signature: (self, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.initialize

- Kind: method
- Signature: (self, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.pageId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MetaRootView__addListeners", 
    "_MetaRootView__clearPages", 
    "_MetaRootView__comp7Controller", 
    "_MetaRootView__comp7ShopController", 
    "_MetaRootView__currentPage", 
    "_MetaRootView__guiLoader", 
    "_MetaRootView__initPages", 
    "_MetaRootView__offersProvider", 
    "_MetaRootView__onClose", 
    "_MetaRootView__onLoadingParams", 
    "_MetaRootView__onOfflineStatusUpdated", 
    "_MetaRootView__onScheduleUpdated", 
    "_MetaRootView__onShopDataUpdated", 
    "_MetaRootView__onShopStateChanged", 
    "_MetaRootView__onSideBarTabChanged", 
    "_MetaRootView__onStatusUpdated", 
    "_MetaRootView__onViewStatusChanged", 
    "_MetaRootView__pages", 
    "_MetaRootView__products", 
    "_MetaRootView__removeListeners", 
    "_MetaRootView__tabId", 
    "_MetaRootView__updateTabs", 
    "_MetaRootView__updateWeeklyQuestsClaimRewardsModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createContextMenu", 
    "createToolTip", 
    "createToolTipContent", 
    "getPageById", 
    "isObservingState", 
    "onEnterState", 
    "switchPage", 
    "tabId", 
    "updateTabNotifications", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__clearPages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__currentPage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__initPages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onOfflineStatusUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onScheduleUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onShopDataUpdated

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onShopStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onSideBarTabChanged

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onStatusUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onViewStatusChanged

- Kind: method
- Signature: (self, viewID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__updateTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__updateWeeklyQuestsClaimRewardsModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.getPageById

- Kind: method
- Signature: (self, tabId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.switchPage

- Kind: method
- Signature: (self, tabId, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.tabId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.updateTabNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootViews

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_ProgressionPage__c11n", 
    "_ProgressionPage__comp7Controller", 
    "_ProgressionPage__itemsCache", 
    "_ProgressionPage__onClientUpdated", 
    "_ProgressionPage__onCustomizationProgressShown", 
    "_ProgressionPage__onOpenCustomization", 
    "_ProgressionPage__onOpenVehicleStats", 
    "_ProgressionPage__onProgressionDataUpdate", 
    "_ProgressionPage__onRankRewardsPageOpen", 
    "_ProgressionPage__onRefresh", 
    "_ProgressionPage__onSelectDay", 
    "_ProgressionPage__populateCustomizationTasksModels", 
    "_ProgressionPage__setCurrentScore", 
    "_ProgressionPage__setLeaderBoardAsyncData", 
    "_ProgressionPage__setRanksItems", 
    "_ProgressionPage__updateCustomizationTasks", 
    "_ProgressionPage__updateDailyStats", 
    "_ProgressionPage__updateDailyVehicleStats", 
    "_ProgressionPage__updateData", 
    "_ProgressionPage__updateProgressionData", 
    "_ProgressionPage__updateQualificationData", 
    "_ProgressionPage__updateSeasonStats", 
    "_ProgressionPage__updateSeasonVehicleStats", 
    "_getEvents", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "initialize", 
    "pageId", 
    "ranksConfig", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onCustomizationProgressShown

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onOpenCustomization

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onOpenVehicleStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onProgressionDataUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onRankRewardsPageOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onSelectDay

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__populateCustomizationTasksModels

- Kind: method
- Signature: (self, itemsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__setCurrentScore

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__setLeaderBoardAsyncData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__setRanksItems

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateCustomizationTasks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateDailyStats

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateDailyVehicleStats

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateProgressionData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateQualificationData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateSeasonStats

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateSeasonVehicleStats

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.initialize

- Kind: method
- Signature: (self, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.pageId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.ranksConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_RankRewardsPage__bonusData", 
    "_RankRewardsPage__c11nService", 
    "_RankRewardsPage__comp7Controller", 
    "_RankRewardsPage__eventsCache", 
    "_RankRewardsPage__itemIndex", 
    "_RankRewardsPage__itemsCache", 
    "_RankRewardsPage__onEventsSyncCompleted", 
    "_RankRewardsPage__onPreviewOpen", 
    "_RankRewardsPage__onQualificationStateUpdated", 
    "_RankRewardsPage__onRankUpdated", 
    "_RankRewardsPage__onRanksConfigChanged", 
    "_RankRewardsPage__periodicQuests", 
    "_RankRewardsPage__rankQuests", 
    "_RankRewardsPage__setQualificationState", 
    "_RankRewardsPage__setRank", 
    "_RankRewardsPage__setRankRewards", 
    "_RankRewardsPage__setRanksData", 
    "_RankRewardsPage__setRewards", 
    "_RankRewardsPage__updateQuests", 
    "_getEvents", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "initialize", 
    "itemIndex", 
    "pageId", 
    "ranksConfig", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onEventsSyncCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onPreviewOpen

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onQualificationStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onRankUpdated

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onRanksConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setQualificationState

- Kind: method
- Signature: (self, qualificationModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setRank

- Kind: method
- Signature: (self, itemModel, rank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setRankRewards

- Kind: method
- Signature: (self, itemModel, division)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setRanksData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setRewards

- Kind: method
- Signature: (itemModel, bonusData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__updateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.initialize

- Kind: method
- Signature: (self, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.itemIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.pageId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.ranksConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_initialize", 
    "claimRewardsModel", 
    "getClaimRewardsModelType", 
    "getLeaderboardModelType", 
    "getPageViewId", 
    "getProgressionModelType", 
    "getRankRewardsModelType", 
    "getScheduleInfoType", 
    "getShopModelType", 
    "getSidebarType", 
    "getWeeklyQuestsModelType", 
    "getYearlyRewardsModelType", 
    "getYearlyStatisticsModelType", 
    "leaderboardModel", 
    "onClose", 
    "progressionModel", 
    "rankRewardsModel", 
    "scheduleInfo", 
    "setPageViewId", 
    "shopModel", 
    "sidebar", 
    "weeklyQuestsModel", 
    "yearlyRewardsModel", 
    "yearlyStatisticsModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.claimRewardsModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getClaimRewardsModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getLeaderboardModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getPageViewId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getProgressionModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getRankRewardsModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getScheduleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getShopModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getSidebarType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getWeeklyQuestsModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getYearlyRewardsModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getYearlyStatisticsModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.leaderboardModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.progressionModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.rankRewardsModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.scheduleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.setPageViewId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.shopModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.sidebar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.weeklyQuestsModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.yearlyRewardsModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.yearlyStatisticsModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.SeasonName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.SeasonState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ACTIVE", 
    "DISABLED", 
    "END", 
    "ENDSOON", 
    "JUSTSTARTED", 
    "NOTSTARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopControllerStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DATA_READY", 
    "ERROR", 
    "IDLE", 
    "PENDING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "_ShopPage__BLUR_INTENSITY", 
    "_ShopPage__DEFAULT_PRODUCT_SELECTOR_NAME", 
    "_ShopPage__appLoader", 
    "_ShopPage__blur", 
    "_ShopPage__c11nService", 
    "_ShopPage__checkComparisonBasketState", 
    "_ShopPage__comp7Controller", 
    "_ShopPage__comp7ShopController", 
    "_ShopPage__comparisonBasket", 
    "_ShopPage__currentItemCD", 
    "_ShopPage__currentPreviewStyle", 
    "_ShopPage__currentPreviewVehicle", 
    "_ShopPage__disableBackgroundAlpha", 
    "_ShopPage__getFirstNotPurchasedProduct", 
    "_ShopPage__getStartProductCD", 
    "_ShopPage__goToPreview", 
    "_ShopPage__goToStyle", 
    "_ShopPage__goToVehicle", 
    "_ShopPage__guiItemsFactory", 
    "_ShopPage__hangarSpace", 
    "_ShopPage__hangarVehId", 
    "_ShopPage__hideWaiting", 
    "_ShopPage__isRefferalStateLoaded", 
    "_ShopPage__itemsCache", 
    "_ShopPage__onAddToVehicleCompare", 
    "_ShopPage__onDataUpdated", 
    "_ShopPage__onHeroStateChanged", 
    "_ShopPage__onProductSeen", 
    "_ShopPage__onProductSelect", 
    "_ShopPage__onShopStateChanged", 
    "_ShopPage__onSyncCompleted", 
    "_ShopPage__openPurchaseView", 
    "_ShopPage__openRestoreView", 
    "_ShopPage__processData", 
    "_ShopPage__productCdToCode", 
    "_ShopPage__productItems", 
    "_ShopPage__productSelectorMethods", 
    "_ShopPage__productSetterMethods", 
    "_ShopPage__products", 
    "_ShopPage__requestStatus", 
    "_ShopPage__rotationHelper", 
    "_ShopPage__selectEquipment", 
    "_ShopPage__selectInitialItem", 
    "_ShopPage__selectProduct", 
    "_ShopPage__selectStyle", 
    "_ShopPage__selectVehicle", 
    "_ShopPage__showWaiting", 
    "_ShopPage__sortingKey", 
    "_ShopPage__switchCameraToDefault", 
    "_ShopPage__switchComparisonBasketState", 
    "_ShopPage__switchToErrorState", 
    "_ShopPage__switchToSuccessState", 
    "_ShopPage__switchVehicleToDefault", 
    "_ShopPage__updateData", 
    "_ShopPage__updateProductDiscounts", 
    "_ShopPage__updateProductsData", 
    "_getEvents", 
    "createToolTip", 
    "createToolTipContent", 
    "currentItemCD", 
    "finalize", 
    "initialize", 
    "pageId", 
    "ranksConfig", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__checkComparisonBasketState

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__disableBackgroundAlpha

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__getFirstNotPurchasedProduct

- Kind: method
- Signature: (self, products)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__getStartProductCD

- Kind: method
- Signature: (self, products)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__goToPreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__goToStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__goToVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__hideWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__isRefferalStateLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onAddToVehicleCompare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onDataUpdated

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onHeroStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onProductSeen

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onProductSelect

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onShopStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onSyncCompleted

- Kind: method
- Signature: (self, reason, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__openPurchaseView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__openRestoreView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__processData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectInitialItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectProduct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__showWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__sortingKey

- Kind: method
- Signature: (self, product)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__switchComparisonBasketState

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__switchToErrorState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__switchToSuccessState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__updateData

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__updateProductDiscounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__updateProductsData

- Kind: method
- Signature: (self, shopModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.currentItemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.initialize

- Kind: method
- Signature: (self, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.pageId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.ranksConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getHasNotification", 
    "getId", 
    "setHasNotification", 
    "setId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel.getHasNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel.setHasNotification

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewFlags"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_WeeklyQuestsPage__comp7Controller", 
    "_WeeklyQuestsPage__comp7WeeklyQuestsCtrl", 
    "_WeeklyQuestsPage__getClaimWeeklyRewardButtonState", 
    "_WeeklyQuestsPage__onAnimationEnd", 
    "_WeeklyQuestsPage__onGoToRewardsSelection", 
    "_WeeklyQuestsPage__onWeeklyQuestsUpdated", 
    "_WeeklyQuestsPage__setProgressAnimationToBeShown", 
    "_WeeklyQuestsPage__sliceOffCompletedWeeksExceptLast", 
    "_WeeklyQuestsPage__tooltipDataById", 
    "_WeeklyQuestsPage__updateData", 
    "_WeeklyQuestsPage__updateProgressPointModels", 
    "_WeeklyQuestsPage__updateQuestCardModels", 
    "_WeeklyQuestsPage__updateRewardsInTooltips", 
    "_getEvents", 
    "createToolTip", 
    "finalize", 
    "initialize", 
    "pageId", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__getClaimWeeklyRewardButtonState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__onAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__onGoToRewardsSelection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__onWeeklyQuestsUpdated

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__setProgressAnimationToBeShown

- Kind: method
- Signature: (model, numCompletedBattleQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__sliceOffCompletedWeeksExceptLast

- Kind: method
- Signature: (weeklyQuests, questsPerWeek)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__updateData

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__updateProgressPointModels

- Kind: method
- Signature: (self, tokenQuests, numBattleQuestsToCompleteByTokenQuestIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__updateQuestCardModels

- Kind: method
- Signature: (self, sortedBattleQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__updateRewardsInTooltips

- Kind: method
- Signature: (self, qID, packedBonuses, tooltipsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage.initialize

- Kind: method
- Signature: (self, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "FINISHED", 
    "NOTSTARTED", 
    "OFFSEASON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "_YearlyRewardsPage__areActualSeasonPointsReceived", 
    "_YearlyRewardsPage__bonusData", 
    "_YearlyRewardsPage__c11nService", 
    "_YearlyRewardsPage__comp7Controller", 
    "_YearlyRewardsPage__fillRewards", 
    "_YearlyRewardsPage__getRewardStateForCard", 
    "_YearlyRewardsPage__isYearlyAnimationSeen", 
    "_YearlyRewardsPage__itemsCache", 
    "_YearlyRewardsPage__onConfigChanged", 
    "_YearlyRewardsPage__onEntitlementsUpdated", 
    "_YearlyRewardsPage__onGoToRewardsSelection", 
    "_YearlyRewardsPage__onQualificationStateUpdated", 
    "_YearlyRewardsPage__onRankUpdated", 
    "_YearlyRewardsPage__onRanksConfigChanged", 
    "_YearlyRewardsPage__onRewardsConfigChanged", 
    "_YearlyRewardsPage__onSeasonPointsReloaded", 
    "_YearlyRewardsPage__onSeasonPointsUpdated", 
    "_YearlyRewardsPage__onStylePreviewOpen", 
    "_YearlyRewardsPage__onSyncCompleted", 
    "_YearlyRewardsPage__onVehiclePreviewOpen", 
    "_YearlyRewardsPage__setCardSeasonPoints", 
    "_YearlyRewardsPage__setCardVehicleData", 
    "_YearlyRewardsPage__setCards", 
    "_YearlyRewardsPage__setCommonData", 
    "_YearlyRewardsPage__setInitialAnimationViewed", 
    "_YearlyRewardsPage__setLegendData", 
    "_YearlyRewardsPage__setSeasonData", 
    "_YearlyRewardsPage__setYearlyAnimationSeen", 
    "_YearlyRewardsPage__settingsCore", 
    "_YearlyRewardsPage__showStylePreview", 
    "_YearlyRewardsPage__tooltips", 
    "_YearlyRewardsPage__updateAllData", 
    "_getEvents", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "initialize", 
    "pageId", 
    "ranksConfig", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__areActualSeasonPointsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__fillRewards

- Kind: method
- Signature: (self, cardModel, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__getRewardStateForCard

- Kind: method
- Signature: (self, cardSeasonPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__isYearlyAnimationSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onEntitlementsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onGoToRewardsSelection

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onQualificationStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onRankUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onRanksConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onRewardsConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onSeasonPointsReloaded

- Kind: method
- Signature: (self, isSuccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onSeasonPointsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onStylePreviewOpen

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onSyncCompleted

- Kind: method
- Signature: (self, reason, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onVehiclePreviewOpen

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setCardSeasonPoints

- Kind: method
- Signature: (cardModel, cardSeasonPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setCardVehicleData

- Kind: method
- Signature: (self, model, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setCards

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setCommonData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setInitialAnimationViewed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setLegendData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setSeasonData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setYearlyAnimationSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__showStylePreview

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__updateAllData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.initialize

- Kind: method
- Signature: (self, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.pageId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.ranksConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_YearlyStatisticsPage__comp7Controller", 
    "_YearlyStatisticsPage__fillSeasonCard", 
    "_YearlyStatisticsPage__getBattlesCountValue", 
    "_YearlyStatisticsPage__getRatingValue", 
    "_YearlyStatisticsPage__invalidateCurrentSeasonCard", 
    "_YearlyStatisticsPage__isSeasonPointsReceived", 
    "_YearlyStatisticsPage__itemsCache", 
    "_YearlyStatisticsPage__onDossierReceived", 
    "_YearlyStatisticsPage__onGoToSeasonStatistics", 
    "_YearlyStatisticsPage__onRatingUpdated", 
    "_YearlyStatisticsPage__setPlayerStatistics", 
    "_YearlyStatisticsPage__updateSeasonModels", 
    "_getEvents", 
    "finalize", 
    "initialize", 
    "pageId", 
    "viewModel"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter"
  ]
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__fillSeasonCard

- Kind: method
- Signature: (self, seasonCard, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__getBattlesCountValue

- Kind: method
- Signature: (season, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__getRatingValue

- Kind: method
- Signature: (hasRankReceived, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__invalidateCurrentSeasonCard

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__isSeasonPointsReceived

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__onDossierReceived

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__onGoToSeasonStatistics

- Kind: method
- Signature: (params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__onRatingUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__setPlayerStatistics

- Kind: method
- Signature: (self, seasonStatisticsModel, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__updateSeasonModels

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage.initialize

- Kind: method
- Signature: (self, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage.pageId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.getComp7MetaSoundSpace

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.hasUnseenProduct

- Kind: function
- Signature: (products)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.playComp7MetaViewTabSound

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.showComp7AllRewardsSelectionWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.showComp7MetaRootTab

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.meta_view.meta_root_view.showHangar

- Kind: function
- Signature: ()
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

- comp7.gui.impl.lobby.meta_view.meta_root_view.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.isObservingState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.onEnterState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.onExitState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver.onStateChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.BaseStateObserver — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.COMP7_TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager.getBonusOfferToken (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager.getGiftCount (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager.getGiftCountPerToken (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.Comp7SelectableRewardManager — INHERITS → gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.buyProduct (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.getProducts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.hasNewDiscounts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.hasNewProducts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.validateCachedProducts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController.isShopEnabled (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IComp7ShopController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.formatters (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.layoutManager (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.resourceManager (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.scale (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.systemLocale (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.tutorial (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.uiLogger (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader.windowsManager (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getOffer (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.start (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.stop (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.update (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider.isSynced (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__getRecordModel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__getTableRecords (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__isResultExpected (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__onRanksConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__onRefresh (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__requestRecords (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__updateCommonRemoteData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__updatePersonalData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._LeaderboardPage__updateRecords (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.LeaderboardPage — INHERITS → comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__addListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__clearPages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__initPages (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onOfflineStatusUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onScheduleUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onShopDataUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onShopStateChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onSideBarTabChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onStatusUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__onViewStatusChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__removeListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__updateTabs (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__updateWeeklyQuestsClaimRewardsModel (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.getPageById (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.isObservingState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.onEnterState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.switchPage (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.updateTabNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView._MetaRootView__currentPage (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.MetaRootView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onClientUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onCustomizationProgressShown (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onOpenCustomization (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onOpenVehicleStats (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onProgressionDataUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onRankRewardsPageOpen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onRefresh (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__onSelectDay (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__populateCustomizationTasksModels (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__setCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__setLeaderBoardAsyncData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__setRanksItems (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateCustomizationTasks (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateDailyStats (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateDailyVehicleStats (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateQualificationData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateSeasonStats (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._ProgressionPage__updateSeasonVehicleStats (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.ranksConfig (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ProgressionPage — INHERITS → comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onEventsSyncCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onPreviewOpen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onQualificationStateUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onRankUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__onRanksConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setQualificationState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setRank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setRankRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setRanksData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__setRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._RankRewardsPage__updateQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.itemIndex (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.ranksConfig (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RankRewardsPage — INHERITS → comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getClaimRewardsModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getLeaderboardModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getPageViewId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getProgressionModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getRankRewardsModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getScheduleInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getShopModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getSidebarType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getWeeklyQuestsModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getYearlyRewardsModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.getYearlyStatisticsModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.setPageViewId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.claimRewardsModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.leaderboardModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.progressionModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.rankRewardsModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.scheduleInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.shopModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.sidebar (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.weeklyQuestsModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.yearlyRewardsModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel.yearlyStatisticsModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.RootViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.SeasonName — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.SeasonState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopControllerStatus — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__checkComparisonBasketState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__disableBackgroundAlpha (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__getFirstNotPurchasedProduct (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__getStartProductCD (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__goToPreview (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__goToStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__goToVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__hideWaiting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__isRefferalStateLoaded (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onAddToVehicleCompare (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onDataUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onHeroStateChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onProductSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onProductSelect (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onShopStateChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__onSyncCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__openPurchaseView (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__openRestoreView (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__processData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectInitialItem (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectProduct (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectStyle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__selectVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__showWaiting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__sortingKey (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__switchComparisonBasketState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__switchToErrorState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__switchToSuccessState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__updateProductDiscounts (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._ShopPage__updateProductsData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.currentItemCD (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.ranksConfig (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ShopPage — INHERITS → comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel.getHasNotification (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel.getId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel.setHasNotification (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel.setId (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.TabModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewFlags — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewFlags.getViewType (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.model (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__getClaimWeeklyRewardButtonState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__onAnimationEnd (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__onGoToRewardsSelection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__onWeeklyQuestsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__setProgressAnimationToBeShown (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__sliceOffCompletedWeeksExceptLast (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__updateProgressPointModels (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__updateQuestCardModels (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._WeeklyQuestsPage__updateRewardsInTooltips (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.WeeklyQuestsPage — INHERITS → comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__areActualSeasonPointsReceived (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__fillRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__getRewardStateForCard (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__isYearlyAnimationSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onEntitlementsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onGoToRewardsSelection (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onQualificationStateUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onRankUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onRanksConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onRewardsConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onSeasonPointsReloaded (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onSeasonPointsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onStylePreviewOpen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onSyncCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__onVehiclePreviewOpen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setCardSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setCardVehicleData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setCards (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setCommonData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setInitialAnimationViewed (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setLegendData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setSeasonData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__setYearlyAnimationSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__showStylePreview (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._YearlyRewardsPage__updateAllData (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.ranksConfig (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyRewardsPage — INHERITS → comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__fillSeasonCard (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__getBattlesCountValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__getRatingValue (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__invalidateCurrentSeasonCard (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__isSeasonPointsReceived (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__onDossierReceived (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__onGoToSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__onRatingUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__setPlayerStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._YearlyStatisticsPage__updateSeasonModels (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage.pageId (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.meta_root_view.YearlyStatisticsPage — INHERITS → comp7.gui.impl.lobby.meta_view.pages.PageSubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.meta_root_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.meta_view.meta_root_view — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- comp7.gui.impl.lobby.meta_view.meta_root_view — IMPORTS → comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.meta_root_view — IMPORTS → frameworks_common.state_machine.visitor (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.meta_root_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.meta_root_view — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.meta_root_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:02Z | runtime_introspection | Read-only REPL inventory: 392 symbols and 390 relationships.
- 2026-12-13T12:15:51Z | runtime_introspection | Read-only REPL inventory: 392 symbols and 390 relationships.

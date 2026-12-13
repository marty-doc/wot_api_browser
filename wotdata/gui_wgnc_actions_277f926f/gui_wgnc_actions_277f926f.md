# gui.wgnc.actions runtime API

- Module: gui.wgnc.actions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:08Z
- Symbols: 165
- Resources: 0

## Runtime symbols

### gui.wgnc.actions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "ActionsHolder", 
    "BigWorld", 
    "Callback", 
    "CustomAction", 
    "CustomActionsKeeper", 
    "HangarSoundWebApi", 
    "IBrowserController", 
    "IPromoController", 
    "IRankedBattlesController", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "OpenExternalBrowser", 
    "OpenInternalBrowser", 
    "OpenPromoBrowser", 
    "OpenRankedBrowser", 
    "OpenStrongholdBrowser", 
    "OpenWindow", 
    "PromoLogSourceType", 
    "RANKEDBATTLES_CONSTS", 
    "ReplaceButtons", 
    "ReprInjector", 
    "URLMacros", 
    "WGNC_GUI_TYPE", 
    "WebHandlersContainer", 
    "_Action", 
    "_OpenBrowser", 
    "_getActions4String", 
    "adisp_process", 
    "dependency", 
    "g_wgncEvents", 
    "showStrongholds", 
    "webApiCollection"
  ]
}

### gui.wgnc.actions.ActionsHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ActionsHolder__actions", 
    "clear", 
    "getAction", 
    "hasAction", 
    "hasAllActions", 
    "invoke", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.actions.ActionsHolder.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.ActionsHolder"
}

### gui.wgnc.actions.ActionsHolder.getAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.ActionsHolder"
}

### gui.wgnc.actions.ActionsHolder.hasAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.ActionsHolder"
}

### gui.wgnc.actions.ActionsHolder.hasAllActions

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.ActionsHolder"
}

### gui.wgnc.actions.ActionsHolder.invoke

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.ActionsHolder"
}

### gui.wgnc.actions.ActionsHolder.validate

- Kind: method
- Signature: (self, itemsHolder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.ActionsHolder"
}

### gui.wgnc.actions.Callback

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_isInvoked", 
    "_purge", 
    "doPurge", 
    "invoke"
  ], 
  "bases": [
    "gui.wgnc.actions._Action"
  ]
}

### gui.wgnc.actions.Callback.doPurge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.Callback"
}

### gui.wgnc.actions.Callback.invoke

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.Callback"
}

### gui.wgnc.actions.CustomAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CustomAction__getActor", 
    "invoke"
  ], 
  "bases": [
    "gui.wgnc.actions._Action"
  ]
}

### gui.wgnc.actions.CustomAction._CustomAction__getActor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.CustomAction"
}

### gui.wgnc.actions.CustomAction.invoke

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.CustomAction"
}

### gui.wgnc.actions.CustomActionsKeeper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_CustomActionsKeeper__actions", 
    "getAction", 
    "invoke", 
    "registerAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.actions.CustomActionsKeeper.getAction

- Kind: method
- Signature: (cls, actionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.CustomActionsKeeper"
}

### gui.wgnc.actions.CustomActionsKeeper.invoke

- Kind: method
- Signature: (cls, actor, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.CustomActionsKeeper"
}

### gui.wgnc.actions.CustomActionsKeeper.registerAction

- Kind: method
- Signature: (cls, actionId, actionHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.CustomActionsKeeper"
}

### gui.wgnc.actions.HangarSoundWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_hangarSoundFini", 
    "getHandlers", 
    "hangarSound", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.actions.HangarSoundWebApi._hangarSoundFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.HangarSoundWebApi"
}

### gui.wgnc.actions.HangarSoundWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.HangarSoundWebApi"
}

### gui.wgnc.actions.HangarSoundWebApi.hangarSound

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.HangarSoundWebApi"
}

### gui.wgnc.actions.IBrowserController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addFilterHandler", 
    "delBrowser", 
    "getAllBrowsers", 
    "getBrowser", 
    "load", 
    "onBrowserAdded", 
    "onBrowserDeleted", 
    "removeFilterHandler"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.wgnc.actions.IBrowserController.addFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IBrowserController"
}

### gui.wgnc.actions.IBrowserController.delBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IBrowserController"
}

### gui.wgnc.actions.IBrowserController.getAllBrowsers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IBrowserController"
}

### gui.wgnc.actions.IBrowserController.getBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IBrowserController"
}

### gui.wgnc.actions.IBrowserController.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IBrowserController"
}

### gui.wgnc.actions.IBrowserController.removeFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IBrowserController"
}

### gui.wgnc.actions.IPromoController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "getPromoCount", 
    "getUrlWithAuthParams", 
    "isActive", 
    "isPromoOpen", 
    "isTeaserOpen", 
    "onNewTeaserReceived", 
    "onPromoCountChanged", 
    "onTeaserClosed", 
    "onTeaserShown", 
    "setNewTeaserData", 
    "setUnreadPromoCount", 
    "showFieldPost", 
    "showLastTeaserPromo", 
    "showPromo", 
    "subscribePresenter", 
    "unsubscribePresenter"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.wgnc.actions.IPromoController.getPromoCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

### gui.wgnc.actions.IPromoController.getUrlWithAuthParams

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

### gui.wgnc.actions.IPromoController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

### gui.wgnc.actions.IPromoController.isPromoOpen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgnc.actions.IPromoController"
}

### gui.wgnc.actions.IPromoController.isTeaserOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

### gui.wgnc.actions.IPromoController.setNewTeaserData

- Kind: method
- Signature: (self, teaserData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

### gui.wgnc.actions.IPromoController.setUnreadPromoCount

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

### gui.wgnc.actions.IPromoController.showFieldPost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

### gui.wgnc.actions.IPromoController.showLastTeaserPromo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

### gui.wgnc.actions.IPromoController.showPromo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

### gui.wgnc.actions.IPromoController.subscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

### gui.wgnc.actions.IPromoController.unsubscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IPromoController"
}

### gui.wgnc.actions.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.wgnc.actions.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.IRankedBattlesController"
}

### gui.wgnc.actions.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.wgnc.actions.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.wgnc.actions.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.wgnc.actions.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.wgnc.actions.OpenExternalBrowser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "invoke"
  ], 
  "bases": [
    "gui.wgnc.actions._OpenBrowser"
  ]
}

### gui.wgnc.actions.OpenExternalBrowser.invoke

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.OpenExternalBrowser"
}

### gui.wgnc.actions.OpenInternalBrowser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_browserID", 
    "_doInvoke", 
    "_getHandlers", 
    "_isSolidBorder", 
    "_showRefresh", 
    "_size", 
    "_webHandlerName", 
    "browserCtrl", 
    "invoke"
  ], 
  "bases": [
    "gui.wgnc.actions._OpenBrowser", 
    "gui.wgnc.common.WebHandlersContainer"
  ]
}

### gui.wgnc.actions.OpenInternalBrowser._doInvoke

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.OpenInternalBrowser"
}

### gui.wgnc.actions.OpenInternalBrowser._getHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.OpenInternalBrowser"
}

### gui.wgnc.actions.OpenInternalBrowser.invoke

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.OpenInternalBrowser"
}

### gui.wgnc.actions.OpenPromoBrowser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_doInvoke", 
    "promoCtrl"
  ], 
  "bases": [
    "gui.wgnc.actions.OpenInternalBrowser"
  ]
}

### gui.wgnc.actions.OpenPromoBrowser._doInvoke

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.OpenPromoBrowser"
}

### gui.wgnc.actions.OpenRankedBrowser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_OpenRankedBrowser__rankedController", 
    "_doInvoke"
  ], 
  "bases": [
    "gui.wgnc.actions.OpenInternalBrowser"
  ]
}

### gui.wgnc.actions.OpenRankedBrowser._doInvoke

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.OpenRankedBrowser"
}

### gui.wgnc.actions.OpenStrongholdBrowser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_doInvoke"
  ], 
  "bases": [
    "gui.wgnc.actions.OpenInternalBrowser"
  ]
}

### gui.wgnc.actions.OpenStrongholdBrowser._doInvoke

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.OpenStrongholdBrowser"
}

### gui.wgnc.actions.OpenWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_target", 
    "getTarget", 
    "invoke", 
    "validate"
  ], 
  "bases": [
    "gui.wgnc.actions._Action"
  ]
}

### gui.wgnc.actions.OpenWindow.getTarget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.OpenWindow"
}

### gui.wgnc.actions.OpenWindow.invoke

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.OpenWindow"
}

### gui.wgnc.actions.OpenWindow.validate

- Kind: method
- Signature: (self, itemsHolder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.OpenWindow"
}

### gui.wgnc.actions.PromoLogSourceType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTER_BATTLE", 
    "FIRST_LOGIN", 
    "PRMP", 
    "SSE", 
    "WGNC"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.wgnc.actions.RANKEDBATTLES_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "INTRO_STATE_BEFORE_SEASON", 
    "INTRO_STATE_DISABLED", 
    "INTRO_STATE_NORMAL", 
    "RANKED_BATTLES_INFO_ID", 
    "RANKED_BATTLES_RANKS_ID", 
    "RANKED_BATTLES_RATING_ID", 
    "RANKED_BATTLES_REWARDS_ID", 
    "RANKED_BATTLES_REWARDS_LEAGUES_ID", 
    "RANKED_BATTLES_REWARDS_RANKEDS_ID", 
    "RANKED_BATTLES_REWARDS_YEAR_ID", 
    "RANKED_BATTLES_SHOP_ID", 
    "RANKED_BATTLES_YEAR_RATING_ID", 
    "RANKED_REWARDS_RANK_CURRENT", 
    "RANKED_REWARDS_RANK_LOCKED", 
    "RANKED_REWARDS_RANK_NEXT", 
    "RANKED_REWARDS_RANK_RECEIVED", 
    "RANKED_REWARDS_REWARDS_COUNT_4", 
    "RANKED_REWARDS_REWARDS_COUNT_5", 
    "RANKED_REWARDS_REWARDS_COUNT_7", 
    "RANKED_REWARDS_REWARD_SIZE_BIG", 
    "RANKED_REWARDS_REWARD_SIZE_SMALL", 
    "RANKED_REWARDS_YEAR_BIG", 
    "RANKED_REWARDS_YEAR_LARGE", 
    "RANKED_REWARDS_YEAR_MAIN_AVAILABLE_FOR", 
    "RANKED_REWARDS_YEAR_MEDIUM", 
    "RANKED_REWARDS_YEAR_SMALL", 
    "STATUS_ID_CURRENT", 
    "STATUS_ID_DONE", 
    "STATUS_ID_LOCK", 
    "WIDGET_MEDIUM_WIDTH", 
    "WIDGET_SMALL_WIDTH", 
    "YEAR_REWARD_SELECTED_STATUSES", 
    "YEAR_REWARD_STATUS_CURRENT", 
    "YEAR_REWARD_STATUS_CURRENT_CHOOSE", 
    "YEAR_REWARD_STATUS_CURRENT_FINAL", 
    "YEAR_REWARD_STATUS_LOCKED", 
    "YEAR_REWARD_STATUS_LOCKED_FINAL", 
    "YEAR_REWARD_STATUS_PASSED", 
    "YEAR_REWARD_STATUS_PASSED_FINAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.actions.ReplaceButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_text", 
    "getTextToReplace", 
    "invoke"
  ], 
  "bases": [
    "gui.wgnc.actions._Action"
  ]
}

### gui.wgnc.actions.ReplaceButtons.getTextToReplace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.ReplaceButtons"
}

### gui.wgnc.actions.ReplaceButtons.invoke

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.ReplaceButtons"
}

### gui.wgnc.actions.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.actions.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.ReprInjector"
}

### gui.wgnc.actions.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.ReprInjector"
}

### gui.wgnc.actions.URLMacros

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.actions.URLMacros._getUserMacrosName

- Kind: method
- Signature: (self, macros)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.URLMacros"
}

### gui.wgnc.actions.URLMacros._replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.URLMacros"
}

### gui.wgnc.actions.URLMacros.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.URLMacros"
}

### gui.wgnc.actions.URLMacros.hasMarcos

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.URLMacros"
}

### gui.wgnc.actions.URLMacros.parse

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.URLMacros"
}

### gui.wgnc.actions.WGNC_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BASIC_WINDOW", 
    "BROWSER", 
    "COMPLEX_WINDOW", 
    "POP_UP", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.actions.WebHandlersContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_webHandlers", 
    "addWebHandler", 
    "getWebHandler", 
    "removeWebHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.actions.WebHandlersContainer.addWebHandler

- Kind: method
- Signature: (cls, name, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.WebHandlersContainer"
}

### gui.wgnc.actions.WebHandlersContainer.getWebHandler

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.WebHandlersContainer"
}

### gui.wgnc.actions.WebHandlersContainer.removeWebHandler

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions.WebHandlersContainer"
}

### gui.wgnc.actions._Action

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_name", 
    "getName", 
    "invoke", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.actions._Action.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions._Action"
}

### gui.wgnc.actions._Action.invoke

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions._Action"
}

### gui.wgnc.actions._Action.validate

- Kind: method
- Signature: (self, itemsHolder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions._Action"
}

### gui.wgnc.actions._OpenBrowser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_url", 
    "getURL"
  ], 
  "bases": [
    "gui.wgnc.actions._Action"
  ]
}

### gui.wgnc.actions._OpenBrowser.getURL

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.actions._OpenBrowser"
}

### gui.wgnc.actions._getActions4String

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.wgnc.actions.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.wgnc.actions.showStrongholds

- Kind: function
- Signature: (url=, reloadView=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.wgnc.actions.webApiCollection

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

- gui.wgnc.actions.ActionsHolder — DECLARES_METHOD → gui.wgnc.actions.ActionsHolder.clear (Runtime class dictionary)
- gui.wgnc.actions.ActionsHolder — DECLARES_METHOD → gui.wgnc.actions.ActionsHolder.getAction (Runtime class dictionary)
- gui.wgnc.actions.ActionsHolder — DECLARES_METHOD → gui.wgnc.actions.ActionsHolder.hasAction (Runtime class dictionary)
- gui.wgnc.actions.ActionsHolder — DECLARES_METHOD → gui.wgnc.actions.ActionsHolder.hasAllActions (Runtime class dictionary)
- gui.wgnc.actions.ActionsHolder — DECLARES_METHOD → gui.wgnc.actions.ActionsHolder.invoke (Runtime class dictionary)
- gui.wgnc.actions.ActionsHolder — DECLARES_METHOD → gui.wgnc.actions.ActionsHolder.validate (Runtime class dictionary)
- gui.wgnc.actions.ActionsHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.actions.Callback — DECLARES_METHOD → gui.wgnc.actions.Callback.doPurge (Runtime class dictionary)
- gui.wgnc.actions.Callback — DECLARES_METHOD → gui.wgnc.actions.Callback.invoke (Runtime class dictionary)
- gui.wgnc.actions.Callback — INHERITS → gui.wgnc.actions._Action (Runtime class __bases__)
- gui.wgnc.actions.CustomActionsKeeper — DECLARES_METHOD → gui.wgnc.actions.CustomActionsKeeper.getAction (Runtime class dictionary)
- gui.wgnc.actions.CustomActionsKeeper — DECLARES_METHOD → gui.wgnc.actions.CustomActionsKeeper.invoke (Runtime class dictionary)
- gui.wgnc.actions.CustomActionsKeeper — DECLARES_METHOD → gui.wgnc.actions.CustomActionsKeeper.registerAction (Runtime class dictionary)
- gui.wgnc.actions.CustomActionsKeeper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.actions.CustomAction — DECLARES_METHOD → gui.wgnc.actions.CustomAction._CustomAction__getActor (Runtime class dictionary)
- gui.wgnc.actions.CustomAction — DECLARES_METHOD → gui.wgnc.actions.CustomAction.invoke (Runtime class dictionary)
- gui.wgnc.actions.CustomAction — INHERITS → gui.wgnc.actions._Action (Runtime class __bases__)
- gui.wgnc.actions.HangarSoundWebApi — DECLARES_METHOD → gui.wgnc.actions.HangarSoundWebApi._hangarSoundFini (Runtime class dictionary)
- gui.wgnc.actions.HangarSoundWebApi — DECLARES_METHOD → gui.wgnc.actions.HangarSoundWebApi.getHandlers (Runtime class dictionary)
- gui.wgnc.actions.HangarSoundWebApi — DECLARES_METHOD → gui.wgnc.actions.HangarSoundWebApi.hangarSound (Runtime class dictionary)
- gui.wgnc.actions.HangarSoundWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.actions.IBrowserController — DECLARES_METHOD → gui.wgnc.actions.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.wgnc.actions.IBrowserController — DECLARES_METHOD → gui.wgnc.actions.IBrowserController.delBrowser (Runtime class dictionary)
- gui.wgnc.actions.IBrowserController — DECLARES_METHOD → gui.wgnc.actions.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.wgnc.actions.IBrowserController — DECLARES_METHOD → gui.wgnc.actions.IBrowserController.getBrowser (Runtime class dictionary)
- gui.wgnc.actions.IBrowserController — DECLARES_METHOD → gui.wgnc.actions.IBrowserController.load (Runtime class dictionary)
- gui.wgnc.actions.IBrowserController — DECLARES_METHOD → gui.wgnc.actions.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.wgnc.actions.IBrowserController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.wgnc.actions.IPromoController — DECLARES_METHOD → gui.wgnc.actions.IPromoController.getPromoCount (Runtime class dictionary)
- gui.wgnc.actions.IPromoController — DECLARES_METHOD → gui.wgnc.actions.IPromoController.getUrlWithAuthParams (Runtime class dictionary)
- gui.wgnc.actions.IPromoController — DECLARES_METHOD → gui.wgnc.actions.IPromoController.isActive (Runtime class dictionary)
- gui.wgnc.actions.IPromoController — DECLARES_METHOD → gui.wgnc.actions.IPromoController.isTeaserOpen (Runtime class dictionary)
- gui.wgnc.actions.IPromoController — DECLARES_METHOD → gui.wgnc.actions.IPromoController.setNewTeaserData (Runtime class dictionary)
- gui.wgnc.actions.IPromoController — DECLARES_METHOD → gui.wgnc.actions.IPromoController.setUnreadPromoCount (Runtime class dictionary)
- gui.wgnc.actions.IPromoController — DECLARES_METHOD → gui.wgnc.actions.IPromoController.showFieldPost (Runtime class dictionary)
- gui.wgnc.actions.IPromoController — DECLARES_METHOD → gui.wgnc.actions.IPromoController.showLastTeaserPromo (Runtime class dictionary)
- gui.wgnc.actions.IPromoController — DECLARES_METHOD → gui.wgnc.actions.IPromoController.showPromo (Runtime class dictionary)
- gui.wgnc.actions.IPromoController — DECLARES_METHOD → gui.wgnc.actions.IPromoController.subscribePresenter (Runtime class dictionary)
- gui.wgnc.actions.IPromoController — DECLARES_METHOD → gui.wgnc.actions.IPromoController.unsubscribePresenter (Runtime class dictionary)
- gui.wgnc.actions.IPromoController — DECLARES_PROPERTY → gui.wgnc.actions.IPromoController.isPromoOpen (Runtime property descriptor)
- gui.wgnc.actions.IPromoController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — DECLARES_METHOD → gui.wgnc.actions.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.wgnc.actions.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.wgnc.actions.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.wgnc.actions.OpenExternalBrowser — DECLARES_METHOD → gui.wgnc.actions.OpenExternalBrowser.invoke (Runtime class dictionary)
- gui.wgnc.actions.OpenExternalBrowser — INHERITS → gui.wgnc.actions._OpenBrowser (Runtime class __bases__)
- gui.wgnc.actions.OpenInternalBrowser — DECLARES_METHOD → gui.wgnc.actions.OpenInternalBrowser._doInvoke (Runtime class dictionary)
- gui.wgnc.actions.OpenInternalBrowser — DECLARES_METHOD → gui.wgnc.actions.OpenInternalBrowser._getHandlers (Runtime class dictionary)
- gui.wgnc.actions.OpenInternalBrowser — DECLARES_METHOD → gui.wgnc.actions.OpenInternalBrowser.invoke (Runtime class dictionary)
- gui.wgnc.actions.OpenInternalBrowser — INHERITS → gui.wgnc.actions._OpenBrowser (Runtime class __bases__)
- gui.wgnc.actions.OpenInternalBrowser — INHERITS → gui.wgnc.common.WebHandlersContainer (Runtime class __bases__)
- gui.wgnc.actions.OpenPromoBrowser — DECLARES_METHOD → gui.wgnc.actions.OpenPromoBrowser._doInvoke (Runtime class dictionary)
- gui.wgnc.actions.OpenPromoBrowser — INHERITS → gui.wgnc.actions.OpenInternalBrowser (Runtime class __bases__)
- gui.wgnc.actions.OpenRankedBrowser — DECLARES_METHOD → gui.wgnc.actions.OpenRankedBrowser._doInvoke (Runtime class dictionary)
- gui.wgnc.actions.OpenRankedBrowser — INHERITS → gui.wgnc.actions.OpenInternalBrowser (Runtime class __bases__)
- gui.wgnc.actions.OpenStrongholdBrowser — DECLARES_METHOD → gui.wgnc.actions.OpenStrongholdBrowser._doInvoke (Runtime class dictionary)
- gui.wgnc.actions.OpenStrongholdBrowser — INHERITS → gui.wgnc.actions.OpenInternalBrowser (Runtime class __bases__)
- gui.wgnc.actions.OpenWindow — DECLARES_METHOD → gui.wgnc.actions.OpenWindow.getTarget (Runtime class dictionary)
- gui.wgnc.actions.OpenWindow — DECLARES_METHOD → gui.wgnc.actions.OpenWindow.invoke (Runtime class dictionary)
- gui.wgnc.actions.OpenWindow — DECLARES_METHOD → gui.wgnc.actions.OpenWindow.validate (Runtime class dictionary)
- gui.wgnc.actions.OpenWindow — INHERITS → gui.wgnc.actions._Action (Runtime class __bases__)
- gui.wgnc.actions.PromoLogSourceType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgnc.actions.RANKEDBATTLES_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.actions.ReplaceButtons — DECLARES_METHOD → gui.wgnc.actions.ReplaceButtons.getTextToReplace (Runtime class dictionary)
- gui.wgnc.actions.ReplaceButtons — DECLARES_METHOD → gui.wgnc.actions.ReplaceButtons.invoke (Runtime class dictionary)
- gui.wgnc.actions.ReplaceButtons — INHERITS → gui.wgnc.actions._Action (Runtime class __bases__)
- gui.wgnc.actions.ReprInjector — DECLARES_METHOD → gui.wgnc.actions.ReprInjector.simple (Runtime class dictionary)
- gui.wgnc.actions.ReprInjector — DECLARES_METHOD → gui.wgnc.actions.ReprInjector.withParent (Runtime class dictionary)
- gui.wgnc.actions.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.actions.URLMacros — DECLARES_METHOD → gui.wgnc.actions.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.wgnc.actions.URLMacros — DECLARES_METHOD → gui.wgnc.actions.URLMacros._replace (Runtime class dictionary)
- gui.wgnc.actions.URLMacros — DECLARES_METHOD → gui.wgnc.actions.URLMacros.clear (Runtime class dictionary)
- gui.wgnc.actions.URLMacros — DECLARES_METHOD → gui.wgnc.actions.URLMacros.hasMarcos (Runtime class dictionary)
- gui.wgnc.actions.URLMacros — DECLARES_METHOD → gui.wgnc.actions.URLMacros.parse (Runtime class dictionary)
- gui.wgnc.actions.URLMacros — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.actions.WGNC_GUI_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.actions.WebHandlersContainer — DECLARES_METHOD → gui.wgnc.actions.WebHandlersContainer.addWebHandler (Runtime class dictionary)
- gui.wgnc.actions.WebHandlersContainer — DECLARES_METHOD → gui.wgnc.actions.WebHandlersContainer.getWebHandler (Runtime class dictionary)
- gui.wgnc.actions.WebHandlersContainer — DECLARES_METHOD → gui.wgnc.actions.WebHandlersContainer.removeWebHandler (Runtime class dictionary)
- gui.wgnc.actions.WebHandlersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.actions._Action — DECLARES_METHOD → gui.wgnc.actions._Action.getName (Runtime class dictionary)
- gui.wgnc.actions._Action — DECLARES_METHOD → gui.wgnc.actions._Action.invoke (Runtime class dictionary)
- gui.wgnc.actions._Action — DECLARES_METHOD → gui.wgnc.actions._Action.validate (Runtime class dictionary)
- gui.wgnc.actions._Action — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.actions._OpenBrowser — DECLARES_METHOD → gui.wgnc.actions._OpenBrowser.getURL (Runtime class dictionary)
- gui.wgnc.actions._OpenBrowser — INHERITS → gui.wgnc.actions._Action (Runtime class __bases__)
- gui.wgnc.actions — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.wgnc.actions — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:08Z | runtime_introspection | Read-only REPL inventory: 165 symbols and 160 relationships.

# gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages runtime API

- Module: gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:38Z
- Symbols: 189
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "AmbientType", 
    "BrowserPageComponent", 
    "BrowserView", 
    "IRankedBattlesController", 
    "IResetablePage", 
    "RANKED_MAIN_PAGE_SOUND_SPACE", 
    "RANKED_OVERLAY_SOUND_SPACE", 
    "RankedBattlesInfoPage", 
    "RankedBrowserPage", 
    "RankedLandingView", 
    "RankedRatingPage", 
    "RankedSeasonGapPage", 
    "RankedShopLandingView", 
    "RankedShopPage", 
    "RankedWebOverlay", 
    "RankedYearLBLandingView", 
    "RankedYearRatingPage", 
    "SeasonResultTokenPatterns", 
    "Sounds", 
    "WebView", 
    "absolute_import", 
    "createRankedBattlesWebHandlers", 
    "createRankedOverlayHandlers", 
    "dependency", 
    "g_clientUpdateManager", 
    "getRankedBattlesInfoPageUrl", 
    "getRankedBattlesSeasonGapUrl", 
    "getRankedBattlesSeasonRatingUrl", 
    "getRankedBattlesShopUrl", 
    "getRankedBattlesYearRatingUrl"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.AmbientType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "HANGAR", 
    "NATURE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BrowserPageComponent__createBrowser", 
    "_BrowserPageComponent__initializeBrowser", 
    "_BrowserPageComponent__showBrowser", 
    "_getUrl", 
    "_getWebHandlers", 
    "_isRightClickAllowed", 
    "_onError", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "browserCtrl", 
    "invalidateUrl", 
    "refreshUrl", 
    "setViewSize"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BrowserViewStackExPaddingMeta.BrowserViewStackExPaddingMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._BrowserPageComponent__createBrowser

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._BrowserPageComponent__initializeBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._BrowserPageComponent__showBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._getUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._getWebHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._isRightClickAllowed

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._onError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent.invalidateUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent.refreshUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent.setViewSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_BROWSER_SOUND_SPACE", 
    "_BrowserView__configureBrowser", 
    "_BrowserView__getFromCtx", 
    "_BrowserView__initSoundSpace", 
    "_BrowserView__loadBrowser", 
    "_BrowserView__navigateTo", 
    "_BrowserView__onError", 
    "_BrowserView__onServerSettingChanged", 
    "_BrowserView__showBrowser", 
    "_BrowserView__updateSkipEscape", 
    "_dispose", 
    "_invalidate", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "browserCtrl", 
    "lobbyContext", 
    "onCloseBtnClick", 
    "onCloseView", 
    "onEscapePress", 
    "onFocusChange", 
    "updateCtx", 
    "viewSize"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._BrowserView__configureBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._BrowserView__getFromCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._BrowserView__initSoundSpace

- Kind: method
- Signature: (cls, soundSpaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._BrowserView__loadBrowser

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._BrowserView__navigateTo

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._BrowserView__onError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._BrowserView__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._BrowserView__showBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._BrowserView__updateSkipEscape

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView.onCloseBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView.onCloseView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView.onEscapePress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView.onFocusChange

- Kind: method
- Signature: (self, hasFocus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView.updateCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView.viewSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController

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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IResetablePage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IResetablePage.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IResetablePage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RANKED_MAIN_PAGE_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RANKED_OVERLAY_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBattlesInfoPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getBaseUrl"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBattlesInfoPage._getBaseUrl

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBattlesInfoPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_RankedBrowserPage__getClientParams", 
    "_RankedBrowserPage__patchUrlByCtx", 
    "_RankedBrowserPage__rankedController", 
    "_getBaseUrl", 
    "_getUrl", 
    "_getWebHandlers", 
    "_isForcedRefresh", 
    "_updateSounds", 
    "reset"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.components.browser_view_page.BrowserPageComponent", 
    "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_page.IResetablePage"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage._RankedBrowserPage__getClientParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage._RankedBrowserPage__patchUrlByCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage._getBaseUrl

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage._getUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage._getWebHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage._isForcedRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage._updateSounds

- Kind: method
- Signature: (self, soundManager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BROWSER_SOUND_SPACE", 
    "_RankedLandingView__rankedController", 
    "_checkDestroy", 
    "_dispose", 
    "_disposeSoundEnv", 
    "_populate", 
    "_populateSoundEnv", 
    "onEscapePress"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.BrowserView.BrowserView"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView._checkDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView._disposeSoundEnv

- Kind: method
- Signature: (self, soundManager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView._populateSoundEnv

- Kind: method
- Signature: (self, soundManager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView.onEscapePress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedRatingPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBaseUrl", 
    "_isRightClickAllowed"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedRatingPage._getBaseUrl

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedRatingPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedRatingPage._isRightClickAllowed

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedRatingPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedSeasonGapPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_RankedSeasonGapPage__onTokensUpdate", 
    "_RankedSeasonGapPage__rankedController", 
    "_dispose", 
    "_getBaseUrl", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedSeasonGapPage._RankedSeasonGapPage__onTokensUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedSeasonGapPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedSeasonGapPage._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedSeasonGapPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedSeasonGapPage._getBaseUrl

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedSeasonGapPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedSeasonGapPage._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedSeasonGapPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopLandingView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_RankedShopLandingView__rankedController", 
    "_checkDestroy", 
    "_populateSoundEnv"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopLandingView._checkDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopLandingView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopLandingView._populateSoundEnv

- Kind: method
- Signature: (self, soundManager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopLandingView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBaseUrl", 
    "_getWebHandlers", 
    "_isForcedRefresh", 
    "_updateSounds"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopPage._getBaseUrl

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopPage._getWebHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopPage._isForcedRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopPage._updateSounds

- Kind: method
- Signature: (self, soundManager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedWebOverlay

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_RankedWebOverlay__destroy", 
    "_RankedWebOverlay__rankedController", 
    "_dispose", 
    "_populate", 
    "webHandlers"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebView"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedWebOverlay._RankedWebOverlay__destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedWebOverlay"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedWebOverlay._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedWebOverlay"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedWebOverlay._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedWebOverlay"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedWebOverlay.webHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedWebOverlay"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedYearLBLandingView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_RankedYearLBLandingView__rankedController", 
    "_checkDestroy"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedYearLBLandingView._checkDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedYearLBLandingView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedYearRatingPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBaseUrl", 
    "_updateSounds"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedYearRatingPage._getBaseUrl

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedYearRatingPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedYearRatingPage._updateSounds

- Kind: method
- Signature: (self, soundManager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedYearRatingPage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.SeasonResultTokenPatterns

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "RANKED_OFF_BANNED", 
    "RANKED_OFF_BRONZE_LEAGUE_TOKEN", 
    "RANKED_OFF_GOLD_LEAGUE_TOKEN", 
    "RANKED_OFF_ROLLED", 
    "RANKED_OFF_SILVER_LEAGUE_TOKEN", 
    "RANKED_OFF_SPRINTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.Sounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "DESELECT_EVENT", 
    "FIRST_SELECT_EVENT", 
    "HANGAR_PLACE_GARAGE", 
    "HANGAR_PLACE_STATE", 
    "MAIN_PAGE_AMBIENT_OFF_EVENT", 
    "MAIN_PAGE_AMBIENT_ON_EVENT", 
    "MAIN_PAGE_AMBIENT_STATE", 
    "MAIN_PAGE_AMBIENT_STATE_1", 
    "MAIN_PAGE_AMBIENT_STATE_2", 
    "MAIN_PAGE_SPACE_NAME", 
    "MAIN_PAGE_STATE", 
    "MAIN_PAGE_STATE_OFF", 
    "MAIN_PAGE_STATE_ON", 
    "OVERLAY_HANGAR_FILTERED", 
    "OVERLAY_HANGAR_FILTERED_OFF", 
    "OVERLAY_HANGAR_FILTERED_ON", 
    "OVERLAY_HANGAR_GENERAL", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "OVERLAY_SPACE_NAME", 
    "PROGRESSION_STATE", 
    "PROGRESSION_STATE_1_DIVISION", 
    "PROGRESSION_STATE_2_DIVISION", 
    "PROGRESSION_STATE_3_DIVISION", 
    "PROGRESSION_STATE_DEFAULT", 
    "PROGRESSION_STATE_LEAGUES", 
    "PROGRESSION_STATE_QUALIFICATION", 
    "PROGRESSION_STATE_SHOP", 
    "SELECT_EVENT", 
    "SUBVIEW_HANGAR_FILTERED", 
    "SUBVIEW_HANGAR_FILTERED_OFF", 
    "SUBVIEW_HANGAR_FILTERED_ON", 
    "SUBVIEW_HANGAR_GENERAL", 
    "SUBVIEW_HANGAR_GENERAL_OFF", 
    "SUBVIEW_HANGAR_GENERAL_ON", 
    "SUBVIEW_SPACE_NAME"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView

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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._WebView__handleBrowserClose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._WebView__loadBrowser

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._WebView__loadBrowserAS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._WebView__showBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._WebView__updateSkipEscape

- Kind: method
- Signature: (self, skipEscape)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._getUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._onError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView.getBackUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView.getBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView.onCloseBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView.onEscapePress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView.onFocusChange

- Kind: method
- Signature: (self, hasFocus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView.viewSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView.webHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView.webHandlersReplacements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.createRankedBattlesWebHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.createRankedOverlayHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.getRankedBattlesInfoPageUrl

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.getRankedBattlesSeasonGapUrl

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.getRankedBattlesSeasonRatingUrl

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.getRankedBattlesShopUrl

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.getRankedBattlesYearRatingUrl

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

- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.AmbientType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._BrowserPageComponent__createBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._BrowserPageComponent__initializeBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._BrowserPageComponent__showBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._getUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._getWebHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._isRightClickAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._onError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent.invalidateUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent.refreshUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent.setViewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserPageComponent — INHERITS → gui.Scaleform.daapi.view.meta.BrowserViewStackExPaddingMeta.BrowserViewStackExPaddingMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._BrowserView__configureBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._BrowserView__getFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._BrowserView__initSoundSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._BrowserView__loadBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._BrowserView__navigateTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._BrowserView__onError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._BrowserView__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._BrowserView__showBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._BrowserView__updateSkipEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView.onCloseBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView.onCloseView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView.onEscapePress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView.onFocusChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView.updateCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView.viewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — INHERITS → gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.BrowserView — INHERITS → gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IResetablePage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IResetablePage.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.IResetablePage — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBattlesInfoPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBattlesInfoPage._getBaseUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBattlesInfoPage — INHERITS → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage._RankedBrowserPage__getClientParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage._RankedBrowserPage__patchUrlByCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage._getBaseUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage._getUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage._getWebHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage._isForcedRefresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage._updateSounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage — INHERITS → gui.Scaleform.daapi.view.lobby.components.browser_view_page.BrowserPageComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage — INHERITS → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_page.IResetablePage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView._checkDestroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView._disposeSoundEnv (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView._populateSoundEnv (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView.onEscapePress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.BrowserView.BrowserView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedRatingPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedRatingPage._getBaseUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedRatingPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedRatingPage._isRightClickAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedRatingPage — INHERITS → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedSeasonGapPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedSeasonGapPage._RankedSeasonGapPage__onTokensUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedSeasonGapPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedSeasonGapPage._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedSeasonGapPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedSeasonGapPage._getBaseUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedSeasonGapPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedSeasonGapPage._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedSeasonGapPage — INHERITS → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopLandingView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopLandingView._checkDestroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopLandingView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopLandingView._populateSoundEnv (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopLandingView — INHERITS → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopPage._getBaseUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopPage._getWebHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopPage._isForcedRefresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopPage._updateSounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedShopPage — INHERITS → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedWebOverlay — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedWebOverlay._RankedWebOverlay__destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedWebOverlay — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedWebOverlay._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedWebOverlay — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedWebOverlay._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedWebOverlay — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedWebOverlay.webHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedWebOverlay — INHERITS → gui.Scaleform.daapi.view.lobby.shared.web_view.WebView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedYearLBLandingView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedYearLBLandingView._checkDestroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedYearLBLandingView — INHERITS → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedLandingView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedYearRatingPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedYearRatingPage._getBaseUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedYearRatingPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedYearRatingPage._updateSounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedYearRatingPage — INHERITS → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.RankedBrowserPage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.SeasonResultTokenPatterns — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.Sounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._WebView__handleBrowserClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._WebView__loadBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._WebView__loadBrowserAS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._WebView__showBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._WebView__updateSkipEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._getUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._onError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView._refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView.getBackUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView.getBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView.onCloseBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView.onEscapePress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView.onFocusChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView.viewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView.webHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView.webHandlersReplacements (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages.WebView — INHERITS → gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_browser_pages — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:38Z | runtime_introspection | Read-only REPL inventory: 189 symbols and 185 relationships.

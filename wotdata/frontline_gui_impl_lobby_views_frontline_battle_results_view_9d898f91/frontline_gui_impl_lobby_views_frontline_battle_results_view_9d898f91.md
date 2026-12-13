# frontline.gui.impl.lobby.views.frontline_battle_results_view runtime API

- Module: frontline.gui.impl.lobby.views.frontline_battle_results_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:49Z
- Symbols: 121
- Resources: 0

## Runtime symbols

### frontline.gui.impl.lobby.views.frontline_battle_results_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "FrontlineBattleResultsSubPresenter", 
    "FrontlineBattleResultsView", 
    "FrontlineHangarAliases", 
    "FrontlinePostBattleResultsWindow", 
    "IBattleResultsService", 
    "IConnectionManager", 
    "IRoutableView", 
    "PostBattleResultsViewModel", 
    "R", 
    "SubstateRouter", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewKey", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "absolute_import", 
    "dependency", 
    "getLobbyStateMachine"
  ]
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getViewModelType"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsSubPresenter"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_FrontlineBattleResultsView__battleResults", 
    "_FrontlineBattleResultsView__connectionMgr", 
    "_FrontlineBattleResultsView__localStorage", 
    "_FrontlineBattleResultsView__onClose", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "arenaUniqueID", 
    "createContextMenu", 
    "createToolTipContent", 
    "getLocalStorage", 
    "getRouterModel", 
    "saveLocalStorage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView._FrontlineBattleResultsView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.getLocalStorage

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.saveLocalStorage

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineHangarAliases

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FRONTLINE_BATTLE_RESULTS", 
    "FRONTLINE_LOBBY_HANGAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlinePostBattleResultsWindow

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

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IRoutableView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IRoutableView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IRoutableView"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "battleInfo", 
    "financialReport", 
    "getAchievements", 
    "getAchievementsType", 
    "getBattleInfoType", 
    "getDetailedPersonalEfficiency", 
    "getDetailedPersonalEfficiencyType", 
    "getFinancialReportType", 
    "getRouterType", 
    "getTeamStatsType", 
    "onClose", 
    "router", 
    "setAchievements", 
    "setDetailedPersonalEfficiency", 
    "teamStats"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.battleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.financialReport

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getAchievementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getBattleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getDetailedPersonalEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getDetailedPersonalEfficiencyType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getFinancialReportType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getRouterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getTeamStatsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.router

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.setAchievements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.setDetailedPersonalEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.teamStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewFlags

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

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewFlags"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl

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

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings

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

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.getLobbyStateMachine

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

- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView._FrontlineBattleResultsView__onClose (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.getLocalStorage (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.getRouterModel (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.saveLocalStorage (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.arenaUniqueID (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView — INHERITS → gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineHangarAliases — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlinePostBattleResultsWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.clear (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.fini (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.init (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.postResult (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.requestResults (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.disconnect (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.initiateConnection (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.isConnected (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.isDisconnected (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.isStandalone (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.setLastLogin (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.areaID (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.availableHosts (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.connectionMethod (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.databaseID (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.lastLoginName (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.loginName (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.peripheryID (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.serverUserName (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.url (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IRoutableView — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.IRoutableView.getRouterModel (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IRoutableView — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getAchievements (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getAchievementsType (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getBattleInfoType (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getDetailedPersonalEfficiency (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getDetailedPersonalEfficiencyType (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getFinancialReportType (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getRouterType (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getTeamStatsType (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.setAchievements (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.setDetailedPersonalEfficiency (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.battleInfo (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.financialReport (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.router (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.teamStats (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter.fini (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter.init (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter.isObservingState (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter.onEnterState (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewFlags — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewFlags.getViewType (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createPopOver (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.clear (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.flags (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.layoutID (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.model (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.proxy (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl._onClosed (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl._onMinimize (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.cascade (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.center (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl — DECLARES_METHOD → frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.move (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.area (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl — DECLARES_PROPERTY → frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.windowModel (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:49Z | runtime_introspection | Read-only REPL inventory: 121 symbols and 123 relationships.

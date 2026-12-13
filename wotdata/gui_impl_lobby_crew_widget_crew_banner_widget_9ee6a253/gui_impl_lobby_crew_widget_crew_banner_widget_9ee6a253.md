# gui.impl.lobby.crew.widget.crew_banner_widget runtime API

- Module: gui.impl.lobby.crew.widget.crew_banner_widget
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:57:18Z
- Symbols: 90
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.widget.crew_banner_widget

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "CrewBannerWidget", 
    "CrewBannerWidgetModel", 
    "FillAllTankmenSkillsAction", 
    "IItemsCache", 
    "ILobbyContext", 
    "R", 
    "ResetAllTankmenSkillsAction", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "getPerksResetGracePeriod", 
    "showFillAllPerksDialog", 
    "showResetAllPerksDialog", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_CrewBannerWidget__onFill", 
    "_CrewBannerWidget__onReset", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "fillModel", 
    "itemsCache", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget._CrewBannerWidget__onFill

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget._CrewBannerWidget__onReset

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget.fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIsFillDisabled", 
    "getIsResetDisabled", 
    "getSecondsLeft", 
    "onFill", 
    "onReset", 
    "setIsFillDisabled", 
    "setIsResetDisabled", 
    "setSecondsLeft"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.getIsFillDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.getIsResetDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.getSecondsLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.setIsFillDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.setIsResetDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.setSecondsLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.FillAllTankmenSkillsAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

### gui.impl.lobby.crew.widget.crew_banner_widget.FillAllTankmenSkillsAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.FillAllTankmenSkillsAction"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache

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

### gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext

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

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ResetAllTankmenSkillsAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ResetAllTankmenSkillsAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ResetAllTankmenSkillsAction"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewFlags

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

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewFlags"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl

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

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings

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

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_banner_widget.getPerksResetGracePeriod

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.widget.crew_banner_widget.showFillAllPerksDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.widget.crew_banner_widget.showResetAllPerksDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.widget.crew_banner_widget.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.widget.crew_banner_widget.wg_await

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

- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.getIsFillDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.getIsResetDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.getSecondsLeft (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.setIsFillDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.setIsResetDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel.setSecondsLeft (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidgetModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget._CrewBannerWidget__onFill (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget._CrewBannerWidget__onReset (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget.fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.CrewBannerWidget — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.FillAllTankmenSkillsAction — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.FillAllTankmenSkillsAction.doAction (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.FillAllTankmenSkillsAction — INHERITS → gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.ResetAllTankmenSkillsAction — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ResetAllTankmenSkillsAction.doAction (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ResetAllTankmenSkillsAction — INHERITS → gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewFlags — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_banner_widget.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_banner_widget — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:57:18Z | runtime_introspection | Read-only REPL inventory: 90 symbols and 87 relationships.

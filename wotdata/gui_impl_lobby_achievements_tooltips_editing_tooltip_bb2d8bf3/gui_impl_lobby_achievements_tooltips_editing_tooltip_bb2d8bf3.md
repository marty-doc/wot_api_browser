# gui.impl.lobby.achievements.tooltips.editing_tooltip runtime API

- Module: gui.impl.lobby.achievements.tooltips.editing_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:53:45Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### gui.impl.lobby.achievements.tooltips.editing_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "EditingTooltip", 
    "EditingTooltipViewModel", 
    "ILobbyContext", 
    "R", 
    "TooltipType", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency"
  ]
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_EditingTooltip__getTooltipType", 
    "_EditingTooltip__lobbyContext", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltip._EditingTooltip__getTooltipType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltip"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltip._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltip"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltip"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltip"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getRequiredAchievementsCount", 
    "getTooltipType", 
    "setRequiredAchievementsCount", 
    "setTooltipType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel.getRequiredAchievementsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel.getTooltipType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel.setRequiredAchievementsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel.setTooltipType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext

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

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.TooltipType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DISABLED", 
    "DISABLED_LAYOUT", 
    "NOT_ENOUGH_ACHIEVEMENTS", 
    "OTHER_PLAYER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl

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

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings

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

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings"
}

### gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel.getRequiredAchievementsCount (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel.getTooltipType (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel.setRequiredAchievementsCount (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel.setTooltipType (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltip — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltip._EditingTooltip__getTooltipType (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltip — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltip._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltip — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltip — DECLARES_PROPERTY → gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.EditingTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.TooltipType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.editing_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.editing_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:53:45Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 71 relationships.

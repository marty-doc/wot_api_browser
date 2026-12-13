# gui.impl.backport.backport_tooltip runtime API

- Module: gui.impl.backport.backport_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:31Z
- Symbols: 176
- Resources: 0

## Runtime symbols

### gui.impl.backport.backport_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "DecoratedTooltipWindow", 
    "IAppLoader", 
    "PositionAnchor", 
    "R", 
    "TYPE_CHECKING", 
    "TooltipData", 
    "ViewImpl", 
    "ViewModel", 
    "ViewSettings", 
    "Window", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowView", 
    "_BackportTooltipContent", 
    "_STATE_TYPE_INFO", 
    "absolute_import", 
    "createAndLoadBackportTooltipWindow", 
    "createBackportTooltipContent", 
    "createTooltipData", 
    "dependency", 
    "namedtuple"
  ]
}

### gui.impl.backport.backport_tooltip.BackportTooltipWindow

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

### gui.impl.backport.backport_tooltip.DecoratedTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onReady", 
    "_posX", 
    "_posY", 
    "move"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.backport.backport_tooltip.DecoratedTooltipWindow._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.DecoratedTooltipWindow"
}

### gui.impl.backport.backport_tooltip.DecoratedTooltipWindow.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.DecoratedTooltipWindow"
}

### gui.impl.backport.backport_tooltip.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.backport.backport_tooltip.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.IAppLoader"
}

### gui.impl.backport.backport_tooltip.PositionAnchor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BOTTOM", 
    "LEFT", 
    "RIGHT", 
    "TOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.backport.backport_tooltip.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.backport.backport_tooltip.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.backport.backport_tooltip.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.TooltipData"
}

### gui.impl.backport.backport_tooltip.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.TooltipData"
}

### gui.impl.backport.backport_tooltip.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.TooltipData"
}

### gui.impl.backport.backport_tooltip.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.TooltipData"
}

### gui.impl.backport.backport_tooltip.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.TooltipData"
}

### gui.impl.backport.backport_tooltip.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.TooltipData"
}

### gui.impl.backport.backport_tooltip.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.TooltipData"
}

### gui.impl.backport.backport_tooltip.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.TooltipData"
}

### gui.impl.backport.backport_tooltip.ViewImpl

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

### gui.impl.backport.backport_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

### gui.impl.backport.backport_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

### gui.impl.backport.backport_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

### gui.impl.backport.backport_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

### gui.impl.backport.backport_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

### gui.impl.backport.backport_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

### gui.impl.backport.backport_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

### gui.impl.backport.backport_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

### gui.impl.backport.backport_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

### gui.impl.backport.backport_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

### gui.impl.backport.backport_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

### gui.impl.backport.backport_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

### gui.impl.backport.backport_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

### gui.impl.backport.backport_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewImpl"
}

### gui.impl.backport.backport_tooltip.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.backport.backport_tooltip.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewModel"
}

### gui.impl.backport.backport_tooltip.ViewSettings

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

### gui.impl.backport.backport_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.ViewSettings"
}

### gui.impl.backport.backport_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_tooltip.ViewSettings"
}

### gui.impl.backport.backport_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_tooltip.ViewSettings"
}

### gui.impl.backport.backport_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_tooltip.ViewSettings"
}

### gui.impl.backport.backport_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.ViewSettings"
}

### gui.impl.backport.backport_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_tooltip.ViewSettings"
}

### gui.impl.backport.backport_tooltip.Window

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "_Window__attachToContent", 
    "_Window__attachToDecorator", 
    "_Window__detachFromContent", 
    "_Window__detachFromDecorator", 
    "_Window__em", 
    "_Window__isFocused", 
    "_Window__isReady", 
    "_Window__isShown", 
    "_Window__onContentStatusChanged", 
    "_Window__onDecoratorStatusChanged", 
    "_Window__showingStatus", 
    "_Window__windowStatus", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cPositionChanged", 
    "_cReady", 
    "_cResized", 
    "_cShowingStatusChanged", 
    "_cWindowStatusChanged", 
    "_finalize", 
    "_getDecoratorViewModel", 
    "_initialize", 
    "_onContentReady", 
    "_onContentReleased", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onFocus", 
    "_onHidden", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "canBeClosed", 
    "checkWindowFlags", 
    "content", 
    "decorator", 
    "destroy", 
    "getName", 
    "globalPosition", 
    "hide", 
    "isFocused", 
    "isHidden", 
    "isModal", 
    "isReady", 
    "layer", 
    "load", 
    "modalityFlag", 
    "onFocusChanged", 
    "onPositionChanged", 
    "onReady", 
    "onShowingStatusChanged", 
    "onSizeChanged", 
    "onStatusChanged", 
    "parent", 
    "position", 
    "reload", 
    "resetLayer", 
    "setContent", 
    "setDecorator", 
    "setLayer", 
    "setParent", 
    "show", 
    "showingStatus", 
    "size", 
    "stateFlag", 
    "tryFocus", 
    "typeFlag", 
    "uniqueID", 
    "windowFlags", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### gui.impl.backport.backport_tooltip.Window._Window__attachToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._Window__attachToDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._Window__detachFromContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._Window__detachFromDecorator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._Window__onContentStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._Window__onDecoratorStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._cFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._cFocusChanged

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._cInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._cPositionChanged

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._cReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._cResized

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._cShowingStatusChanged

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._cWindowStatusChanged

- Kind: method
- Signature: (self, _, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._getDecoratorViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._onContentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._onContentReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window._swapShowingStates

- Kind: method
- Signature: (self, oldStatus, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.checkWindowFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.decorator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.globalPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.isFocused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.isModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.modalityFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.parent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.resetLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.setContent

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.setDecorator

- Kind: method
- Signature: (self, decorator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.setLayer

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.setParent

- Kind: method
- Signature: (self, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.stateFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.tryFocus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.typeFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.uniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.windowFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.Window.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.Window"
}

### gui.impl.backport.backport_tooltip.WindowFlags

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

### gui.impl.backport.backport_tooltip.WindowImpl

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

### gui.impl.backport.backport_tooltip.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.WindowImpl"
}

### gui.impl.backport.backport_tooltip.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.WindowImpl"
}

### gui.impl.backport.backport_tooltip.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.WindowImpl"
}

### gui.impl.backport.backport_tooltip.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.WindowImpl"
}

### gui.impl.backport.backport_tooltip.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.WindowImpl"
}

### gui.impl.backport.backport_tooltip.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.WindowImpl"
}

### gui.impl.backport.backport_tooltip.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.WindowImpl"
}

### gui.impl.backport.backport_tooltip.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip.WindowImpl"
}

### gui.impl.backport.backport_tooltip.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.WindowImpl"
}

### gui.impl.backport.backport_tooltip.WindowView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.backport.backport_tooltip.WindowView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_tooltip.WindowView"
}

### gui.impl.backport.backport_tooltip._BackportTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_BackportTooltipContent__mousePosX", 
    "_BackportTooltipContent__mousePosY", 
    "_BackportTooltipContent__tooltipData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onHidden", 
    "_onShown", 
    "appLoader"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.backport.backport_tooltip._BackportTooltipContent._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip._BackportTooltipContent"
}

### gui.impl.backport.backport_tooltip._BackportTooltipContent._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_tooltip._BackportTooltipContent"
}

### gui.impl.backport.backport_tooltip._STATE_TYPE_INFO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.backport.backport_tooltip.createAndLoadBackportTooltipWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.backport_tooltip.createBackportTooltipContent

- Kind: function
- Signature: (specialAlias=, specialArgs=, isSpecial=True, tooltip=, tooltipData=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.backport_tooltip.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.backport_tooltip.namedtuple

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

- gui.impl.backport.backport_tooltip.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.DecoratedTooltipWindow — DECLARES_METHOD → gui.impl.backport.backport_tooltip.DecoratedTooltipWindow._onReady (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.DecoratedTooltipWindow — DECLARES_METHOD → gui.impl.backport.backport_tooltip.DecoratedTooltipWindow.move (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.DecoratedTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.fini (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.init (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_tooltip.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.PositionAnchor — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.TooltipData — DECLARES_METHOD → gui.impl.backport.backport_tooltip.TooltipData._asdict (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.TooltipData — DECLARES_METHOD → gui.impl.backport.backport_tooltip.TooltipData._make (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.TooltipData — DECLARES_METHOD → gui.impl.backport.backport_tooltip.TooltipData._replace (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.TooltipData — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.TooltipData — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.TooltipData — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.TooltipData — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.TooltipData — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._getArray (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._getBool (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._getMap (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._getReal (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._getResource (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._getString (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._getValue (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._getView (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._initialize (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._setArray (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._setBool (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._setMap (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._setReal (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._setResource (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._setString (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._setValue (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._setView (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel.commit (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel.hold (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel.rollback (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewModel.transaction (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.backport.backport_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.WindowImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.WindowImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.WindowImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.WindowImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.WindowImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.WindowImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.WindowImpl.center (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.WindowImpl — DECLARES_METHOD → gui.impl.backport.backport_tooltip.WindowImpl.move (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.WindowImpl — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.WindowImpl.area (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.WindowImpl — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.WindowView — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.WindowView.viewModel (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.WindowView — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._Window__attachToContent (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._Window__attachToDecorator (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._Window__detachFromContent (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._Window__detachFromDecorator (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._Window__onContentStatusChanged (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._cFini (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._cFocusChanged (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._cInit (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._cPositionChanged (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._cReady (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._cResized (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._cWindowStatusChanged (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._finalize (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._getDecoratorViewModel (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._initialize (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._onContentReady (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._onContentReleased (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._onDecoratorReady (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._onDecoratorReleased (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._onFocus (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._onHidden (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._onReady (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._onShown (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window._swapShowingStates (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window.canBeClosed (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window.checkWindowFlags (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window.destroy (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window.getName (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window.hide (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window.isHidden (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window.isModal (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window.load (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window.reload (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window.resetLayer (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window.setContent (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window.setDecorator (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window.setLayer (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window.setParent (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window.show (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_METHOD → gui.impl.backport.backport_tooltip.Window.tryFocus (Runtime class dictionary)
- gui.impl.backport.backport_tooltip.Window — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.Window.content (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.Window.decorator (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.Window.globalPosition (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.Window.isFocused (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.Window.isReady (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.Window.layer (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.Window.modalityFlag (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.Window.parent (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.Window.position (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.Window.showingStatus (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.Window.size (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.Window.stateFlag (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.Window.typeFlag (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.Window.uniqueID (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.Window.windowFlags (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window — DECLARES_PROPERTY → gui.impl.backport.backport_tooltip.Window.windowStatus (Runtime property descriptor)
- gui.impl.backport.backport_tooltip.Window — INHERITS → frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.backport.backport_tooltip._BackportTooltipContent — DECLARES_METHOD → gui.impl.backport.backport_tooltip._BackportTooltipContent._onHidden (Runtime class dictionary)
- gui.impl.backport.backport_tooltip._BackportTooltipContent — DECLARES_METHOD → gui.impl.backport.backport_tooltip._BackportTooltipContent._onShown (Runtime class dictionary)
- gui.impl.backport.backport_tooltip._BackportTooltipContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.backport.backport_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:29Z | runtime_introspection | Read-only REPL inventory: 176 symbols and 172 relationships.

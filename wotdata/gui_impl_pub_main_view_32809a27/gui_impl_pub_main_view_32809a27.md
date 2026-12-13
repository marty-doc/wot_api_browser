# gui.impl.pub.main_view runtime API

- Module: gui.impl.pub.main_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:15Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### gui.impl.pub.main_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "MainView", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewModel", 
    "ViewSettings", 
    "absolute_import"
  ]
}

### gui.impl.pub.main_view.MainView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.pub.main_view.ViewFlags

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

### gui.impl.pub.main_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewFlags"
}

### gui.impl.pub.main_view.ViewImpl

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

### gui.impl.pub.main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

### gui.impl.pub.main_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

### gui.impl.pub.main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

### gui.impl.pub.main_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

### gui.impl.pub.main_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

### gui.impl.pub.main_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

### gui.impl.pub.main_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

### gui.impl.pub.main_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

### gui.impl.pub.main_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

### gui.impl.pub.main_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

### gui.impl.pub.main_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

### gui.impl.pub.main_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

### gui.impl.pub.main_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

### gui.impl.pub.main_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewImpl"
}

### gui.impl.pub.main_view.ViewModel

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

### gui.impl.pub.main_view.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewModel"
}

### gui.impl.pub.main_view.ViewSettings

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

### gui.impl.pub.main_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.main_view.ViewSettings"
}

### gui.impl.pub.main_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.main_view.ViewSettings"
}

### gui.impl.pub.main_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.main_view.ViewSettings"
}

### gui.impl.pub.main_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.main_view.ViewSettings"
}

### gui.impl.pub.main_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.main_view.ViewSettings"
}

### gui.impl.pub.main_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.main_view.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.pub.main_view.MainView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.pub.main_view.ViewFlags — DECLARES_METHOD → gui.impl.pub.main_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.pub.main_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.main_view.ViewImpl — DECLARES_METHOD → gui.impl.pub.main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl — DECLARES_METHOD → gui.impl.pub.main_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl — DECLARES_METHOD → gui.impl.pub.main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl — DECLARES_METHOD → gui.impl.pub.main_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl — DECLARES_METHOD → gui.impl.pub.main_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl — DECLARES_METHOD → gui.impl.pub.main_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl — DECLARES_METHOD → gui.impl.pub.main_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl — DECLARES_METHOD → gui.impl.pub.main_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl — DECLARES_METHOD → gui.impl.pub.main_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl — DECLARES_METHOD → gui.impl.pub.main_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl — DECLARES_METHOD → gui.impl.pub.main_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl — DECLARES_METHOD → gui.impl.pub.main_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl — DECLARES_METHOD → gui.impl.pub.main_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl — DECLARES_METHOD → gui.impl.pub.main_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.pub.main_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.main_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.pub.main_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._getArray (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._getBool (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._getMap (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._getReal (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._getResource (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._getString (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._getValue (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._getView (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._initialize (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._setArray (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._setBool (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._setMap (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._setReal (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._setResource (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._setString (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._setValue (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._setView (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel.commit (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel.hold (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel.rollback (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — DECLARES_METHOD → gui.impl.pub.main_view.ViewModel.transaction (Runtime class dictionary)
- gui.impl.pub.main_view.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.main_view.ViewSettings — DECLARES_METHOD → gui.impl.pub.main_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.pub.main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.main_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.pub.main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.main_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.pub.main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.main_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.pub.main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.main_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.pub.main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.pub.main_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.pub.main_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:15Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 65 relationships.

# gui.impl.backport.backport_pop_over runtime API

- Module: gui.impl.backport.backport_pop_over
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:31Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### gui.impl.backport.backport_pop_over

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BackportPopOverContent", 
    "HidePopoverEvent", 
    "IAppLoader", 
    "PopOverViewImpl", 
    "R", 
    "ViewModel", 
    "ViewSettings", 
    "_PopOverData", 
    "_logger", 
    "absolute_import", 
    "createPopOverData", 
    "dependency", 
    "g_eventBus", 
    "logging", 
    "namedtuple"
  ]
}

### gui.impl.backport.backport_pop_over.BackportPopOverContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BackportPopOverContent__appLoader", 
    "_BackportPopOverContent__onPopOverDestroy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

### gui.impl.backport.backport_pop_over.BackportPopOverContent._BackportPopOverContent__onPopOverDestroy

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.BackportPopOverContent"
}

### gui.impl.backport.backport_pop_over.BackportPopOverContent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.BackportPopOverContent"
}

### gui.impl.backport.backport_pop_over.BackportPopOverContent._initialize

- Kind: method
- Signature: (self, alias, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.BackportPopOverContent"
}

### gui.impl.backport.backport_pop_over.HidePopoverEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "HIDE_POPOVER", 
    "POPOVER_DESTROYED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.backport.backport_pop_over.IAppLoader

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

### gui.impl.backport.backport_pop_over.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.IAppLoader"
}

### gui.impl.backport.backport_pop_over.PopOverViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "isCloseBtnVisible"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.backport.backport_pop_over.PopOverViewImpl.isCloseBtnVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_pop_over.PopOverViewImpl"
}

### gui.impl.backport.backport_pop_over.ViewModel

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

### gui.impl.backport.backport_pop_over.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewModel"
}

### gui.impl.backport.backport_pop_over.ViewSettings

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

### gui.impl.backport.backport_pop_over.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over.ViewSettings"
}

### gui.impl.backport.backport_pop_over.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_pop_over.ViewSettings"
}

### gui.impl.backport.backport_pop_over.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_pop_over.ViewSettings"
}

### gui.impl.backport.backport_pop_over.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_pop_over.ViewSettings"
}

### gui.impl.backport.backport_pop_over.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_pop_over.ViewSettings"
}

### gui.impl.backport.backport_pop_over.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.backport.backport_pop_over.ViewSettings"
}

### gui.impl.backport.backport_pop_over._PopOverData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PopOverData(alias, args)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alias", 
    "args"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.backport.backport_pop_over._PopOverData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over._PopOverData"
}

### gui.impl.backport.backport_pop_over._PopOverData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PopOverData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over._PopOverData"
}

### gui.impl.backport.backport_pop_over._PopOverData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PopOverData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.backport.backport_pop_over._PopOverData"
}

### gui.impl.backport.backport_pop_over._PopOverData.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_pop_over._PopOverData"
}

### gui.impl.backport.backport_pop_over._PopOverData.args

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.backport.backport_pop_over._PopOverData"
}

### gui.impl.backport.backport_pop_over._logger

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

### gui.impl.backport.backport_pop_over.createPopOverData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.backport_pop_over.namedtuple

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

- gui.impl.backport.backport_pop_over.BackportPopOverContent — DECLARES_METHOD → gui.impl.backport.backport_pop_over.BackportPopOverContent._BackportPopOverContent__onPopOverDestroy (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.BackportPopOverContent — DECLARES_METHOD → gui.impl.backport.backport_pop_over.BackportPopOverContent._finalize (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.BackportPopOverContent — DECLARES_METHOD → gui.impl.backport.backport_pop_over.BackportPopOverContent._initialize (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.BackportPopOverContent — INHERITS → gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.backport.backport_pop_over.HidePopoverEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.fini (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.init (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — DECLARES_METHOD → gui.impl.backport.backport_pop_over.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.backport.backport_pop_over.PopOverViewImpl — DECLARES_PROPERTY → gui.impl.backport.backport_pop_over.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- gui.impl.backport.backport_pop_over.PopOverViewImpl — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._getArray (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._getBool (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._getMap (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._getReal (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._getResource (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._getString (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._getValue (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._getView (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._initialize (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._setArray (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._setBool (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._setMap (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._setReal (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._setResource (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._setString (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._setValue (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._setView (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel.commit (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel.hold (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel.rollback (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewModel.transaction (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.backport.backport_pop_over.ViewSettings — DECLARES_METHOD → gui.impl.backport.backport_pop_over.ViewSettings.clear (Runtime class dictionary)
- gui.impl.backport.backport_pop_over.ViewSettings — DECLARES_PROPERTY → gui.impl.backport.backport_pop_over.ViewSettings.flags (Runtime property descriptor)
- gui.impl.backport.backport_pop_over.ViewSettings — DECLARES_PROPERTY → gui.impl.backport.backport_pop_over.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.backport.backport_pop_over.ViewSettings — DECLARES_PROPERTY → gui.impl.backport.backport_pop_over.ViewSettings.model (Runtime property descriptor)
- gui.impl.backport.backport_pop_over.ViewSettings — DECLARES_PROPERTY → gui.impl.backport.backport_pop_over.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.backport.backport_pop_over.ViewSettings — DECLARES_PROPERTY → gui.impl.backport.backport_pop_over.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.backport.backport_pop_over.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.backport.backport_pop_over._PopOverData — DECLARES_METHOD → gui.impl.backport.backport_pop_over._PopOverData._asdict (Runtime class dictionary)
- gui.impl.backport.backport_pop_over._PopOverData — DECLARES_METHOD → gui.impl.backport.backport_pop_over._PopOverData._make (Runtime class dictionary)
- gui.impl.backport.backport_pop_over._PopOverData — DECLARES_METHOD → gui.impl.backport.backport_pop_over._PopOverData._replace (Runtime class dictionary)
- gui.impl.backport.backport_pop_over._PopOverData — DECLARES_PROPERTY → gui.impl.backport.backport_pop_over._PopOverData.alias (Runtime property descriptor)
- gui.impl.backport.backport_pop_over._PopOverData — DECLARES_PROPERTY → gui.impl.backport.backport_pop_over._PopOverData.args (Runtime property descriptor)
- gui.impl.backport.backport_pop_over._PopOverData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.backport.backport_pop_over — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.backport.backport_pop_over — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.backport.backport_pop_over — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:29Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 81 relationships.

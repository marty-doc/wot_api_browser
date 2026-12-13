# gui.Scaleform.daapi.view.external_components runtime API

- Module: gui.Scaleform.daapi.view.external_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:39Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.external_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "DAAPIRootBridge", 
    "EVENT_BUS_SCOPE", 
    "ExternalFlashComponent", 
    "ExternalFlashSettings", 
    "FlashComponentWrapper", 
    "IExternalFlashComponent", 
    "_ExternalComponentState", 
    "absolute_import", 
    "events", 
    "g_eventBus", 
    "namedtuple", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.external_components.DAAPIRootBridge

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_DAAPIRootBridge__initCallback", 
    "_DAAPIRootBridge__isInited", 
    "_DAAPIRootBridge__pyScript", 
    "_DAAPIRootBridge__rootPath", 
    "_onSWFInited", 
    "clear", 
    "setPyScript"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.external_components.DAAPIRootBridge._onSWFInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.DAAPIRootBridge"
}

### gui.Scaleform.daapi.view.external_components.DAAPIRootBridge.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.DAAPIRootBridge"
}

### gui.Scaleform.daapi.view.external_components.DAAPIRootBridge.setPyScript

- Kind: method
- Signature: (self, pyScript)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.DAAPIRootBridge"
}

### gui.Scaleform.daapi.view.external_components.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.external_components.ExternalFlashComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ExternalFlashComponent__invokeUnregisterEvent", 
    "_ExternalFlashComponent__tryToInvokeRegisterEvent", 
    "afterCreate", 
    "alias", 
    "close", 
    "createExternalComponent", 
    "getScale", 
    "getSize", 
    "invokeRegisterComponentForReplay", 
    "owner", 
    "setOwner", 
    "setScale", 
    "setSize", 
    "startPlugins"
  ], 
  "bases": [
    "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
    "gui.Scaleform.daapi.view.external_components.IExternalFlashComponent"
  ]
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashComponent._ExternalFlashComponent__invokeUnregisterEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashComponent._ExternalFlashComponent__tryToInvokeRegisterEvent

- Kind: method
- Signature: (self, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.afterCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.createExternalComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.getScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.getSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.invokeRegisterComponentForReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.owner

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.setOwner

- Kind: method
- Signature: (self, owner)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.setScale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.setSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.startPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ExternalFlashSettings(alias, url, rootPath, initCallback)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alias", 
    "initCallback", 
    "rootPath", 
    "url"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExternalFlashSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExternalFlashSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashSettings.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashSettings.initCallback

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashSettings.rootPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.external_components.ExternalFlashSettings.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.external_components.ExternalFlashSettings"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_FlashComponentWrapper__doActivate", 
    "active", 
    "addExternalCallback", 
    "addExternalCallbacks", 
    "afterCreate", 
    "beforeDelete", 
    "close", 
    "component", 
    "createComponent", 
    "getMember", 
    "handleExternalInterfaceCallback", 
    "isActive", 
    "isVisible", 
    "movie", 
    "moviePath", 
    "movieUid", 
    "removeAllCallbacks", 
    "removeExternalCallback", 
    "removeExternalCallbacks", 
    "setVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper._FlashComponentWrapper__doActivate

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.active

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.addExternalCallback

- Kind: method
- Signature: (self, command, function)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.addExternalCallbacks

- Kind: method
- Signature: (self, commands)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.afterCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.beforeDelete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.component

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.createComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.getMember

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.handleExternalInterfaceCallback

- Kind: method
- Signature: (self, command, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.movie

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.moviePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.movieUid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.removeAllCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.removeExternalCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.removeExternalCallbacks

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.setVisible

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.FlashComponentWrapper"
}

### gui.Scaleform.daapi.view.external_components.IExternalFlashComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "close", 
    "setOwner"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.external_components.IExternalFlashComponent.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.IExternalFlashComponent"
}

### gui.Scaleform.daapi.view.external_components.IExternalFlashComponent.setOwner

- Kind: method
- Signature: (self, owner)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.external_components.IExternalFlashComponent"
}

### gui.Scaleform.daapi.view.external_components._ExternalComponentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CLOSED", 
    "CREATED", 
    "DESTROYED", 
    "INITED", 
    "REGISTERED", 
    "UNDEFINED", 
    "UNREGISTERED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.external_components.namedtuple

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

- gui.Scaleform.daapi.view.external_components.DAAPIRootBridge — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.DAAPIRootBridge._onSWFInited (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.DAAPIRootBridge — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.DAAPIRootBridge.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.DAAPIRootBridge — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.DAAPIRootBridge.setPyScript (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.DAAPIRootBridge — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.external_components.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.external_components.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent._ExternalFlashComponent__invokeUnregisterEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent._ExternalFlashComponent__tryToInvokeRegisterEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.afterCreate (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.createExternalComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.getScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.getSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.invokeRegisterComponentForReplay (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.setOwner (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.setSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.ExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.startPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.ExternalFlashComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.external_components.ExternalFlashComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent.owner (Runtime property descriptor)
- gui.Scaleform.daapi.view.external_components.ExternalFlashComponent — INHERITS → gui.Scaleform.daapi.view.external_components.IExternalFlashComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.external_components.ExternalFlashComponent — INHERITS → gui.Scaleform.flash_wrapper.FlashComponentWrapper (Runtime class __bases__)
- gui.Scaleform.daapi.view.external_components.ExternalFlashSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.ExternalFlashSettings._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.ExternalFlashSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.ExternalFlashSettings._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.ExternalFlashSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.ExternalFlashSettings._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.ExternalFlashSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.external_components.ExternalFlashSettings.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.external_components.ExternalFlashSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.external_components.ExternalFlashSettings.initCallback (Runtime property descriptor)
- gui.Scaleform.daapi.view.external_components.ExternalFlashSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.external_components.ExternalFlashSettings.rootPath (Runtime property descriptor)
- gui.Scaleform.daapi.view.external_components.ExternalFlashSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.external_components.ExternalFlashSettings.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.external_components.ExternalFlashSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper._FlashComponentWrapper__doActivate (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.active (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.addExternalCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.addExternalCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.afterCreate (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.beforeDelete (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.createComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.getMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.handleExternalInterfaceCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.removeAllCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.removeExternalCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.removeExternalCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_PROPERTY → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.component (Runtime property descriptor)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_PROPERTY → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.isActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_PROPERTY → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.movie (Runtime property descriptor)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_PROPERTY → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.moviePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — DECLARES_PROPERTY → gui.Scaleform.daapi.view.external_components.FlashComponentWrapper.movieUid (Runtime property descriptor)
- gui.Scaleform.daapi.view.external_components.FlashComponentWrapper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.external_components.IExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.IExternalFlashComponent.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.IExternalFlashComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.external_components.IExternalFlashComponent.setOwner (Runtime class dictionary)
- gui.Scaleform.daapi.view.external_components.IExternalFlashComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.external_components._ExternalComponentState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.external_components — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.external_components — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:39Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 56 relationships.

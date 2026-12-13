# gui.Scaleform.framework.entities.BaseDAAPIComponent runtime API

- Module: gui.Scaleform.framework.entities.BaseDAAPIComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:17Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.entities.BaseDAAPIComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "BaseDAAPIComponentMeta", 
    "BaseDAAPIModule", 
    "EVENT_BUS_SCOPE", 
    "IGuiLoader", 
    "_logger", 
    "_registerReloadedComponent", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "logging", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_BaseDAAPIComponent__destroyPythonComponents", 
    "_BaseDAAPIComponent__fireRegisteringEvent", 
    "_BaseDAAPIComponent__unregisterPythonComponent", 
    "_dispose", 
    "_disposeWithReloading", 
    "_invalidate", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "components", 
    "componentsSnapshot", 
    "getActive", 
    "getAlias", 
    "getComponent", 
    "guiLoader", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "reloadComponents", 
    "setActive", 
    "setAlias", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta"
  ]
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Kind: method
- Signature: (self, event, componentPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Kind: method
- Signature: (self, alias, viewPy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._disposeWithReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.componentsSnapshot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.reloadComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_disposeS", 
    "as_populateS", 
    "getAlias", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
  ]
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.as_disposeS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.as_populateS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.registerFlashComponent

- Kind: method
- Signature: (self, component, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_destroy", 
    "_getPyReloading", 
    "_populate", 
    "_printOverrideError", 
    "app", 
    "setEnvironment", 
    "setFlashObject", 
    "setPyReloading"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta"
  ]
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._getPyReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._printOverrideError

- Kind: method
- Signature: (self, methodName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.setEnvironment

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.setFlashObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.setPyReloading

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.EVENT_BUS_SCOPE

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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader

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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent._logger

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

### gui.Scaleform.framework.entities.BaseDAAPIComponent._registerReloadedComponent

- Kind: function
- Signature: (viewPy, componentsSnapshot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.as_disposeS (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.as_populateS (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.getAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._dispose (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.getActive (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.setActive (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.components (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._destroy (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._getPyReloading (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._populate (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._printOverrideError (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.setEnvironment (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.setFlashObject (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.setPyReloading (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.app (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_METHOD → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.entities.BaseDAAPIComponent — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.framework.entities.BaseDAAPIComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.framework.entities.BaseDAAPIComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:17Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 53 relationships.

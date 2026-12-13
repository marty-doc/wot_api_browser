# gui.Scaleform.framework.package_layout runtime API

- Module: gui.Scaleform.framework.package_layout
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:21Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.package_layout

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GroupedViewSettings", 
    "IGuiLoader", 
    "POP_UP_CRITERIA", 
    "PackageBusinessHandler", 
    "PackageImporter", 
    "SFViewLoadParams", 
    "SequenceIDGenerator", 
    "SoftException", 
    "ViewEventType", 
    "WindowLayer", 
    "_addListener", 
    "_logger", 
    "_removeListener", 
    "absolute_import", 
    "context_menu", 
    "dependency", 
    "g_eventBus", 
    "g_overrideScaleFormViewsConfig", 
    "importlib", 
    "logging", 
    "viewvalues"
  ]
}

### gui.Scaleform.framework.package_layout.EVENT_BUS_SCOPE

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

### gui.Scaleform.framework.package_layout.GroupedViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getDAAPIObject", 
    "replaceSettings", 
    "toImmutableSettings"
  ], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.framework.package_layout.GroupedViewSettings.getDAAPIObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.GroupedViewSettings"
}

### gui.Scaleform.framework.package_layout.GroupedViewSettings.replaceSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.GroupedViewSettings"
}

### gui.Scaleform.framework.package_layout.GroupedViewSettings.toImmutableSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.GroupedViewSettings"
}

### gui.Scaleform.framework.package_layout.IGuiLoader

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

### gui.Scaleform.framework.package_layout.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

### gui.Scaleform.framework.package_layout.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

### gui.Scaleform.framework.package_layout.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

### gui.Scaleform.framework.package_layout.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

### gui.Scaleform.framework.package_layout.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

### gui.Scaleform.framework.package_layout.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

### gui.Scaleform.framework.package_layout.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

### gui.Scaleform.framework.package_layout.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

### gui.Scaleform.framework.package_layout.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

### gui.Scaleform.framework.package_layout.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

### gui.Scaleform.framework.package_layout.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

### gui.Scaleform.framework.package_layout.POP_UP_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_PackageBusinessHandler__counter", 
    "_PackageBusinessHandler__getContainer", 
    "_PackageBusinessHandler__loadViewHandler", 
    "_app", 
    "_appNS", 
    "_listeners", 
    "_scope", 
    "bringViewToFront", 
    "findViewByAlias", 
    "findViewByName", 
    "fini", 
    "getAppNS", 
    "getScope", 
    "init", 
    "loadView", 
    "loadViewByCtxEvent", 
    "loadViewBySharedEvent", 
    "loadViewWithDefName", 
    "loadViewWithGenName", 
    "setApp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageImporter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_PackageImporter__guiLoader", 
    "_aliases", 
    "_contextMenuTypes", 
    "_getHandlesWithoutExtensionOverride", 
    "_handlers", 
    "_loadPackage", 
    "_stateMachineConfigurators", 
    "getAliasesByPackage", 
    "getLoadedPackages", 
    "isPackageLoaded", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.package_layout.PackageImporter._getHandlesWithoutExtensionOverride

- Kind: method
- Signature: (self, handlers, arenaGuiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageImporter"
}

### gui.Scaleform.framework.package_layout.PackageImporter._loadPackage

- Kind: method
- Signature: (self, path, arenaGuiType, isExtention)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageImporter"
}

### gui.Scaleform.framework.package_layout.PackageImporter.getAliasesByPackage

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageImporter"
}

### gui.Scaleform.framework.package_layout.PackageImporter.getLoadedPackages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageImporter"
}

### gui.Scaleform.framework.package_layout.PackageImporter.isPackageLoaded

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageImporter"
}

### gui.Scaleform.framework.package_layout.PackageImporter.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageImporter"
}

### gui.Scaleform.framework.package_layout.PackageImporter.unload

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageImporter"
}

### gui.Scaleform.framework.package_layout.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.framework.package_layout.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.SFViewLoadParams"
}

### gui.Scaleform.framework.package_layout.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.package_layout.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.SequenceIDGenerator"
}

### gui.Scaleform.framework.package_layout.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.SequenceIDGenerator"
}

### gui.Scaleform.framework.package_layout.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.SequenceIDGenerator"
}

### gui.Scaleform.framework.package_layout.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.package_layout.SequenceIDGenerator"
}

### gui.Scaleform.framework.package_layout.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.SequenceIDGenerator"
}

### gui.Scaleform.framework.package_layout.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.framework.package_layout.ViewEventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DESTROY_GUI_IMPL_VIEW", 
    "DESTROY_VIEW", 
    "LOAD_GUI_IMPL_VIEW", 
    "LOAD_VIEW", 
    "LOAD_VIEWS_CHAIN", 
    "PRELOAD_VIEW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.framework.package_layout.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.framework.package_layout._addListener

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.framework.package_layout._logger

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

### gui.Scaleform.framework.package_layout._removeListener

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.framework.package_layout.viewvalues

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

- gui.Scaleform.framework.package_layout.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.framework.package_layout.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.framework.package_layout.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.framework.package_layout.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.GroupedViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.IGuiLoader — DECLARES_METHOD → gui.Scaleform.framework.package_layout.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.IGuiLoader — DECLARES_METHOD → gui.Scaleform.framework.package_layout.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.package_layout.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.package_layout.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.package_layout.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.package_layout.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.package_layout.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.package_layout.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.package_layout.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.package_layout.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.framework.package_layout.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.POP_UP_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageBusinessHandler.fini (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageBusinessHandler.getScope (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageBusinessHandler.init (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadView (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageBusinessHandler.setApp (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.PackageImporter — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageImporter._getHandlesWithoutExtensionOverride (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageImporter — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageImporter._loadPackage (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageImporter — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageImporter.getAliasesByPackage (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageImporter — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageImporter.getLoadedPackages (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageImporter — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageImporter.isPackageLoaded (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageImporter — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageImporter.load (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageImporter — DECLARES_METHOD → gui.Scaleform.framework.package_layout.PackageImporter.unload (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageImporter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.SFViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.framework.package_layout.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.framework.package_layout.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.framework.package_layout.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.framework.package_layout.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.framework.package_layout.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.framework.package_layout.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.ViewEventType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.package_layout — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.package_layout — IMPORTS → gui.Scaleform.framework.managers.context_menu (Runtime module namespace reference)
- gui.Scaleform.framework.package_layout — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.framework.package_layout — IMPORTS → importlib (Runtime module namespace reference)
- gui.Scaleform.framework.package_layout — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:21Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 58 relationships.

# gui.game_control.links_handlers.InternalLinksHandler runtime API

- Module: gui.game_control.links_handlers.InternalLinksHandler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:04Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### gui.game_control.links_handlers.InternalLinksHandler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "IBrowserController", 
    "IInternalLinksController", 
    "InternalLinksHandler", 
    "LOG_ERROR", 
    "URLMacros", 
    "_LISTENERS", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "g_eventBus", 
    "iteritems"
  ]
}

### gui.game_control.links_handlers.InternalLinksHandler.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addFilterHandler", 
    "delBrowser", 
    "getAllBrowsers", 
    "getBrowser", 
    "load", 
    "onBrowserAdded", 
    "onBrowserDeleted", 
    "removeFilterHandler"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.addFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IBrowserController"
}

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.delBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IBrowserController"
}

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.getAllBrowsers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IBrowserController"
}

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.getBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IBrowserController"
}

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IBrowserController"
}

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.removeFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IBrowserController"
}

### gui.game_control.links_handlers.InternalLinksHandler.IInternalLinksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getURL"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.links_handlers.InternalLinksHandler.IInternalLinksController.getURL

- Kind: method
- Signature: (self, name, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IInternalLinksController"
}

### gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_InternalLinksHandler__openInternalBrowse", 
    "browserCtrl", 
    "fini", 
    "getURL", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.game_control.IInternalLinksController"
  ]
}

### gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler._InternalLinksHandler__openInternalBrowse

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler"
}

### gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler"
}

### gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler.getURL

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler"
}

### gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler"
}

### gui.game_control.links_handlers.InternalLinksHandler.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.links_handlers.InternalLinksHandler.URLMacros

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.links_handlers.InternalLinksHandler.URLMacros._getUserMacrosName

- Kind: method
- Signature: (self, macros)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.URLMacros"
}

### gui.game_control.links_handlers.InternalLinksHandler.URLMacros._replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.URLMacros"
}

### gui.game_control.links_handlers.InternalLinksHandler.URLMacros.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.URLMacros"
}

### gui.game_control.links_handlers.InternalLinksHandler.URLMacros.hasMarcos

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.URLMacros"
}

### gui.game_control.links_handlers.InternalLinksHandler.URLMacros.parse

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.URLMacros"
}

### gui.game_control.links_handlers.InternalLinksHandler.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.links_handlers.InternalLinksHandler.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.links_handlers.InternalLinksHandler.iteritems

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

- gui.game_control.links_handlers.InternalLinksHandler.IBrowserController — DECLARES_METHOD → gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.IBrowserController — DECLARES_METHOD → gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.delBrowser (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.IBrowserController — DECLARES_METHOD → gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.IBrowserController — DECLARES_METHOD → gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.getBrowser (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.IBrowserController — DECLARES_METHOD → gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.load (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.IBrowserController — DECLARES_METHOD → gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.IBrowserController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.links_handlers.InternalLinksHandler.IInternalLinksController — DECLARES_METHOD → gui.game_control.links_handlers.InternalLinksHandler.IInternalLinksController.getURL (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.IInternalLinksController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler._InternalLinksHandler__openInternalBrowse (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler.fini (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler.getURL (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler — DECLARES_METHOD → gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler.init (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler — INHERITS → skeletons.gui.game_control.IInternalLinksController (Runtime class __bases__)
- gui.game_control.links_handlers.InternalLinksHandler.URLMacros — DECLARES_METHOD → gui.game_control.links_handlers.InternalLinksHandler.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.URLMacros — DECLARES_METHOD → gui.game_control.links_handlers.InternalLinksHandler.URLMacros._replace (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.URLMacros — DECLARES_METHOD → gui.game_control.links_handlers.InternalLinksHandler.URLMacros.clear (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.URLMacros — DECLARES_METHOD → gui.game_control.links_handlers.InternalLinksHandler.URLMacros.hasMarcos (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.URLMacros — DECLARES_METHOD → gui.game_control.links_handlers.InternalLinksHandler.URLMacros.parse (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.URLMacros — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.links_handlers.InternalLinksHandler — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.game_control.links_handlers.InternalLinksHandler — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:48Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 22 relationships.

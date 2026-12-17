# gui.game_control.links_handlers.InternalLinksHandler runtime API

- Module: gui.game_control.links_handlers.InternalLinksHandler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:36Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### gui.game_control.links_handlers.InternalLinksHandler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "attribute_count": 8, 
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
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.delBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browserID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.getAllBrowsers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IBrowserController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.getBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browserID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IBrowserController", 
  "signature_details": {
    "arg_count": 17, 
    "argument_names": [
      "self", 
      "url", 
      "title", 
      "showActionBtn", 
      "showWaiting", 
      "browserID", 
      "isAsync", 
      "browserSize", 
      "isDefault", 
      "callback", 
      "showCloseBtn", 
      "useBrowserWindow", 
      "isModal", 
      "showCreateWaiting", 
      "handlers", 
      "showBrowserCallback", 
      "isSolidBorder"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True", 
      "True", 
      "", 
      "False", 
      "", 
      "True", 
      "", 
      "False", 
      "True", 
      "False", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.removeFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.IInternalLinksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IInternalLinksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/InternalLinksHandler.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler.getURL

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links_handlers/InternalLinksHandler.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.URLMacros

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.URLMacros", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "macros"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.URLMacros._replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.URLMacros", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.URLMacros.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.URLMacros", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.URLMacros.hasMarcos

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.URLMacros", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.URLMacros.parse

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.URLMacros", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.links_handlers.InternalLinksHandler.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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

- 2026-12-17T12:08:36Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 22 relationships.

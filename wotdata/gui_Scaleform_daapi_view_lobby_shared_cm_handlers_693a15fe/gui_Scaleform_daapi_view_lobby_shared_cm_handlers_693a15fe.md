# gui.Scaleform.daapi.view.lobby.shared.cm_handlers runtime API

- Module: gui.Scaleform.daapi.view.lobby.shared.cm_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:34:04Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AbstractContextMenuHandler", 
    "CMLabel", 
    "ContextMenu", 
    "R", 
    "StorageOptionCustomData", 
    "_makeMenuLabel", 
    "absolute_import", 
    "backport", 
    "inspect", 
    "option"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_AbstractContextMenuHandler__makeOptDataDefaults", 
    "_clearFlashValues", 
    "_dispatchChanges", 
    "_generateOptions", 
    "_initFlashValues", 
    "_makeItem", 
    "_makeSeparator", 
    "app", 
    "cmProxy", 
    "fini", 
    "getCMInfo", 
    "getOptions", 
    "makeItem", 
    "onOptionSelect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler._AbstractContextMenuHandler__makeOptDataDefaults

- Kind: method
- Signature: (optInitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "optInitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler._clearFlashValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler._dispatchChanges

- Kind: method
- Signature: (self, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "options"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler._makeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "cls", 
      "optId", 
      "optLabel", 
      "optInitData", 
      "optSubMenu", 
      "linkage", 
      "iconType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler._makeSeparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler.cmProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler.getCMInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler.getOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler.makeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "cls", 
      "optId", 
      "optLabel", 
      "optInitData", 
      "optSubMenu", 
      "linkage", 
      "iconType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler.onOptionSelect

- Kind: method
- Signature: (self, optionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.CMLabel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ACTIVATE", 
    "ADD_TO_COMPARE", 
    "BUY", 
    "BUY_MORE", 
    "CONVERT_BLUEPRINT", 
    "CONVERT_BLUEPRINT_MAX", 
    "DECONSTRUCT", 
    "EXCHANGE", 
    "GO_TO_COLLECTION", 
    "INFORMATION", 
    "NATION_CHANGE", 
    "PREVIEW", 
    "PREVIEW_CUSTOMIZATION", 
    "REMOVE", 
    "RESTORE", 
    "SALE_OPTION", 
    "SELL", 
    "SHOW_BLUEPRINT", 
    "SHOW_IN_HANGAR", 
    "STATS", 
    "UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_generateOptions", 
    "_getOptionCustomData", 
    "_initFlashValues", 
    "_isVisible", 
    "_makeOption"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu._getOptionCustomData

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu._makeOption

- Kind: method
- Signature: (self, label, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "label", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.StorageOptionCustomData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "asDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.StorageOptionCustomData.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.StorageOptionCustomData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers._makeMenuLabel

- Kind: function
- Signature: (label, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "label", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.shared.cm_handlers.option

- Kind: function
- Signature: (order, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "order", 
      "label"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler._AbstractContextMenuHandler__makeOptDataDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler._clearFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler._dispatchChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler._makeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler._makeSeparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler.getCMInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler.getOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler.makeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler.app (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler.cmProxy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.AbstractContextMenuHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.CMLabel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu._makeOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu — INHERITS → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.StorageOptionCustomData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.StorageOptionCustomData.asDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers.StorageOptionCustomData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shared.cm_handlers — IMPORTS → inspect (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:34:04Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 26 relationships.

# gui.Scaleform.framework.managers.context_menu runtime API

- Module: gui.Scaleform.framework.managers.context_menu
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:29Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.managers.context_menu

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AbstractContextMenuCollectEventsHandler", 
    "AbstractContextMenuHandler", 
    "CM_BUY_COLOR", 
    "ContextMenuManager", 
    "ContextMenuManagerMeta", 
    "Event", 
    "EventManager", 
    "InputHandler", 
    "Keys", 
    "LOG_WARNING", 
    "SoftException", 
    "_SEPARATOR_ID", 
    "_getHandlerClass", 
    "_handlers", 
    "absolute_import", 
    "inspect", 
    "registerHandlers", 
    "unregisterHandlers", 
    "weakref"
  ]
}

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getContexMenuHandler", 
    "onOptionSelect"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
  ]
}

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler._getContexMenuHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler.onOptionSelect

- Kind: method
- Signature: (self, optionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler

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

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._AbstractContextMenuHandler__makeOptDataDefaults

- Kind: method
- Signature: (optInitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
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

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._clearFlashValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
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

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._dispatchChanges

- Kind: method
- Signature: (self, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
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

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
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

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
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

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._makeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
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

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._makeSeparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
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

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
}

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.cmProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
}

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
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

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.getCMInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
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

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.getOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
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

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.makeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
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

### gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.onOptionSelect

- Kind: method
- Signature: (self, optionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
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

### gui.Scaleform.framework.managers.context_menu.CM_BUY_COLOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ContextMenuManager__disposeHandler", 
    "_ContextMenuManager__isMenuActive", 
    "_ContextMenuManager__onKeyDown", 
    "_dispose", 
    "_onOptionsChanged", 
    "_sendOptionsToFlash", 
    "getCurrentHandler", 
    "onHide", 
    "onOptionSelect", 
    "pyHide", 
    "requestOptions", 
    "show"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ContextMenuManagerMeta.ContextMenuManagerMeta"
  ]
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager._ContextMenuManager__disposeHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager._ContextMenuManager__isMenuActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager._ContextMenuManager__onKeyDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager._onOptionsChanged

- Kind: method
- Signature: (self, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "options"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager._sendOptionsToFlash

- Kind: method
- Signature: (self, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "options"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager.getCurrentHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager.onHide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager.onOptionSelect

- Kind: method
- Signature: (self, optionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager.pyHide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager.requestOptions

- Kind: method
- Signature: (self, handlerType, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "handlerType", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManager.show

- Kind: method
- Signature: (self, menuType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "menuType", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_hideS", 
    "as_setOptionsS", 
    "as_showS", 
    "onHide", 
    "onOptionSelect", 
    "requestOptions"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.as_hideS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContextMenuManagerMeta.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.as_setOptionsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContextMenuManagerMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.as_showS

- Kind: method
- Signature: (self, type, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "type", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContextMenuManagerMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.onHide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContextMenuManagerMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.onOptionSelect

- Kind: method
- Signature: (self, optionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optionId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContextMenuManagerMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.requestOptions

- Kind: method
- Signature: (self, type, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "type", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/ContextMenuManagerMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.Scaleform.framework.managers.context_menu.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.context_menu.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.context_menu.EventManager"
}

### gui.Scaleform.framework.managers.context_menu.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.context_menu.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.LOG_WARNING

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
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.framework.managers.context_menu.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.framework.managers.context_menu._SEPARATOR_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.framework.managers.context_menu._getHandlerClass

- Kind: function
- Signature: (handlerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "handlerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.registerHandlers

- Kind: function
- Signature: (*handlers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.context_menu.unregisterHandlers

- Kind: function
- Signature: (*handlerTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/context_menu.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler._getContexMenuHandler (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler — INHERITS → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._AbstractContextMenuHandler__makeOptDataDefaults (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._clearFlashValues (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._dispatchChanges (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._makeItem (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler._makeSeparator (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.fini (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.getCMInfo (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.getOptions (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.makeItem (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler — DECLARES_PROPERTY → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.app (Runtime property descriptor)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler — DECLARES_PROPERTY → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler.cmProxy (Runtime property descriptor)
- gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.as_hideS (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.as_setOptionsS (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.as_showS (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.onHide (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta.requestOptions (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManagerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.ContextMenuManager._ContextMenuManager__disposeHandler (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.ContextMenuManager._ContextMenuManager__isMenuActive (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.ContextMenuManager._ContextMenuManager__onKeyDown (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.ContextMenuManager._dispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.ContextMenuManager._onOptionsChanged (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.ContextMenuManager._sendOptionsToFlash (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.ContextMenuManager.getCurrentHandler (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.ContextMenuManager.onHide (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.ContextMenuManager.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.ContextMenuManager.pyHide (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.ContextMenuManager.requestOptions (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.ContextMenuManager.show (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.ContextMenuManager — INHERITS → gui.Scaleform.framework.entities.abstract.ContextMenuManagerMeta.ContextMenuManagerMeta (Runtime class __bases__)
- gui.Scaleform.framework.managers.context_menu.EventManager — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.EventManager.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.EventManager — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.EventManager.register (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.EventManager — DECLARES_PROPERTY → gui.Scaleform.framework.managers.context_menu.EventManager.hasAnyListener (Runtime property descriptor)
- gui.Scaleform.framework.managers.context_menu.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.context_menu.Event — DECLARES_METHOD → gui.Scaleform.framework.managers.context_menu.Event.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.context_menu.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.Scaleform.framework.managers.context_menu.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.framework.managers.context_menu — IMPORTS → Keys (Runtime module namespace reference)
- gui.Scaleform.framework.managers.context_menu — IMPORTS → gui.InputHandler (Runtime module namespace reference)
- gui.Scaleform.framework.managers.context_menu — IMPORTS → inspect (Runtime module namespace reference)
- gui.Scaleform.framework.managers.context_menu — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:29Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 49 relationships.

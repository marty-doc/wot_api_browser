# gui.Scaleform.managers.PopoverManager runtime API

- Module: gui.Scaleform.managers.PopoverManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:43:32Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### gui.Scaleform.managers.PopoverManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HidePopoverEvent", 
    "LOG_ERROR", 
    "PopoverManager", 
    "PopoverManagerMeta", 
    "SFViewLoadParams", 
    "absolute_import"
  ]
}

### gui.Scaleform.managers.PopoverManager.HidePopoverEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "HIDE_POPOVER", 
    "POPOVER_DESTROYED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.managers.PopoverManager.LOG_ERROR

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

### gui.Scaleform.managers.PopoverManager.PopoverManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_PopoverManager__handlerDestroyPopover", 
    "destroy", 
    "requestHidePopover", 
    "requestShowPopover"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.PopoverManagerMeta.PopoverManagerMeta"
  ]
}

### gui.Scaleform.managers.PopoverManager.PopoverManager._PopoverManager__handlerDestroyPopover

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.PopoverManager.PopoverManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/PopoverManager.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.PopoverManager.PopoverManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.PopoverManager.PopoverManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/PopoverManager.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.PopoverManager.PopoverManager.requestHidePopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.PopoverManager.PopoverManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/PopoverManager.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.PopoverManager.PopoverManager.requestShowPopover

- Kind: method
- Signature: (self, alias, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.PopoverManager.PopoverManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/PopoverManager.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.PopoverManager.PopoverManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_onPopoverDestroyS", 
    "requestHidePopover", 
    "requestShowPopover"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.managers.PopoverManager.PopoverManagerMeta.as_onPopoverDestroyS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.PopoverManager.PopoverManagerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/PopoverManagerMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.PopoverManager.PopoverManagerMeta.requestHidePopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.PopoverManager.PopoverManagerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/PopoverManagerMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.PopoverManager.PopoverManagerMeta.requestShowPopover

- Kind: method
- Signature: (self, alias, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.PopoverManager.PopoverManagerMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/PopoverManagerMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.PopoverManager.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.managers.PopoverManager.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.PopoverManager.SFViewLoadParams"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.managers.PopoverManager.HidePopoverEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.managers.PopoverManager.PopoverManagerMeta — DECLARES_METHOD → gui.Scaleform.managers.PopoverManager.PopoverManagerMeta.as_onPopoverDestroyS (Runtime class dictionary)
- gui.Scaleform.managers.PopoverManager.PopoverManagerMeta — DECLARES_METHOD → gui.Scaleform.managers.PopoverManager.PopoverManagerMeta.requestHidePopover (Runtime class dictionary)
- gui.Scaleform.managers.PopoverManager.PopoverManagerMeta — DECLARES_METHOD → gui.Scaleform.managers.PopoverManager.PopoverManagerMeta.requestShowPopover (Runtime class dictionary)
- gui.Scaleform.managers.PopoverManager.PopoverManagerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.managers.PopoverManager.PopoverManager — DECLARES_METHOD → gui.Scaleform.managers.PopoverManager.PopoverManager._PopoverManager__handlerDestroyPopover (Runtime class dictionary)
- gui.Scaleform.managers.PopoverManager.PopoverManager — DECLARES_METHOD → gui.Scaleform.managers.PopoverManager.PopoverManager.destroy (Runtime class dictionary)
- gui.Scaleform.managers.PopoverManager.PopoverManager — DECLARES_METHOD → gui.Scaleform.managers.PopoverManager.PopoverManager.requestHidePopover (Runtime class dictionary)
- gui.Scaleform.managers.PopoverManager.PopoverManager — DECLARES_METHOD → gui.Scaleform.managers.PopoverManager.PopoverManager.requestShowPopover (Runtime class dictionary)
- gui.Scaleform.managers.PopoverManager.PopoverManager — INHERITS → gui.Scaleform.framework.entities.abstract.PopoverManagerMeta.PopoverManagerMeta (Runtime class __bases__)
- gui.Scaleform.managers.PopoverManager.SFViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.managers.PopoverManager.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.managers.PopoverManager.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:43:32Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 12 relationships.

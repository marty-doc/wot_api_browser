# gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:03Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AbstractPopOverView", 
    "SmartPopOverViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_dispose", 
    "_handlerHidePopover", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/AbstractPopOverView.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView._handlerHidePopover

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/AbstractPopOverView.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/AbstractPopOverView.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_setPositionKeyPointS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta.as_setPositionKeyPointS

- Kind: method
- Signature: (self, valX, valY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "valX", 
      "valY"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SmartPopOverViewMeta.py", 
    "first_line": 11, 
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

- gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView._handlerHidePopover (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.AbstractPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta.as_setPositionKeyPointS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:03Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.

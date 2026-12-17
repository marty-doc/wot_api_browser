# gui.Scaleform.framework.entities.abstract.AbstractPopOverView runtime API

- Module: gui.Scaleform.framework.entities.abstract.AbstractPopOverView
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:58Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.entities.abstract.AbstractPopOverView

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AbstractPopOverView", 
    "HidePopoverEvent", 
    "PopOverViewMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView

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

### gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView", 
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

### gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView._handlerHidePopover

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView", 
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

### gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView", 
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

### gui.Scaleform.framework.entities.abstract.AbstractPopOverView.HidePopoverEvent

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

### gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setArrowDirectionS", 
    "as_setArrowPositionS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta"
  ]
}

### gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta.as_setArrowDirectionS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PopOverViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta.as_setArrowPositionS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/PopOverViewMeta.py", 
    "first_line": 16, 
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

- gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView._dispose (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView._handlerHidePopover (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView._populate (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.AbstractPopOverView.AbstractPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.abstract.AbstractPopOverView.HidePopoverEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta.as_setArrowDirectionS (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta.as_setArrowPositionS (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.AbstractPopOverView.PopOverViewMeta — INHERITS → gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:58Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.

# gui.Scaleform.daapi.view.meta.BaseRallyViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.BaseRallyViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:37:37Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.BaseRallyViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AbstractRallyView", 
    "BaseRallyViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.AbstractRallyView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.AbstractRallyViewMeta.AbstractRallyViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.AbstractRallyView.setData

- Kind: method
- Signature: (self, initialData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.AbstractRallyView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initialData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/AbstractRallyView.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_setCoolDownS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta.as_setCoolDownS

- Kind: method
- Signature: (self, value, requestId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "requestId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyViewMeta.py", 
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

- gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.AbstractRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.AbstractRallyView.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.AbstractRallyView — INHERITS → gui.Scaleform.daapi.view.meta.AbstractRallyViewMeta.AbstractRallyViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta.as_setCoolDownS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:37:37Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.

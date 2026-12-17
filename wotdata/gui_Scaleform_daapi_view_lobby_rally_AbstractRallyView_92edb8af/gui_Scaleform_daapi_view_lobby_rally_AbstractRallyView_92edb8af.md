# gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView runtime API

- Module: gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:33:14Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AbstractRallyView", 
    "AbstractRallyViewMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView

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

### gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView.setData

- Kind: method
- Signature: (self, initialData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView", 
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

### gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_getPyAliasS", 
    "as_loadBrowserS", 
    "as_setPyAliasS", 
    "viewSize"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta.as_getPyAliasS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AbstractRallyViewMeta.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta.as_loadBrowserS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AbstractRallyViewMeta.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta.as_setPyAliasS

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AbstractRallyViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta.viewSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AbstractRallyViewMeta.py", 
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

- gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta.as_getPyAliasS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta.as_loadBrowserS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta.as_setPyAliasS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta.viewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyViewMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.AbstractRallyView.AbstractRallyView — INHERITS → gui.Scaleform.daapi.view.meta.AbstractRallyViewMeta.AbstractRallyViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:33:14Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.

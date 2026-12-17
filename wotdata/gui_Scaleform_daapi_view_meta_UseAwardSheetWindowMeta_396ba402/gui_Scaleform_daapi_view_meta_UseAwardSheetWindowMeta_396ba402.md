# gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:25Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AbstractWindowView", 
    "UseAwardSheetWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_populate", 
    "onTryClosing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/AbstractWindowView.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/AbstractWindowView.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "accept", 
    "as_setDataS", 
    "as_setSettingsS", 
    "cancel"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta.accept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/UseAwardSheetWindowMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta.as_setDataS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/UseAwardSheetWindowMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta.as_setSettingsS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/UseAwardSheetWindowMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta.cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/UseAwardSheetWindowMeta.py", 
    "first_line": 15, 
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

- gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta.accept (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta.as_setSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta.cancel (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:25Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.

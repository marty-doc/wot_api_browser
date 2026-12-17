# gui.Scaleform.daapi.view.meta.SimpleWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.SimpleWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:00Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AbstractWindowView", 
    "SimpleWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView", 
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

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView", 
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

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setButtonsS", 
    "as_setImageS", 
    "as_setTextS", 
    "as_setWindowTitleS", 
    "onBtnClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setButtonsS

- Kind: method
- Signature: (self, buttonsList, align, btnWidth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "buttonsList", 
      "align", 
      "btnWidth"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SimpleWindowMeta.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setImageS

- Kind: method
- Signature: (self, imgPath, imgBottomMargin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "imgPath", 
      "imgBottomMargin"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SimpleWindowMeta.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setTextS

- Kind: method
- Signature: (self, header, descrition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "header", 
      "descrition"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SimpleWindowMeta.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setWindowTitleS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SimpleWindowMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.onBtnClick

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SimpleWindowMeta.py", 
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

- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setButtonsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setImageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.as_setWindowTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta.onBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleWindowMeta.SimpleWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:00Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.

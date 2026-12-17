# gui.Scaleform.daapi.view.meta.SimpleDialogMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.SimpleDialogMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:39:59Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AbstractWindowView", 
    "SimpleDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView", 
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

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView", 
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

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setButtonEnablingS", 
    "as_setButtonFocusS", 
    "as_setButtonsS", 
    "as_setTextS", 
    "as_setTitleS", 
    "onButtonClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setButtonEnablingS

- Kind: method
- Signature: (self, id, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "id", 
      "isEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SimpleDialogMeta.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setButtonFocusS

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SimpleDialogMeta.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setButtonsS

- Kind: method
- Signature: (self, buttonNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "buttonNames"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SimpleDialogMeta.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setTextS

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SimpleDialogMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setTitleS

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "title"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SimpleDialogMeta.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.onButtonClick

- Kind: method
- Signature: (self, buttonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "buttonId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SimpleDialogMeta.py", 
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

- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setButtonEnablingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setButtonFocusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setButtonsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.as_setTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta.onButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:39:59Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.

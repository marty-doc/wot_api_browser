# gui.Scaleform.daapi.view.meta.WGNCDialogMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.WGNCDialogMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:51Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "SimpleDialogMeta", 
    "WGNCDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta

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

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setButtonEnablingS

- Kind: method
- Signature: (self, id, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta", 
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

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setButtonFocusS

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta", 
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

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setButtonsS

- Kind: method
- Signature: (self, buttonNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta", 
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

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setTextS

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta", 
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

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setTitleS

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta", 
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

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.onButtonClick

- Kind: method
- Signature: (self, buttonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta", 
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

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta.WGNCDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.WGNCDialogMeta.WGNCDialogMeta.doAction

- Kind: method
- Signature: (self, actionId, isButtonClicked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WGNCDialogMeta.WGNCDialogMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionId", 
      "isButtonClicked"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WGNCDialogMeta.py", 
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

- gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setButtonEnablingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setButtonFocusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setButtonsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.as_setTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta.onButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCDialogMeta.SimpleDialogMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.WGNCDialogMeta.WGNCDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WGNCDialogMeta.WGNCDialogMeta.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WGNCDialogMeta.WGNCDialogMeta — INHERITS → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:51Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.

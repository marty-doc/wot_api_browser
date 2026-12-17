# gui.Scaleform.daapi.view.dialogs.CheckBoxDialog runtime API

- Module: gui.Scaleform.daapi.view.dialogs.CheckBoxDialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:50Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CheckBoxDialog", 
    "ConfirmDialogMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_callHandler", 
    "_dispose", 
    "_populate", 
    "onWindowClose", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog._callHandler

- Kind: method
- Signature: (self, success, selected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "success", 
      "selected"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/CheckBoxDialog.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/CheckBoxDialog.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/CheckBoxDialog.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/CheckBoxDialog.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog.submit

- Kind: method
- Signature: (self, selected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selected"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/CheckBoxDialog.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setSettingsS", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta.as_setSettingsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConfirmDialogMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta.submit

- Kind: method
- Signature: (self, selected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selected"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConfirmDialogMeta.py", 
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

- gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog._callHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.CheckBoxDialog — INHERITS → gui.Scaleform.daapi.view.meta.ConfirmDialogMeta.ConfirmDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta.as_setSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.CheckBoxDialog.ConfirmDialogMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:50Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.

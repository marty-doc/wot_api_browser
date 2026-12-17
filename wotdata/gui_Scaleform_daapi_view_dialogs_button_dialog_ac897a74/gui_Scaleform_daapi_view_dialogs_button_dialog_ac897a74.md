# gui.Scaleform.daapi.view.dialogs.button_dialog runtime API

- Module: gui.Scaleform.daapi.view.dialogs.button_dialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:49Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.dialogs.button_dialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ButtonDialog", 
    "SimpleDialog", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.ButtonDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_callHandler"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog"
  ]
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.ButtonDialog._callHandler

- Kind: method
- Signature: (self, buttonID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.button_dialog.ButtonDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "buttonID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/button_dialog.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SimpleDialog__setMessage", 
    "_callHandler", 
    "_dispose", 
    "_populate", 
    "_timerCallback", 
    "getCurrentScope", 
    "onButtonClick", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._SimpleDialog__setMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SimpleDialog.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._callHandler

- Kind: method
- Signature: (self, buttonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "buttonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SimpleDialog.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SimpleDialog.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SimpleDialog.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._timerCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SimpleDialog.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SimpleDialog.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog.onButtonClick

- Kind: method
- Signature: (self, buttonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "buttonId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SimpleDialog.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SimpleDialog.py", 
    "first_line": 67, 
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

- gui.Scaleform.daapi.view.dialogs.button_dialog.ButtonDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.button_dialog.ButtonDialog._callHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.button_dialog.ButtonDialog — INHERITS → gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._SimpleDialog__setMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._callHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog._timerCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog.onButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.button_dialog.SimpleDialog — INHERITS → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:49Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.

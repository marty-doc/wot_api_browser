# gui.Scaleform.daapi.view.dialogs.IconDialog runtime API

- Module: gui.Scaleform.daapi.view.dialogs.IconDialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:55Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.dialogs.IconDialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IconDialog", 
    "IconDialogMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.IconDialogMeta.IconDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/IconDialog.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/IconDialog.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_setIconS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog"
  ]
}

### gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialogMeta.as_setIconS

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "path"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/IconDialogMeta.py", 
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

- gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialogMeta.as_setIconS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog — INHERITS → gui.Scaleform.daapi.view.meta.IconDialogMeta.IconDialogMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:55Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.

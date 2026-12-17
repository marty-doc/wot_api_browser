# gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog runtime API

- Module: gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:37:06Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "WGNCDialog", 
    "WGNCDialogMeta", 
    "absolute_import", 
    "g_wgncProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_dispose", 
    "_populate", 
    "doAction", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WGNCDialogMeta.WGNCDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/wgnc/WGNCDialog.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/wgnc/WGNCDialog.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog.doAction

- Kind: method
- Signature: (self, actionId, isButtonClicked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionId", 
      "isButtonClicked"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/wgnc/WGNCDialog.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/wgnc/WGNCDialog.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialogMeta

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

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialogMeta.doAction

- Kind: method
- Signature: (self, actionId, isButtonClicked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialogMeta", 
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

- gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialogMeta.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialogMeta — INHERITS → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog.WGNCDialog — INHERITS → gui.Scaleform.daapi.view.meta.WGNCDialogMeta.WGNCDialogMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:37:06Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.

# gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow runtime API

- Module: gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:37:07Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DIALOG_BUTTON_ID", 
    "DialogsInterface", 
    "EVENT_BUS_SCOPE", 
    "WGNCPollWindow", 
    "WGNCPollWindowMeta", 
    "absolute_import", 
    "adisp_process", 
    "events", 
    "g_wgncProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.DIALOG_BUTTON_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CLOSE", 
    "HYPERLINK", 
    "SUBMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_WGNCPollWindow__handlePollWindowClose", 
    "_WGNCPollWindow__populateData", 
    "_dispose", 
    "_populate", 
    "onBtnClick", 
    "onLinkClick", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow._WGNCPollWindow__handlePollWindowClose

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/wgnc/WGNCPollWindow.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow._WGNCPollWindow__populateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/wgnc/WGNCPollWindow.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/wgnc/WGNCPollWindow.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/wgnc/WGNCPollWindow.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow.onBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/wgnc/WGNCPollWindow.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow.onLinkClick

- Kind: method
- Signature: (self, actions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/wgnc/WGNCPollWindow.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow.onWindowClose

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setButtonLblS", 
    "as_setTextS", 
    "as_setWindowTitleS", 
    "onBtnClick", 
    "onLinkClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta.as_setButtonLblS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WGNCPollWindowMeta.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta.as_setTextS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WGNCPollWindowMeta.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta.as_setWindowTitleS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WGNCPollWindowMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta.onBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WGNCPollWindowMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta.onLinkClick

- Kind: method
- Signature: (self, actions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actions"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/WGNCPollWindowMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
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

- gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.DIALOG_BUTTON_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta.as_setButtonLblS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta.as_setTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta.as_setWindowTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta.onBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta.onLinkClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow._WGNCPollWindow__handlePollWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow._WGNCPollWindow__populateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow.onBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow.onLinkClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow.WGNCPollWindow — INHERITS → gui.Scaleform.daapi.view.meta.WGNCPollWindowMeta.WGNCPollWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow — IMPORTS → gui.shared.events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:37:07Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 18 relationships.

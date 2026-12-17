# gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:37:36Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AbstractRallyWindow", 
    "BaseRallyMainWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_AbstractRallyWindow__onClose", 
    "_dispose", 
    "_doLeave", 
    "_doSelect", 
    "_getPythonAlias", 
    "_onRegisterFlashComponent", 
    "_requestViewLoad", 
    "getFlashAliases", 
    "getPythonAliases", 
    "minimizing", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow._AbstractRallyWindow__onClose

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/AbstractRallyWindow.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/AbstractRallyWindow.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow._doLeave

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow", 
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

### gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow._doSelect

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow", 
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

### gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow._getPythonAlias

- Kind: method
- Signature: (self, flashAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/AbstractRallyWindow.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/AbstractRallyWindow.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow._requestViewLoad

- Kind: method
- Signature: (self, flashAlias, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flashAlias", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/AbstractRallyWindow.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow.getFlashAliases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/AbstractRallyWindow.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow.getPythonAliases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/AbstractRallyWindow.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow.minimizing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/AbstractRallyWindow.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/AbstractRallyWindow.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.BaseRallyMainWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getClientID", 
    "onBackClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.AbstractRallyWindow.AbstractRallyWindow"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.BaseRallyMainWindowMeta.getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.BaseRallyMainWindowMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyMainWindowMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.BaseRallyMainWindowMeta.onBackClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.BaseRallyMainWindowMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyMainWindowMeta.py", 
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

- gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow._AbstractRallyWindow__onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow._doLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow._doSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow._getPythonAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow._requestViewLoad (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow.getFlashAliases (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow.getPythonAliases (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow.minimizing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow — INHERITS → gui.Scaleform.daapi.view.meta.AbstractRallyWindowMeta.AbstractRallyWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.AbstractRallyWindow — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.BaseRallyMainWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.BaseRallyMainWindowMeta.getClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.BaseRallyMainWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.BaseRallyMainWindowMeta.onBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyMainWindowMeta.BaseRallyMainWindowMeta — INHERITS → gui.Scaleform.daapi.view.lobby.rally.AbstractRallyWindow.AbstractRallyWindow (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:37:36Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 16 relationships.

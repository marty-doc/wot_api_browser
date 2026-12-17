# gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:37:35Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseRallyIntroViewMeta", 
    "BaseRallyView"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyIntroViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_checkCoolDowns", 
    "_dispose", 
    "_doLeave", 
    "_handleSetPrebattleCoolDown", 
    "_populate", 
    "_startListening", 
    "_stopListening", 
    "getCoolDownRequests", 
    "setData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.shared.utils.MethodsRules.MethodsRules"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._checkCoolDowns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyView.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyView.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._doLeave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isExit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyView.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._handleSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyView.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._populate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._startListening

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyView.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView.getCoolDownRequests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyView.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView.setData

- Kind: method
- Signature: (self, initialData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "initialData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/rally/BaseRallyView.py", 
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

- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyIntroViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._checkCoolDowns (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._doLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._startListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView._stopListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView.getCoolDownRequests (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView — INHERITS → gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BaseRallyIntroViewMeta.BaseRallyView — INHERITS → gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:37:35Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 13 relationships.

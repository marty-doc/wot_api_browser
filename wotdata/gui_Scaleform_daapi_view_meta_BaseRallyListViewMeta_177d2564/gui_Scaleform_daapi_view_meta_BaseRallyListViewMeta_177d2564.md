# gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:37:35Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseRallyListViewMeta", 
    "BaseRallyView"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_getSearchDPS", 
    "as_selectByIDS", 
    "as_selectByIndexS", 
    "as_setDetailsS", 
    "as_setVehiclesTitleS", 
    "getRallyDetails"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView"
  ]
}

### gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta.as_getSearchDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyListViewMeta.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta.as_selectByIDS

- Kind: method
- Signature: (self, rallyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rallyID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyListViewMeta.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta.as_selectByIndexS

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyListViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta.as_setDetailsS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyListViewMeta.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta.as_setVehiclesTitleS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyListViewMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta.getRallyDetails

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BaseRallyListViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView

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

### gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView._checkCoolDowns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView", 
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

### gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView", 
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

### gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView._doLeave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView", 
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

### gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView._handleSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView", 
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

### gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView._populate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView", 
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

### gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView._startListening

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView", 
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

### gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView._stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView", 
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

### gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView.getCoolDownRequests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView", 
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

### gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView.setData

- Kind: method
- Signature: (self, initialData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView", 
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

- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta.as_getSearchDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta.as_selectByIDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta.as_selectByIndexS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta.as_setDetailsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta.as_setVehiclesTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta.getRallyDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyListViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.rally.BaseRallyView.BaseRallyView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView._checkCoolDowns (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView._doLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView._handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView._startListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView._stopListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView.getCoolDownRequests (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView.setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView — INHERITS → gui.Scaleform.daapi.view.meta.BaseRallyViewMeta.BaseRallyViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BaseRallyListViewMeta.BaseRallyView — INHERITS → gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:37:35Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 19 relationships.

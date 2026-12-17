# gui.shared.actions.chains runtime API

- Module: gui.shared.actions.chains
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:36Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.shared.actions.chains

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ActionsChain", 
    "BigWorld", 
    "Event", 
    "LOG_DEBUG", 
    "absolute_import"
  ]
}

### gui.shared.actions.chains.ActionsChain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ActionsChain__goToNextAction", 
    "_ActionsChain__tick", 
    "_ActionsChain__timeLoop", 
    "isActive", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.actions.chains.ActionsChain._ActionsChain__goToNextAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.actions.chains.ActionsChain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/actions/chains.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.actions.chains.ActionsChain._ActionsChain__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.actions.chains.ActionsChain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/actions/chains.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.actions.chains.ActionsChain._ActionsChain__timeLoop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.actions.chains.ActionsChain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/actions/chains.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.actions.chains.ActionsChain.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.chains.ActionsChain"
}

### gui.shared.actions.chains.ActionsChain.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.actions.chains.ActionsChain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/actions/chains.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.actions.chains.ActionsChain.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.actions.chains.ActionsChain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/actions/chains.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.actions.chains.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.actions.chains.ActionsChain — DECLARES_METHOD → gui.shared.actions.chains.ActionsChain._ActionsChain__goToNextAction (Runtime class dictionary)
- gui.shared.actions.chains.ActionsChain — DECLARES_METHOD → gui.shared.actions.chains.ActionsChain._ActionsChain__tick (Runtime class dictionary)
- gui.shared.actions.chains.ActionsChain — DECLARES_METHOD → gui.shared.actions.chains.ActionsChain._ActionsChain__timeLoop (Runtime class dictionary)
- gui.shared.actions.chains.ActionsChain — DECLARES_METHOD → gui.shared.actions.chains.ActionsChain.start (Runtime class dictionary)
- gui.shared.actions.chains.ActionsChain — DECLARES_METHOD → gui.shared.actions.chains.ActionsChain.stop (Runtime class dictionary)
- gui.shared.actions.chains.ActionsChain — DECLARES_PROPERTY → gui.shared.actions.chains.ActionsChain.isActive (Runtime property descriptor)
- gui.shared.actions.chains.ActionsChain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.actions.chains — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.actions.chains — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:36Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 9 relationships.

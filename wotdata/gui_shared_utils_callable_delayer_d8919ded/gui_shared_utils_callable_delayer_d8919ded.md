# gui.shared.utils.callable_delayer runtime API

- Module: gui.shared.utils.callable_delayer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:09Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.shared.utils.callable_delayer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CallableDelayer", 
    "Event", 
    "WeakMethodProxy", 
    "absolute_import", 
    "delayUntilParentWindowReady", 
    "typing", 
    "weakref"
  ]
}

### gui.shared.utils.callable_delayer.CallableDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_CallableDelayer__removeWrapper", 
    "_CleanupWrapper", 
    "clear", 
    "delayUntilEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.callable_delayer.CallableDelayer._CallableDelayer__removeWrapper

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.callable_delayer.CallableDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wrapper"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/callable_delayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.callable_delayer.CallableDelayer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.callable_delayer.CallableDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/callable_delayer.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.callable_delayer.CallableDelayer.delayUntilEvent

- Kind: method
- Signature: (self, event, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.callable_delayer.CallableDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/callable_delayer.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.callable_delayer.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.shared.utils.callable_delayer.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.callable_delayer.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.callable_delayer.WeakMethodProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.callable_delayer.delayUntilParentWindowReady

- Kind: function
- Signature: (delayer, view, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "delayer", 
      "view", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/callable_delayer.py", 
    "first_line": 71, 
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

- gui.shared.utils.callable_delayer.CallableDelayer — DECLARES_METHOD → gui.shared.utils.callable_delayer.CallableDelayer._CallableDelayer__removeWrapper (Runtime class dictionary)
- gui.shared.utils.callable_delayer.CallableDelayer — DECLARES_METHOD → gui.shared.utils.callable_delayer.CallableDelayer.clear (Runtime class dictionary)
- gui.shared.utils.callable_delayer.CallableDelayer — DECLARES_METHOD → gui.shared.utils.callable_delayer.CallableDelayer.delayUntilEvent (Runtime class dictionary)
- gui.shared.utils.callable_delayer.CallableDelayer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.callable_delayer.Event — DECLARES_METHOD → gui.shared.utils.callable_delayer.Event.clear (Runtime class dictionary)
- gui.shared.utils.callable_delayer.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.shared.utils.callable_delayer.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.callable_delayer — IMPORTS → typing (Runtime module namespace reference)
- gui.shared.utils.callable_delayer — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:09Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 9 relationships.

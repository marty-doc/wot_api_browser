# ThunderStrike runtime API

- Module: ThunderStrike
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:38Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### ThunderStrike

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "Event", 
    "LOG_DEBUG_DEV", 
    "ThunderStrike", 
    "absolute_import"
  ]
}

### ThunderStrike.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### ThunderStrike.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ThunderStrike.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### ThunderStrike.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ThunderStrike.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ThunderStrike.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ThunderStrike.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### ThunderStrike.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ThunderStrike.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ThunderStrike.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ThunderStrike.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ThunderStrike.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ThunderStrike.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ThunderStrike.Event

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

### ThunderStrike.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ThunderStrike.Event", 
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

### ThunderStrike.LOG_DEBUG_DEV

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

### ThunderStrike.ThunderStrike

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "hitThunderStrike"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### ThunderStrike.ThunderStrike.hitThunderStrike

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ThunderStrike.ThunderStrike", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/ThunderStrike.py", 
    "first_line": 17, 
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

- ThunderStrike.CallbackDelayer — DECLARES_METHOD → ThunderStrike.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- ThunderStrike.CallbackDelayer — DECLARES_METHOD → ThunderStrike.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- ThunderStrike.CallbackDelayer — DECLARES_METHOD → ThunderStrike.CallbackDelayer.delayCallback (Runtime class dictionary)
- ThunderStrike.CallbackDelayer — DECLARES_METHOD → ThunderStrike.CallbackDelayer.destroy (Runtime class dictionary)
- ThunderStrike.CallbackDelayer — DECLARES_METHOD → ThunderStrike.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- ThunderStrike.CallbackDelayer — DECLARES_METHOD → ThunderStrike.CallbackDelayer.stopCallback (Runtime class dictionary)
- ThunderStrike.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- ThunderStrike.Event — DECLARES_METHOD → ThunderStrike.Event.clear (Runtime class dictionary)
- ThunderStrike.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- ThunderStrike.ThunderStrike — DECLARES_METHOD → ThunderStrike.ThunderStrike.hitThunderStrike (Runtime class dictionary)
- ThunderStrike.ThunderStrike — INHERITS → BigWorld.Entity (Runtime class __bases__)
- ThunderStrike.ThunderStrike — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- ThunderStrike — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:38Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 13 relationships.

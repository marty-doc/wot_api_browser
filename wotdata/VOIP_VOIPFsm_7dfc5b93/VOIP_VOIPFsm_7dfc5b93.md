# VOIP.VOIPFsm runtime API

- Module: VOIP.VOIPFsm
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:19Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### VOIP.VOIPFsm

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Event", 
    "VOIPFsm", 
    "VOIP_FSM_STATE", 
    "_STATE", 
    "_STATE_NAMES", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "viewitems"
  ]
}

### VOIP.VOIPFsm.VOIPFsm

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_VOIPFsm__setState", 
    "getState", 
    "inNoneState", 
    "reset", 
    "start", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VOIP.VOIPFsm.VOIPFsm._VOIPFsm__setState

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPFsm.VOIPFsm", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPFsm.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPFsm.VOIPFsm.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPFsm.VOIPFsm", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPFsm.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPFsm.VOIPFsm.inNoneState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPFsm.VOIPFsm", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPFsm.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPFsm.VOIPFsm.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPFsm.VOIPFsm", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPFsm.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPFsm.VOIPFsm.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPFsm.VOIPFsm", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPFsm.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPFsm.VOIPFsm.update

- Kind: method
- Signature: (self, voip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPFsm.VOIPFsm", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "voip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPFsm.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPFsm.VOIP_FSM_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "INITIALIZED", 
    "INITIALIZING", 
    "JOINED_CHANNEL", 
    "JOINING_CHANNEL", 
    "LEAVING_CHANNEL", 
    "LOGGED_IN", 
    "LOGGING_IN", 
    "LOGGING_OUT", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VOIP.VOIPFsm._STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "INITIALIZED", 
    "INITIALIZING", 
    "JOINED_CHANNEL", 
    "JOINING_CHANNEL", 
    "LEAVING_CHANNEL", 
    "LOGGED_IN", 
    "LOGGING_IN", 
    "LOGGING_OUT", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VOIP.VOIPFsm._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### VOIP.VOIPFsm.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VOIP.VOIPFsm.VOIPFsm — DECLARES_METHOD → VOIP.VOIPFsm.VOIPFsm._VOIPFsm__setState (Runtime class dictionary)
- VOIP.VOIPFsm.VOIPFsm — DECLARES_METHOD → VOIP.VOIPFsm.VOIPFsm.getState (Runtime class dictionary)
- VOIP.VOIPFsm.VOIPFsm — DECLARES_METHOD → VOIP.VOIPFsm.VOIPFsm.inNoneState (Runtime class dictionary)
- VOIP.VOIPFsm.VOIPFsm — DECLARES_METHOD → VOIP.VOIPFsm.VOIPFsm.reset (Runtime class dictionary)
- VOIP.VOIPFsm.VOIPFsm — DECLARES_METHOD → VOIP.VOIPFsm.VOIPFsm.start (Runtime class dictionary)
- VOIP.VOIPFsm.VOIPFsm — DECLARES_METHOD → VOIP.VOIPFsm.VOIPFsm.update (Runtime class dictionary)
- VOIP.VOIPFsm.VOIPFsm — INHERITS → __builtin__.object (Runtime class __bases__)
- VOIP.VOIPFsm.VOIP_FSM_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- VOIP.VOIPFsm._STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- VOIP.VOIPFsm — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- VOIP.VOIPFsm — IMPORTS → Event (Runtime module namespace reference)
- VOIP.VOIPFsm — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:19Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 12 relationships.

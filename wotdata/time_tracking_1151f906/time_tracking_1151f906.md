# time_tracking runtime API

- Module: time_tracking
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:38Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### time_tracking

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "DEFAULT_TICK_LENGTH", 
    "DEFAULT_TIME_LIMIT", 
    "IS_BASEAPP", 
    "IS_CELLAPP", 
    "LOG_TIME_WARNING", 
    "LOG_WARNING", 
    "SERVER_TICK_LENGTH", 
    "TimeTracker", 
    "absolute_import", 
    "division", 
    "incrTickOverspends", 
    "logTimeTracker", 
    "round_py2_style", 
    "sys", 
    "time", 
    "timetracked", 
    "wraps"
  ]
}

### time_tracking.DEFAULT_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### time_tracking.DEFAULT_TIME_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### time_tracking.IS_BASEAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### time_tracking.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### time_tracking.LOG_TIME_WARNING

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "spentTime", 
      "context", 
      "tickLength"
    ], 
    "code_flags": 24647, 
    "defaults": [
      "", 
      "0.1"
    ], 
    "filename": "scripts/common/time_tracking.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### time_tracking.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### time_tracking.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### time_tracking.TimeTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "checkpoint"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### time_tracking.TimeTracker.checkpoint

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "time_tracking.TimeTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/time_tracking.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### time_tracking.incrTickOverspends

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/time_tracking.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### time_tracking.logTimeTracker

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/time_tracking.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### time_tracking.round_py2_style

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### time_tracking.time

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "time() -> floating point number\n\nReturn the current time in seconds since the Epoch.\nFractions of a second may be present if the system clock provides them.", 
    "kind": "native_callable"
  }
}

### time_tracking.timetracked

- Kind: function
- Signature: (func=, context=, timeLimit=0.02, tickLength=0.1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "func", 
      "context", 
      "timeLimit", 
      "tickLength"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "", 
      "0.02", 
      "0.1"
    ], 
    "filename": "scripts/common/time_tracking.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### time_tracking.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "wrapped", 
      "assigned", 
      "updated"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 39, 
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

- time_tracking.TimeTracker — DECLARES_METHOD → time_tracking.TimeTracker.checkpoint (Runtime class dictionary)
- time_tracking.TimeTracker — INHERITS → __builtin__.object (Runtime class __bases__)
- time_tracking — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:38Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 3 relationships.

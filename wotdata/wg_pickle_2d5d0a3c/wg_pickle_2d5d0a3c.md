# wg_pickle runtime API

- Module: wg_pickle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:55Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### wg_pickle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BadPickleGet", 
    "PickleError", 
    "PicklingError", 
    "UnpickleableError", 
    "UnpicklingError", 
    "WGPickleOptimizationSettings", 
    "dump", 
    "dumps", 
    "load", 
    "loads"
  ]
}

### wg_pickle.BadPickleGet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "wg_pickle.UnpicklingError"
  ]
}

### wg_pickle.PickleError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### wg_pickle.PicklingError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "wg_pickle.PickleError"
  ]
}

### wg_pickle.UnpickleableError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "wg_pickle.PicklingError"
  ]
}

### wg_pickle.UnpicklingError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "wg_pickle.PickleError"
  ]
}

### wg_pickle.WGPickleOptimizationSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  INT

  ALL

  FLOAT

  STRING

  LONG

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "FLOAT", 
    "INT", 
    "LONG", 
    "STRING", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### wg_pickle.WGPickleOptimizationSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "wg_pickle.WGPickleOptimizationSettings"
}

### wg_pickle.dump

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

dump(obj, file) -- Write an object in pickle format to the given file.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "dump(obj, file) -- Write an object in pickle format to the given file.", 
    "kind": "native_callable"
  }
}

### wg_pickle.dumps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

dumps(obj) -- Return a string containing an object in pickle format.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "dumps(obj) -- Return a string containing an object in pickle format.", 
    "kind": "native_callable"
  }
}

### wg_pickle.load

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

load(file, optimizations) -- Load a pickle from the given file

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "load(file, optimizations) -- Load a pickle from the given file", 
    "kind": "native_callable"
  }
}

### wg_pickle.loads

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

loads(string, optimizations) -- Load a pickle from the given string

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "loads(string, optimizations) -- Load a pickle from the given string", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- wg_pickle.BadPickleGet — INHERITS → wg_pickle.UnpicklingError (Runtime class __bases__)
- wg_pickle.PickleError — INHERITS → exceptions.Exception (Runtime class __bases__)
- wg_pickle.PicklingError — INHERITS → wg_pickle.PickleError (Runtime class __bases__)
- wg_pickle.UnpickleableError — INHERITS → wg_pickle.PicklingError (Runtime class __bases__)
- wg_pickle.UnpicklingError — INHERITS → wg_pickle.PickleError (Runtime class __bases__)
- wg_pickle.WGPickleOptimizationSettings — DECLARES_PROPERTY → wg_pickle.WGPickleOptimizationSettings.name (Runtime property descriptor)
- wg_pickle.WGPickleOptimizationSettings — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:55Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 7 relationships.

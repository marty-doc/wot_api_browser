# gui.doc_loaders.WindowsStoredDataLoader runtime API

- Module: gui.doc_loaders.WindowsStoredDataLoader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:02Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.doc_loaders.WindowsStoredDataLoader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "Settings", 
    "WindowsStoredDataLoader", 
    "absolute_import", 
    "base64compat", 
    "lmap", 
    "pickle"
  ]
}

### gui.doc_loaders.WindowsStoredDataLoader.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.WindowsStoredDataLoader.LOG_ERROR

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
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "flush", 
    "load"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader.flush

- Kind: method
- Signature: (self, mask, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mask", 
      "records"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/WindowsStoredDataLoader.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/WindowsStoredDataLoader.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.doc_loaders.WindowsStoredDataLoader.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader — DECLARES_METHOD → gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader.flush (Runtime class dictionary)
- gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader — DECLARES_METHOD → gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader.load (Runtime class dictionary)
- gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.WindowsStoredDataLoader — IMPORTS → Settings (Runtime module namespace reference)
- gui.doc_loaders.WindowsStoredDataLoader — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- gui.doc_loaders.WindowsStoredDataLoader — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:02Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.

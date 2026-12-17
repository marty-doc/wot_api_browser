# excepthook runtime API

- Module: excepthook
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:38Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### excepthook

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "IS_BASEAPP", 
    "_ENABLE_EXTENDED_TRACEBACK", 
    "_LINE_LIMIT", 
    "_MAX_DEPTH", 
    "_MAX_OBJECT_SIZE", 
    "_SEQUENCE_TYPES", 
    "absolute_import", 
    "extendedTracebackAsList", 
    "extendedTracebackAsString", 
    "formatLocation", 
    "format_exception_only", 
    "getLocationFromCode", 
    "init", 
    "linecache", 
    "sys", 
    "viewitems", 
    "viewvalues", 
    "wraps"
  ]
}

### excepthook.IS_BASEAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### excepthook._ENABLE_EXTENDED_TRACEBACK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### excepthook._LINE_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### excepthook._MAX_DEPTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### excepthook._MAX_OBJECT_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### excepthook.extendedTracebackAsList

- Kind: function
- Signature: (fileNameToTrim, wrapperName, orgName, exctype, value, traceback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "fileNameToTrim", 
      "wrapperName", 
      "orgName", 
      "exctype", 
      "value", 
      "traceback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/excepthook.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### excepthook.extendedTracebackAsString

- Kind: function
- Signature: (fileNameToTrim, wrapperName, orgName, etype, value, tb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "fileNameToTrim", 
      "wrapperName", 
      "orgName", 
      "etype", 
      "value", 
      "tb"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/excepthook.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### excepthook.formatLocation

- Kind: function
- Signature: (filename, lineno, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "filename", 
      "lineno", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/excepthook.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### excepthook.format_exception_only

- Kind: function
- Signature: (etype, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "etype", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### excepthook.getLocationFromCode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "fileNameToTrim", 
      "code", 
      "lineno"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/excepthook.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### excepthook.init

- Kind: function
- Signature: (enableExtendedTraceBack, fileNameToTrim)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "enableExtendedTraceBack", 
      "fileNameToTrim"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/excepthook.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### excepthook.viewitems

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

### excepthook.viewvalues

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
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### excepthook.wraps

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

- excepthook — IMPORTS → BigWorld (Runtime module namespace reference)
- excepthook — IMPORTS → linecache (Runtime module namespace reference)
- excepthook — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:38Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 3 relationships.

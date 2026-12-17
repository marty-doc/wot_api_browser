# warnings runtime API

- Module: warnings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:21Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### warnings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "WarningMessage", 
    "_OptionError", 
    "_getaction", 
    "_getcategory", 
    "_processoptions", 
    "_setoption", 
    "_show_warning", 
    "catch_warnings", 
    "default_action", 
    "defaultaction", 
    "filters", 
    "filterwarnings", 
    "formatwarning", 
    "linecache", 
    "once_registry", 
    "onceregistry", 
    "resetwarnings", 
    "showwarning", 
    "simplefilter", 
    "sys", 
    "types", 
    "warn", 
    "warn_explicit", 
    "warnpy3k"
  ]
}

### warnings.WarningMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_WARNING_DETAILS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### warnings._OptionError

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

### warnings._getaction

- Kind: function
- Signature: (action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/warnings.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### warnings._getcategory

- Kind: function
- Signature: (category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "category"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/warnings.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### warnings._processoptions

- Kind: function
- Signature: (args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/warnings.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### warnings._setoption

- Kind: function
- Signature: (arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arg"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/warnings.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### warnings._show_warning

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "message", 
      "category", 
      "filename", 
      "lineno", 
      "file", 
      "line"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/warnings.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### warnings.catch_warnings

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

### warnings.default_action

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### warnings.defaultaction

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### warnings.filterwarnings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "action", 
      "message", 
      "category", 
      "module", 
      "lineno", 
      "append"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.type>", 
      "", 
      "0", 
      "0"
    ], 
    "filename": "scripts/common/Lib/warnings.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### warnings.formatwarning

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "message", 
      "category", 
      "filename", 
      "lineno", 
      "line"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/warnings.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### warnings.resetwarnings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/warnings.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### warnings.showwarning

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "message", 
      "category", 
      "filename", 
      "lineno", 
      "file", 
      "line"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### warnings.simplefilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "action", 
      "category", 
      "lineno", 
      "append"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.type>", 
      "0", 
      "0"
    ], 
    "filename": "scripts/common/Lib/warnings.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### warnings.warn

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Issue a warning, or maybe ignore it or raise an exception.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Issue a warning, or maybe ignore it or raise an exception.", 
    "kind": "native_callable"
  }
}

### warnings.warn_explicit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Low-level inferface to warnings functionality.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Low-level inferface to warnings functionality.", 
    "kind": "native_callable"
  }
}

### warnings.warnpy3k

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "message", 
      "category", 
      "stacklevel"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/common/Lib/warnings.py", 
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

- warnings.WarningMessage — INHERITS → __builtin__.object (Runtime class __bases__)
- warnings._OptionError — INHERITS → exceptions.Exception (Runtime class __bases__)
- warnings.catch_warnings — INHERITS → __builtin__.object (Runtime class __bases__)
- warnings — IMPORTS → linecache (Runtime module namespace reference)
- warnings — IMPORTS → sys (Runtime module namespace reference)
- warnings — IMPORTS → types (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:21Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 6 relationships.

# future.moves.urllib.error runtime API

- Module: future.moves.urllib.error
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:35Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### future.moves.urllib.error

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ContentTooShortError", 
    "HTTPError", 
    "PY3", 
    "URLError", 
    "absolute_import", 
    "suspend_hooks"
  ]
}

### future.moves.urllib.error.ContentTooShortError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.IOError"
  ]
}

### future.moves.urllib.error.HTTPError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_HTTPError__super_init", 
    "info", 
    "reason"
  ], 
  "bases": [
    "urllib2.URLError", 
    "urllib.addinfourl"
  ]
}

### future.moves.urllib.error.HTTPError._HTTPError__super_init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.error.HTTPError", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "fp", 
      "headers", 
      "url", 
      "code"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.error.HTTPError.info

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.error.HTTPError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### future.moves.urllib.error.HTTPError.reason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.moves.urllib.error.HTTPError"
}

### future.moves.urllib.error.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.moves.urllib.error.URLError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.IOError"
  ]
}

### future.moves.urllib.error.suspend_hooks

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- future.moves.urllib.error.ContentTooShortError — INHERITS → exceptions.IOError (Runtime class __bases__)
- future.moves.urllib.error.HTTPError — DECLARES_METHOD → future.moves.urllib.error.HTTPError._HTTPError__super_init (Runtime class dictionary)
- future.moves.urllib.error.HTTPError — DECLARES_METHOD → future.moves.urllib.error.HTTPError.info (Runtime class dictionary)
- future.moves.urllib.error.HTTPError — DECLARES_PROPERTY → future.moves.urllib.error.HTTPError.reason (Runtime property descriptor)
- future.moves.urllib.error.HTTPError — INHERITS → urllib.addinfourl (Runtime class __bases__)
- future.moves.urllib.error.HTTPError — INHERITS → urllib2.URLError (Runtime class __bases__)
- future.moves.urllib.error.URLError — INHERITS → exceptions.IOError (Runtime class __bases__)
- future.moves.urllib.error.suspend_hooks — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:35Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.

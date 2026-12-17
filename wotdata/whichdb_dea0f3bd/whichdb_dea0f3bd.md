# whichdb runtime API

- Module: whichdb
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:56Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### whichdb

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_dbmerror", 
    "dbm", 
    "os", 
    "struct", 
    "sys", 
    "whichdb"
  ]
}

### whichdb._dbmerror

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

I/O operation failed.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.EnvironmentError"
  ]
}

### whichdb.dbm

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### whichdb.whichdb

- Kind: function
- Signature: (filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filename"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/whichdb.py", 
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

- whichdb._dbmerror — INHERITS → exceptions.EnvironmentError (Runtime class __bases__)
- whichdb — IMPORTS → os (Runtime module namespace reference)
- whichdb — IMPORTS → struct (Runtime module namespace reference)
- whichdb — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:56Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 4 relationships.

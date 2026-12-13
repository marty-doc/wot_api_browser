# whichdb runtime API

- Module: whichdb
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:28Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### whichdb

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 3, 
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
  "callable": true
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

- 2026-12-13T12:38:28Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 4 relationships.

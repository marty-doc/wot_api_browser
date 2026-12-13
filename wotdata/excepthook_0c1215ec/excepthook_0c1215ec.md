# excepthook runtime API

- Module: excepthook
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:26Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### excepthook

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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
  "callable": true
}

### excepthook.extendedTracebackAsString

- Kind: function
- Signature: (fileNameToTrim, wrapperName, orgName, etype, value, tb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### excepthook.formatLocation

- Kind: function
- Signature: (filename, lineno, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### excepthook.format_exception_only

- Kind: function
- Signature: (etype, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### excepthook.getLocationFromCode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### excepthook.init

- Kind: function
- Signature: (enableExtendedTraceBack, fileNameToTrim)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### excepthook.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### excepthook.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### excepthook.wraps

- Kind: function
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

- excepthook — IMPORTS → BigWorld (Runtime module namespace reference)
- excepthook — IMPORTS → linecache (Runtime module namespace reference)
- excepthook — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:26Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 3 relationships.

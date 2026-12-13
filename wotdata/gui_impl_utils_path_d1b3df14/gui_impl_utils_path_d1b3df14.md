# gui.impl.utils.path runtime API

- Module: gui.impl.utils.path
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:17Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.impl.utils.path

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "GF_RES_PROTOCOL", 
    "_logger", 
    "absolute_import", 
    "basestring", 
    "getAbsoluteUrl", 
    "logging", 
    "normalizeGfImagePath", 
    "typing"
  ]
}

### gui.impl.utils.path.GF_RES_PROTOCOL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CACHED_IMG", 
    "CAMO", 
    "IMG", 
    "PNUM", 
    "SWF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.utils.path._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.utils.path.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.utils.path.getAbsoluteUrl

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.utils.path.normalizeGfImagePath

- Kind: function
- Signature: (imgPath)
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

- gui.impl.utils.path.GF_RES_PROTOCOL — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.utils.path.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.utils.path — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.utils.path — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.utils.path — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:17Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.

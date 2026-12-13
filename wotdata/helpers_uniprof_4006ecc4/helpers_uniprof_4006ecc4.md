# helpers.uniprof runtime API

- Module: helpers.uniprof
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:24Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### helpers.uniprof

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "_IS_REGION_SUPPORTED", 
    "_isRegionSupported", 
    "absolute_import", 
    "enterToRegion", 
    "exitFromRegion", 
    "regionDecorator", 
    "regions"
  ]
}

### helpers.uniprof._IS_REGION_SUPPORTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.uniprof._isRegionSupported

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.uniprof.enterToRegion

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.uniprof.exitFromRegion

- Kind: function
- Signature: (label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.uniprof.regionDecorator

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

- helpers.uniprof — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.uniprof — IMPORTS → helpers.uniprof.regions (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:24Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 2 relationships.

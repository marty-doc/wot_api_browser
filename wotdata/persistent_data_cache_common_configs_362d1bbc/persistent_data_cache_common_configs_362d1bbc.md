# persistent_data_cache_common.configs runtime API

- Module: persistent_data_cache_common.configs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:13Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### persistent_data_cache_common.configs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BasePDCConfig", 
    "SoftException", 
    "absolute_import", 
    "typing"
  ]
}

### persistent_data_cache_common.configs.BasePDCConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "cacheFilePath", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.configs.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- persistent_data_cache_common.configs.BasePDCConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.configs.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- persistent_data_cache_common.configs — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:13Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.

# last_stand_common.ls_utils runtime API

- Module: last_stand_common.ls_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:47Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### last_stand_common.ls_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "TYPE_CHECKING", 
    "_FORMAT_REXP", 
    "_VEH_INFO_ARGS", 
    "absolute_import", 
    "boosters", 
    "formatVehicleInfoString", 
    "getArtefactsIndex", 
    "getShellDescrByName", 
    "nations", 
    "re", 
    "vehicles"
  ]
}

### last_stand_common.ls_utils.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### last_stand_common.ls_utils.formatVehicleInfoString

- Kind: function
- Signature: (fmtStr, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand_common.ls_utils.getArtefactsIndex

- Kind: function
- Signature: (artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand_common.ls_utils.getShellDescrByName

- Kind: function
- Signature: (name)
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

- last_stand_common.ls_utils — IMPORTS → items.vehicles (Runtime module namespace reference)
- last_stand_common.ls_utils — IMPORTS → last_stand_common.ls_utils.boosters (Runtime module namespace reference)
- last_stand_common.ls_utils — IMPORTS → nations (Runtime module namespace reference)
- last_stand_common.ls_utils — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:47Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.

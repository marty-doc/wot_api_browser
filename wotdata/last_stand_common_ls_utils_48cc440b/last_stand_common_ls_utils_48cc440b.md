# last_stand_common.ls_utils runtime API

- Module: last_stand_common.ls_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:26Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### last_stand_common.ls_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "fmtStr", 
      "descr"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/common/last_stand_common/ls_utils/__init__.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.ls_utils.getArtefactsIndex

- Kind: function
- Signature: (artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/common/last_stand_common/ls_utils/__init__.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.ls_utils.getShellDescrByName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/common/last_stand_common/ls_utils/__init__.py", 
    "first_line": 42, 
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

- last_stand_common.ls_utils — IMPORTS → items.vehicles (Runtime module namespace reference)
- last_stand_common.ls_utils — IMPORTS → last_stand_common.ls_utils.boosters (Runtime module namespace reference)
- last_stand_common.ls_utils — IMPORTS → nations (Runtime module namespace reference)
- last_stand_common.ls_utils — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:26Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.

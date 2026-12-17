# frontline_common.frontline_constants runtime API

- Module: frontline_common.frontline_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:06Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### frontline_common.frontline_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "EMPTY_SETUP_RESERVES_MODIFIER", 
    "FLBattleReservesModifier", 
    "RESERVES_MODIFIER_IDS", 
    "RESERVES_MODIFIER_NAMES", 
    "absolute_import", 
    "viewitems"
  ]
}

### frontline_common.frontline_constants.EMPTY_SETUP_RESERVES_MODIFIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### frontline_common.frontline_constants.FLBattleReservesModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FAST", 
    "RANDOM", 
    "STANDARD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline_common.frontline_constants.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline_common.frontline_constants.FLBattleReservesModifier — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:06Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 1 relationships.

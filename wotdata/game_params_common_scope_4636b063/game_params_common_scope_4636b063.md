# game_params_common.scope runtime API

- Module: game_params_common.scope
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:41Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### game_params_common.scope

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CellArenaScopeContext", 
    "GameParamsScopeFlags", 
    "IntEnum", 
    "absolute_import", 
    "cellArenaFilter", 
    "clientFilter", 
    "unique"
  ]
}

### game_params_common.scope.CellArenaScopeContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "bonusCapsOverrides", 
    "bonusType", 
    "gameplayID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### game_params_common.scope.GameParamsScopeFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BASE", 
    "CELL_ARENA", 
    "CLIENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### game_params_common.scope.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### game_params_common.scope.cellArenaFilter

- Kind: function
- Signature: (params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/game_params_common/scope.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### game_params_common.scope.clientFilter

- Kind: function
- Signature: (params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/game_params_common/scope.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### game_params_common.scope.unique

- Kind: function
- Signature: (enumeration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enumeration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 825, 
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

- game_params_common.scope.CellArenaScopeContext — INHERITS → __builtin__.object (Runtime class __bases__)
- game_params_common.scope.GameParamsScopeFlags — INHERITS → enum.IntEnum (Runtime class __bases__)
- game_params_common.scope.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- game_params_common.scope.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:41Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 4 relationships.

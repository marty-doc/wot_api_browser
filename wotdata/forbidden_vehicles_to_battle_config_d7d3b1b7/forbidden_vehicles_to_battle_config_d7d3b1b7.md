# forbidden_vehicles_to_battle_config runtime API

- Module: forbidden_vehicles_to_battle_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:48Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### forbidden_vehicles_to_battle_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CONFIG_FILE", 
    "ResMgr", 
    "absolute_import", 
    "g_forbiddenVehiclesToBattle", 
    "getForbiddenForBattleVehicles", 
    "loadForbiddenVehiclesToBattleCfg", 
    "makeVehicleTypeCompDescrByName", 
    "readConfig"
  ]
}

### forbidden_vehicles_to_battle_config.CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### forbidden_vehicles_to_battle_config.ResMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### forbidden_vehicles_to_battle_config.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "forbidden_vehicles_to_battle_config.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filepath", 
      "createIfMissing"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/realm_utils.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### forbidden_vehicles_to_battle_config.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "forbidden_vehicles_to_battle_config.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filepath", 
      "recursive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/realm_utils.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### forbidden_vehicles_to_battle_config.getForbiddenForBattleVehicles

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/forbidden_vehicles_to_battle_config.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### forbidden_vehicles_to_battle_config.loadForbiddenVehiclesToBattleCfg

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/forbidden_vehicles_to_battle_config.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### forbidden_vehicles_to_battle_config.makeVehicleTypeCompDescrByName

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
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 4994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### forbidden_vehicles_to_battle_config.readConfig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/forbidden_vehicles_to_battle_config.py", 
    "first_line": 10, 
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

- forbidden_vehicles_to_battle_config.ResMgr — DECLARES_METHOD → forbidden_vehicles_to_battle_config.ResMgr.openSection (Runtime class dictionary)
- forbidden_vehicles_to_battle_config.ResMgr — DECLARES_METHOD → forbidden_vehicles_to_battle_config.ResMgr.purge (Runtime class dictionary)
- forbidden_vehicles_to_battle_config.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:48Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 3 relationships.

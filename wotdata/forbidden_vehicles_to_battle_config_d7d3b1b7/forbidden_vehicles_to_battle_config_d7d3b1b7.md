# forbidden_vehicles_to_battle_config runtime API

- Module: forbidden_vehicles_to_battle_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:17Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### forbidden_vehicles_to_battle_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "attribute_count": 7, 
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
  "owner_class": "forbidden_vehicles_to_battle_config.ResMgr"
}

### forbidden_vehicles_to_battle_config.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "forbidden_vehicles_to_battle_config.ResMgr"
}

### forbidden_vehicles_to_battle_config.getForbiddenForBattleVehicles

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### forbidden_vehicles_to_battle_config.loadForbiddenVehiclesToBattleCfg

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### forbidden_vehicles_to_battle_config.makeVehicleTypeCompDescrByName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### forbidden_vehicles_to_battle_config.readConfig

- Kind: function
- Signature: ()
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

- forbidden_vehicles_to_battle_config.ResMgr — DECLARES_METHOD → forbidden_vehicles_to_battle_config.ResMgr.openSection (Runtime class dictionary)
- forbidden_vehicles_to_battle_config.ResMgr — DECLARES_METHOD → forbidden_vehicles_to_battle_config.ResMgr.purge (Runtime class dictionary)
- forbidden_vehicles_to_battle_config.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:30Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 3 relationships.

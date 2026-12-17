# items.battle_royale runtime API

- Module: items.battle_royale
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:51Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### items.battle_royale

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BATTLE_ROYALE_TAG_NAME", 
    "HUNTER_BOT_TAG_NAME", 
    "ModulesInstaller", 
    "SPAWNED_TAG_NAME", 
    "absolute_import", 
    "isBattleRoyale", 
    "isHunterBot", 
    "isSpawnedBot", 
    "vehicles"
  ]
}

### items.battle_royale.BATTLE_ROYALE_TAG_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.battle_royale.HUNTER_BOT_TAG_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.battle_royale.ModulesInstaller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_UNLOCKS_START_INDEX", 
    "checkModuleValidity", 
    "getItemsThisModuleUnlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.battle_royale.ModulesInstaller.checkModuleValidity

- Kind: method
- Signature: (cls, intCD, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.battle_royale.ModulesInstaller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "intCD", 
      "vehicleDescriptor"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/battle_royale.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.battle_royale.ModulesInstaller.getItemsThisModuleUnlocks

- Kind: method
- Signature: (cls, targetIntCD, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.battle_royale.ModulesInstaller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "targetIntCD", 
      "vehicleDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/battle_royale.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.battle_royale.SPAWNED_TAG_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.battle_royale.isBattleRoyale

- Kind: function
- Signature: (vehicleTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleTags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/battle_royale.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.battle_royale.isHunterBot

- Kind: function
- Signature: (vehicleTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleTags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/battle_royale.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.battle_royale.isSpawnedBot

- Kind: function
- Signature: (vehicleTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleTags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/battle_royale.py", 
    "first_line": 11, 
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

- items.battle_royale.ModulesInstaller — DECLARES_METHOD → items.battle_royale.ModulesInstaller.checkModuleValidity (Runtime class dictionary)
- items.battle_royale.ModulesInstaller — DECLARES_METHOD → items.battle_royale.ModulesInstaller.getItemsThisModuleUnlocks (Runtime class dictionary)
- items.battle_royale.ModulesInstaller — INHERITS → __builtin__.object (Runtime class __bases__)
- items.battle_royale — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:51Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 4 relationships.

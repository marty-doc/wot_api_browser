# items.battle_royale runtime API

- Module: items.battle_royale
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:40Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### items.battle_royale

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "attribute_count": 7, 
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
  "owner_class": "items.battle_royale.ModulesInstaller"
}

### items.battle_royale.ModulesInstaller.getItemsThisModuleUnlocks

- Kind: method
- Signature: (cls, targetIntCD, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.battle_royale.ModulesInstaller"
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
  "callable": true
}

### items.battle_royale.isHunterBot

- Kind: function
- Signature: (vehicleTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.battle_royale.isSpawnedBot

- Kind: function
- Signature: (vehicleTags)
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

- items.battle_royale.ModulesInstaller — DECLARES_METHOD → items.battle_royale.ModulesInstaller.checkModuleValidity (Runtime class dictionary)
- items.battle_royale.ModulesInstaller — DECLARES_METHOD → items.battle_royale.ModulesInstaller.getItemsThisModuleUnlocks (Runtime class dictionary)
- items.battle_royale.ModulesInstaller — INHERITS → __builtin__.object (Runtime class __bases__)
- items.battle_royale — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:40Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 4 relationships.

# BattleRoyaleAbilities runtime API

- Module: BattleRoyaleAbilities
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:47Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### BattleRoyaleAbilities

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "HealthRestoreAbilityComponent", 
    "HealthRestoreAbilitySystem"
  ]
}

### BattleRoyaleAbilities.HealthRestoreAbilityComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getMapping", 
    "getPostEffectTarget"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### BattleRoyaleAbilities.HealthRestoreAbilityComponent.getMapping

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getMapping(self: BattleRoyaleAbilities.HealthRestoreAbilityComponent) -> BW::ScriptList


Attributes JSON:
{
  "owner_class": "BattleRoyaleAbilities.HealthRestoreAbilityComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getMapping(self: BattleRoyaleAbilities.HealthRestoreAbilityComponent) -> BW::ScriptList\n", 
    "kind": "native_callable"
  }
}

### BattleRoyaleAbilities.HealthRestoreAbilityComponent.getPostEffectTarget

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleRoyaleAbilities.HealthRestoreAbilityComponent"
}

### BattleRoyaleAbilities.HealthRestoreAbilitySystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.ISystem"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- BattleRoyaleAbilities.HealthRestoreAbilityComponent — DECLARES_METHOD → BattleRoyaleAbilities.HealthRestoreAbilityComponent.getMapping (Runtime class dictionary)
- BattleRoyaleAbilities.HealthRestoreAbilityComponent — DECLARES_PROPERTY → BattleRoyaleAbilities.HealthRestoreAbilityComponent.getPostEffectTarget (Runtime property descriptor)
- BattleRoyaleAbilities.HealthRestoreAbilityComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- BattleRoyaleAbilities.HealthRestoreAbilitySystem — INHERITS → CGF.ISystem (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:47Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.

# pet_system_common.BonusConfig runtime API

- Module: pet_system_common.BonusConfig
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:15Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### pet_system_common.BonusConfig

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BonusConfig", 
    "absolute_import", 
    "pc", 
    "typing"
  ]
}

### pet_system_common.BonusConfig.BonusConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getBonusById", 
    "getBonusResources", 
    "getBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pet_system_common.BonusConfig.BonusConfig.getBonusById

- Kind: method
- Signature: (self, bonusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pet_system_common.BonusConfig.BonusConfig"
}

### pet_system_common.BonusConfig.BonusConfig.getBonusResources

- Kind: method
- Signature: (self, bonusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pet_system_common.BonusConfig.BonusConfig"
}

### pet_system_common.BonusConfig.BonusConfig.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pet_system_common.BonusConfig.BonusConfig"
}

### pet_system_common.BonusConfig.pc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BONUS", 
    "BONUSES", 
    "BONUS_ID", 
    "BONUS_RESOURCE", 
    "CONFIG_NAME", 
    "EMPTY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- pet_system_common.BonusConfig.BonusConfig — DECLARES_METHOD → pet_system_common.BonusConfig.BonusConfig.getBonusById (Runtime class dictionary)
- pet_system_common.BonusConfig.BonusConfig — DECLARES_METHOD → pet_system_common.BonusConfig.BonusConfig.getBonusResources (Runtime class dictionary)
- pet_system_common.BonusConfig.BonusConfig — DECLARES_METHOD → pet_system_common.BonusConfig.BonusConfig.getBonuses (Runtime class dictionary)
- pet_system_common.BonusConfig.BonusConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- pet_system_common.BonusConfig.pc — INHERITS → __builtin__.object (Runtime class __bases__)
- pet_system_common.BonusConfig — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:15Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.

# pet_system_common.GeneralConfig runtime API

- Module: pet_system_common.GeneralConfig
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:15Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### pet_system_common.GeneralConfig

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "GeneralConfig", 
    "absolute_import", 
    "pc", 
    "typing"
  ]
}

### pet_system_common.GeneralConfig.GeneralConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "bonusesPerDay", 
    "eventsMaxBattles", 
    "eventsMinBattles", 
    "eventsPerDay", 
    "isEnabled", 
    "showCaseEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pet_system_common.GeneralConfig.GeneralConfig.bonusesPerDay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "pet_system_common.GeneralConfig.GeneralConfig"
}

### pet_system_common.GeneralConfig.GeneralConfig.eventsMaxBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "pet_system_common.GeneralConfig.GeneralConfig"
}

### pet_system_common.GeneralConfig.GeneralConfig.eventsMinBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "pet_system_common.GeneralConfig.GeneralConfig"
}

### pet_system_common.GeneralConfig.GeneralConfig.eventsPerDay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "pet_system_common.GeneralConfig.GeneralConfig"
}

### pet_system_common.GeneralConfig.GeneralConfig.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "pet_system_common.GeneralConfig.GeneralConfig"
}

### pet_system_common.GeneralConfig.GeneralConfig.showCaseEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "pet_system_common.GeneralConfig.GeneralConfig"
}

### pet_system_common.GeneralConfig.pc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BONUSES_PER_DAY", 
    "CONFIG_NAME", 
    "ENABLED", 
    "EVENT_MAX_BATTLES", 
    "EVENT_MIN_BATTLES", 
    "EVENT_PER_DAY", 
    "SHOW_CASE_ENABLED"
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

- pet_system_common.GeneralConfig.GeneralConfig — DECLARES_PROPERTY → pet_system_common.GeneralConfig.GeneralConfig.bonusesPerDay (Runtime property descriptor)
- pet_system_common.GeneralConfig.GeneralConfig — DECLARES_PROPERTY → pet_system_common.GeneralConfig.GeneralConfig.eventsMaxBattles (Runtime property descriptor)
- pet_system_common.GeneralConfig.GeneralConfig — DECLARES_PROPERTY → pet_system_common.GeneralConfig.GeneralConfig.eventsMinBattles (Runtime property descriptor)
- pet_system_common.GeneralConfig.GeneralConfig — DECLARES_PROPERTY → pet_system_common.GeneralConfig.GeneralConfig.eventsPerDay (Runtime property descriptor)
- pet_system_common.GeneralConfig.GeneralConfig — DECLARES_PROPERTY → pet_system_common.GeneralConfig.GeneralConfig.isEnabled (Runtime property descriptor)
- pet_system_common.GeneralConfig.GeneralConfig — DECLARES_PROPERTY → pet_system_common.GeneralConfig.GeneralConfig.showCaseEnabled (Runtime property descriptor)
- pet_system_common.GeneralConfig.GeneralConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- pet_system_common.GeneralConfig.pc — INHERITS → __builtin__.object (Runtime class __bases__)
- pet_system_common.GeneralConfig — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:15Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 9 relationships.

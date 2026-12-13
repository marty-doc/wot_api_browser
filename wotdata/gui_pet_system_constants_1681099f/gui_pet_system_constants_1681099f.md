# gui.pet_system.constants runtime API

- Module: gui.pet_system.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:34Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.pet_system.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "EVENT_NAME_FORMAT", 
    "PET_NAME_FORMAT", 
    "PS_PDATA_KEYS", 
    "PetPlaceName", 
    "StorageStateKey"
  ]
}

### gui.pet_system.constants.EVENT_NAME_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.pet_system.constants.PET_NAME_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.pet_system.constants.PS_PDATA_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVE_BONUS", 
    "ACTIVE_EVENT", 
    "ACTIVE_PETID", 
    "ACTIVE_STATE_BEHAVIOR", 
    "APPLIED_BONUSES", 
    "BONUS", 
    "EVENTS_DATA", 
    "SELECTED_NAME", 
    "STORAGE", 
    "SYNERGY_FIRST_CLICK", 
    "SYNERGY_LEVEL", 
    "SYNERGY_POINTS", 
    "SYNERGY_STORAGE", 
    "UNLOCKED_PETS_IDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.constants.PetPlaceName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.constants.StorageStateKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "LOCKED"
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

- gui.pet_system.constants.PS_PDATA_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.constants.PetPlaceName — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.constants.StorageStateKey — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:34Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 3 relationships.

# serializable_types.types runtime API

- Module: serializable_types.types
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:50Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### serializable_types.types

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "C11nSerializationTypes", 
    "TankmanSerializationTypes"
  ]
}

### serializable_types.types.C11nSerializationTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "DECAL", 
    "DEFAULT", 
    "INSIGNIA", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "SEQUENCE", 
    "STAT_TRACKER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### serializable_types.types.TankmanSerializationTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ACHIEVEMENT"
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

- serializable_types.types.C11nSerializationTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- serializable_types.types.TankmanSerializationTypes — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:50Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.

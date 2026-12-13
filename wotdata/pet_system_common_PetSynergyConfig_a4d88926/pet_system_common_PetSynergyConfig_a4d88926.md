# pet_system_common.PetSynergyConfig runtime API

- Module: pet_system_common.PetSynergyConfig
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:15Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### pet_system_common.PetSynergyConfig

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "PetSynergyConfig", 
    "absolute_import", 
    "pc", 
    "typing"
  ]
}

### pet_system_common.PetSynergyConfig.PetSynergyConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getSynergeyDecayDays", 
    "getSynergyById", 
    "getSynergyDecayPoints", 
    "getSynergyLevels", 
    "getSynergyPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergeyDecayDays

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pet_system_common.PetSynergyConfig.PetSynergyConfig"
}

### pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergyById

- Kind: method
- Signature: (self, synergyId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pet_system_common.PetSynergyConfig.PetSynergyConfig"
}

### pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergyDecayPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pet_system_common.PetSynergyConfig.PetSynergyConfig"
}

### pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergyLevels

- Kind: method
- Signature: (self, synergyId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pet_system_common.PetSynergyConfig.PetSynergyConfig"
}

### pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergyPoints

- Kind: method
- Signature: (self, synergyPointType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pet_system_common.PetSynergyConfig.PetSynergyConfig"
}

### pet_system_common.PetSynergyConfig.pc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CONFIG_NAME", 
    "DECAY_DAYS", 
    "DECAY_POINTS", 
    "POINTS", 
    "SYNERGIES", 
    "SYNERGY", 
    "SYNERGY_ID", 
    "SYNERGY_LEVELS"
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

- pet_system_common.PetSynergyConfig.PetSynergyConfig — DECLARES_METHOD → pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergeyDecayDays (Runtime class dictionary)
- pet_system_common.PetSynergyConfig.PetSynergyConfig — DECLARES_METHOD → pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergyById (Runtime class dictionary)
- pet_system_common.PetSynergyConfig.PetSynergyConfig — DECLARES_METHOD → pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergyDecayPoints (Runtime class dictionary)
- pet_system_common.PetSynergyConfig.PetSynergyConfig — DECLARES_METHOD → pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergyLevels (Runtime class dictionary)
- pet_system_common.PetSynergyConfig.PetSynergyConfig — DECLARES_METHOD → pet_system_common.PetSynergyConfig.PetSynergyConfig.getSynergyPoints (Runtime class dictionary)
- pet_system_common.PetSynergyConfig.PetSynergyConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- pet_system_common.PetSynergyConfig.pc — INHERITS → __builtin__.object (Runtime class __bases__)
- pet_system_common.PetSynergyConfig — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:15Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 8 relationships.

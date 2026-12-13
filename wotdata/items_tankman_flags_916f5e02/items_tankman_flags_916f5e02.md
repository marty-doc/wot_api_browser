# items.tankman_flags runtime API

- Module: items.tankman_flags
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:49Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### items.tankman_flags

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "TankmanFlags", 
    "absolute_import", 
    "packByte"
  ]
}

### items.tankman_flags.TankmanFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "DISABLE_FIRST_SKILL_RESET", 
    "EXTENDED_VEHICLE_TYPE_ID_FLAG", 
    "HAS_BONUS_SKILLS_FLAG", 
    "HAS_FREE_SKILLS_FLAG", 
    "IS_FEMALE_FLAG", 
    "IS_PREMIUM_FLAG", 
    "MORE_FLAGS_FLAG", 
    "OFFSET_BEFORE_FLAGS", 
    "_len", 
    "extendedVehicleTypeID", 
    "firstSkillResetDisabled", 
    "fromCD", 
    "fromCDWithOffset", 
    "hasBonusSkills", 
    "hasFreeSkills", 
    "isFemale", 
    "isPremium", 
    "len", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.tankman_flags.TankmanFlags.fromCD

- Kind: method
- Signature: (cls, compactDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankman_flags.TankmanFlags"
}

### items.tankman_flags.TankmanFlags.fromCDWithOffset

- Kind: method
- Signature: (compactDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankman_flags.TankmanFlags"
}

### items.tankman_flags.TankmanFlags.len

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankman_flags.TankmanFlags"
}

### items.tankman_flags.TankmanFlags.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankman_flags.TankmanFlags"
}

### items.tankman_flags.packByte

- Kind: function
- Signature: (code)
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

- items.tankman_flags.TankmanFlags — DECLARES_METHOD → items.tankman_flags.TankmanFlags.fromCD (Runtime class dictionary)
- items.tankman_flags.TankmanFlags — DECLARES_METHOD → items.tankman_flags.TankmanFlags.fromCDWithOffset (Runtime class dictionary)
- items.tankman_flags.TankmanFlags — DECLARES_METHOD → items.tankman_flags.TankmanFlags.pack (Runtime class dictionary)
- items.tankman_flags.TankmanFlags — DECLARES_PROPERTY → items.tankman_flags.TankmanFlags.len (Runtime property descriptor)
- items.tankman_flags.TankmanFlags — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:49Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 5 relationships.

# battle_royale.abilities.common runtime API

- Module: battle_royale.abilities.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:34Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### battle_royale.abilities.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "TankPartNames", 
    "_getVisibleGunLength", 
    "absolute_import", 
    "getEffectSuffixForGunLength", 
    "viewitems"
  ]
}

### battle_royale.abilities.common.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.common.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.common.TankPartNames"
}

### battle_royale.abilities.common.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.common.TankPartNames"
}

### battle_royale.abilities.common._getVisibleGunLength

- Kind: function
- Signature: (appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.abilities.common.getEffectSuffixForGunLength

- Kind: function
- Signature: (rangeMap, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.abilities.common.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- battle_royale.abilities.common.TankPartNames — DECLARES_METHOD → battle_royale.abilities.common.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- battle_royale.abilities.common.TankPartNames — DECLARES_METHOD → battle_royale.abilities.common.TankPartNames.getIdx (Runtime class dictionary)
- battle_royale.abilities.common.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:49Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 3 relationships.

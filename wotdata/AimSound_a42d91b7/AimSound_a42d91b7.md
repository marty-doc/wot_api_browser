# AimSound runtime API

- Module: AimSound
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:27Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### AimSound

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AimSound", 
    "SoundGroups", 
    "absolute_import"
  ]
}

### AimSound.AimSound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "TARGET_LOCKED", 
    "TARGET_LOST", 
    "TARGET_UNLOCKED", 
    "aimSounds", 
    "play"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AimSound.AimSound.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AimSound.AimSound"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AimSound.AimSound — DECLARES_METHOD → AimSound.AimSound.play (Runtime class dictionary)
- AimSound.AimSound — INHERITS → __builtin__.object (Runtime class __bases__)
- AimSound — IMPORTS → SoundGroups (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:27Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.

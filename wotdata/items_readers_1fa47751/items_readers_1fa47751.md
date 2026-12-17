# items.readers runtime API

- Module: items.readers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:25Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### items.readers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "HAS_DEV_RESOURCES", 
    "absolute_import", 
    "chassis_readers", 
    "crewBooks_readers", 
    "crewSkins_readers", 
    "gun_readers", 
    "json_vehicle_reader", 
    "perks_readers", 
    "prefab_effects_readers", 
    "shared_readers", 
    "skills_readers", 
    "sound_readers", 
    "tankmen_readers"
  ]
}

### items.readers.HAS_DEV_RESOURCES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.json_vehicle_reader

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.readers — IMPORTS → items.readers.chassis_readers (Runtime module namespace reference)
- items.readers — IMPORTS → items.readers.crewBooks_readers (Runtime module namespace reference)
- items.readers — IMPORTS → items.readers.crewSkins_readers (Runtime module namespace reference)
- items.readers — IMPORTS → items.readers.gun_readers (Runtime module namespace reference)
- items.readers — IMPORTS → items.readers.perks_readers (Runtime module namespace reference)
- items.readers — IMPORTS → items.readers.prefab_effects_readers (Runtime module namespace reference)
- items.readers — IMPORTS → items.readers.shared_readers (Runtime module namespace reference)
- items.readers — IMPORTS → items.readers.skills_readers (Runtime module namespace reference)
- items.readers — IMPORTS → items.readers.sound_readers (Runtime module namespace reference)
- items.readers — IMPORTS → items.readers.tankmen_readers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:25Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 10 relationships.

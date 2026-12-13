# items.combined_crew_skill runtime API

- Module: items.combined_crew_skill
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:40Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### items.combined_crew_skill

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CombinedCrewSkill", 
    "Optional", 
    "absolute_import", 
    "round_py2_style_int", 
    "tankmen"
  ]
}

### items.combined_crew_skill.CombinedCrewSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_floatLevel", 
    "boosterMultiplier", 
    "hasActiveTankmanForBooster", 
    "isActive", 
    "isTankmanActive", 
    "level", 
    "levelIncrease", 
    "skillsEfficiency", 
    "tankmanLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.combined_crew_skill.CombinedCrewSkill._floatLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.combined_crew_skill.CombinedCrewSkill"
}

### items.combined_crew_skill.CombinedCrewSkill.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.combined_crew_skill.CombinedCrewSkill"
}

### items.combined_crew_skill.CombinedCrewSkill.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.combined_crew_skill.CombinedCrewSkill"
}

### items.combined_crew_skill.round_py2_style_int

- Kind: function
- Signature: (number)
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

- items.combined_crew_skill.CombinedCrewSkill — DECLARES_METHOD → items.combined_crew_skill.CombinedCrewSkill._floatLevel (Runtime class dictionary)
- items.combined_crew_skill.CombinedCrewSkill — DECLARES_PROPERTY → items.combined_crew_skill.CombinedCrewSkill.isActive (Runtime property descriptor)
- items.combined_crew_skill.CombinedCrewSkill — DECLARES_PROPERTY → items.combined_crew_skill.CombinedCrewSkill.level (Runtime property descriptor)
- items.combined_crew_skill.CombinedCrewSkill — INHERITS → __builtin__.object (Runtime class __bases__)
- items.combined_crew_skill — IMPORTS → items.tankmen (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:40Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.

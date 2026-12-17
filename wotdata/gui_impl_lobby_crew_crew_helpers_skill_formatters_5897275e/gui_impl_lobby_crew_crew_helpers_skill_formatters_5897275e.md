# gui.impl.lobby.crew.crew_helpers.skill_formatters runtime API

- Module: gui.impl.lobby.crew.crew_helpers.skill_formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:50Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.crew_helpers.skill_formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CrewConstants", 
    "MAX_SKILL_LEVEL", 
    "SkillLvlFormatter"
  ]
}

### gui.impl.lobby.crew.crew_helpers.skill_formatters.CrewConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DONT_SHOW_LEVEL", 
    "MAX_BONUS_SKILLS_AMOUNT", 
    "MAX_FULL_SKILLS_FOR_DISCOUNT", 
    "MAX_MAJOR_SKILLS_AMOUNT", 
    "NEW_SKILL", 
    "NO_TANKMAN", 
    "SKILL_EFFICIENCY_MAX_LEVEL", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SKILL_MAX_LEVEL", 
    "SKILL_MIN_LEVEL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.crew_helpers.skill_formatters.CrewConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_formatters.CrewConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/crew_constants.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_formatters.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "MAX_FRACTION", 
    "MIN_FRACTION", 
    "NDIG", 
    "_SkillLvlFormatter__lvlCost", 
    "_SkillLvlFormatter__residual", 
    "_SkillLvlFormatter__skillLvl", 
    "_cmp", 
    "formatLvl", 
    "formattedSkillLvl", 
    "intSkillLvl", 
    "isSkillLvl", 
    "lvlCostXp", 
    "makeRealLvl", 
    "realSkillLvl", 
    "residualXp", 
    "roundLvl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter.formatLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter.formattedSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter"
}

### gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter.intSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter"
}

### gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter.isSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter"
}

### gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter.lvlCostXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter"
}

### gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter.makeRealLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter.realSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter"
}

### gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter.residualXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter"
}

### gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter.roundLvl

- Kind: method
- Signature: (realNumber, ndig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "realNumber", 
      "ndig"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.crew_helpers.skill_formatters.CrewConstants — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_formatters.CrewConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_formatters.CrewConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter._cmp (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter.formatLvl (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter.makeRealLvl (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter.roundLvl (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter.formattedSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter.intSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter.isSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter.lvlCostXp (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter.realSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter.residualXp (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_formatters.SkillLvlFormatter — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:50Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 13 relationships.

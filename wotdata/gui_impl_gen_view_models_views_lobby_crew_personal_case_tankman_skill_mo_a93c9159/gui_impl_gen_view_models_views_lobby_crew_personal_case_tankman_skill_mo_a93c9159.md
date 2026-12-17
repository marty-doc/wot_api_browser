# gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:13:23Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AnimationType", 
    "Enum", 
    "SkillExtendedModel", 
    "TankmanSkillModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.AnimationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "NONE", 
    "SELECTED", 
    "UNLOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getUserName", 
    "setDescription", 
    "setUserName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_extended_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_extended_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_extended_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_extended_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_extended_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getAnimationType", 
    "getIsDisabled", 
    "getIsLocked", 
    "setAnimationType", 
    "setIsDisabled", 
    "setIsLocked"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_extended_model.SkillExtendedModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/tankman_skill_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel.getAnimationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/tankman_skill_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/tankman_skill_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel.getIsLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/tankman_skill_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel.setAnimationType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/tankman_skill_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/tankman_skill_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel.setIsLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/personal_case/tankman_skill_model.py", 
    "first_line": 40, 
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

- gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.AnimationType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.Enum — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel.getDescription (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel.getUserName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel.setDescription (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel.setUserName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.SkillExtendedModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel.getAnimationType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel.getIsDisabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel.getIsLocked (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel.setAnimationType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel.setIsDisabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel.setIsLocked (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.personal_case.tankman_skill_model.TankmanSkillModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_extended_model.SkillExtendedModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:13:23Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 17 relationships.

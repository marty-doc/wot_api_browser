# gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:13:09Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BattleBooster", 
    "Enum", 
    "SkillModel", 
    "SkillSimpleModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.BattleBooster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IMPROVED", 
    "LEARNED", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.Enum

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

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.Enum", 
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

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getBattleBooster", 
    "getIsIrrelevant", 
    "getIsZero", 
    "setBattleBooster", 
    "setIsIrrelevant", 
    "setIsZero"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_simple_model.SkillSimpleModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel.getBattleBooster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel.getIsIrrelevant

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel.getIsZero

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel.setBattleBooster

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel.setIsIrrelevant

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel.setIsZero

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIconName", 
    "getLevel", 
    "getName", 
    "getRoleName", 
    "setIconName", 
    "setLevel", 
    "setName", 
    "setRoleName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_simple_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_simple_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_simple_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_simple_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel.getRoleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_simple_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel.setIconName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_simple_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_simple_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_simple_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel.setRoleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_simple_model.py", 
    "first_line": 58, 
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

- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.BattleBooster — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.Enum — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel.getBattleBooster (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel.getIsIrrelevant (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel.getIsZero (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel.setBattleBooster (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel.setIsIrrelevant (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel.setIsZero (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_simple_model.SkillSimpleModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel.getIconName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel.getLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel.getName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel.getRoleName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel.setIconName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel.setLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel.setName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel.setRoleName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillSimpleModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:13:09Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.

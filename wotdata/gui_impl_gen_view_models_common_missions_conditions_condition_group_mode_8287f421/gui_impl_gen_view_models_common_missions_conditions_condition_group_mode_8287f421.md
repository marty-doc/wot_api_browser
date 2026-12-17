# gui.impl.gen.view_models.common.missions.conditions.condition_group_model runtime API

- Module: gui.impl.gen.view_models.common.missions.conditions.condition_group_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:34Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.common.missions.conditions.condition_group_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ConditionBaseModel", 
    "ConditionGroupModel"
  ]
}

### gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getConditionType", 
    "setConditionType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/condition_base_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel.getConditionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/condition_base_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel.setConditionType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/condition_base_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "setItems"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel"
  ]
}

### gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/condition_group_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/condition_group_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/conditions/condition_group_model.py", 
    "first_line": 28, 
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

- gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel — DECLARES_METHOD → gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel — DECLARES_METHOD → gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel.getConditionType (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel — DECLARES_METHOD → gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel.setConditionType (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionBaseModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel — DECLARES_METHOD → gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel — DECLARES_METHOD → gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel.getItems (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel — DECLARES_METHOD → gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel.setItems (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.conditions.condition_group_model.ConditionGroupModel — INHERITS → gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:34Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.

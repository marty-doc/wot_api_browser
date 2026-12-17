# gui.impl.gen.view_models.views.lobby.post_progression.step_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.post_progression.step_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:15:53Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.post_progression.step_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ActionState", 
    "BaseStepModel", 
    "Enum", 
    "RestrictionsModel", 
    "StepModel", 
    "StepState"
  ]
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.ActionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CHANGEABLE", 
    "PERSISTENT", 
    "SELECTABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getActionType", 
    "getId", 
    "setActionType", 
    "setId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/base_step_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel.getActionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/base_step_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/base_step_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel.setActionType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/base_step_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/base_step_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.Enum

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

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.Enum", 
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

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.RestrictionsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_initialize", 
    "getAllowedLevels", 
    "getAllowedLevelsType", 
    "setAllowedLevels"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.RestrictionsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.RestrictionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/restrictions_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.RestrictionsModel.getAllowedLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.RestrictionsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/restrictions_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.RestrictionsModel.getAllowedLevelsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.RestrictionsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/restrictions_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.RestrictionsModel.setAllowedLevels

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.RestrictionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/restrictions_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getActionState", 
    "getIsDisabled", 
    "getRestrictionsType", 
    "getStepState", 
    "restrictions", 
    "setActionState", 
    "setIsDisabled", 
    "setStepState"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.post_progression.base_step_model.BaseStepModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/step_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel.getActionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/step_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/step_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel.getRestrictionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/step_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel.getStepState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/step_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel.restrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel"
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel.setActionState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/step_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/step_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel.setStepState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/step_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AVAILABLEPURCHASE", 
    "RECEIVED", 
    "RESTRICTED", 
    "UNAVAILABLELOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.gen.view_models.views.lobby.post_progression.step_model.ActionState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel.getActionType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel.getId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel.setActionType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel.setId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.BaseStepModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.Enum — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.post_progression.step_model.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.RestrictionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.post_progression.step_model.RestrictionsModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.RestrictionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.post_progression.step_model.RestrictionsModel.getAllowedLevels (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.RestrictionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.post_progression.step_model.RestrictionsModel.getAllowedLevelsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.RestrictionsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.post_progression.step_model.RestrictionsModel.setAllowedLevels (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.RestrictionsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel.getActionState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel.getIsDisabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel.getRestrictionsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel.getStepState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel.setActionState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel.setIsDisabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel.setStepState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel.restrictions (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepModel — INHERITS → gui.impl.gen.view_models.views.lobby.post_progression.base_step_model.BaseStepModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.post_progression.step_model.StepState — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:15:53Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 25 relationships.

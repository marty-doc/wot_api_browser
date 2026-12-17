# gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:14:55Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Enum", 
    "ModeSelectorBaseWidgetModel", 
    "ModeSelectorFunRandomWidgetModel", 
    "SimpleFunProgressionStatus"
  ]
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.Enum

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

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.Enum", 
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

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorBaseWidgetModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getIsEnabled", 
    "setIsEnabled"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorBaseWidgetModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorBaseWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_base_widget_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorBaseWidgetModel.getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorBaseWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_base_widget_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorBaseWidgetModel.setIsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorBaseWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_base_widget_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getConditionText", 
    "getCurrentStage", 
    "getStageCurrentPoints", 
    "getStageMaximumPoints", 
    "getStatus", 
    "getStatusTimer", 
    "setConditionText", 
    "setCurrentStage", 
    "setStageCurrentPoints", 
    "setStageMaximumPoints", 
    "setStatus", 
    "setStatusTimer"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_base_widget_model.ModeSelectorBaseWidgetModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_fun_random_widget_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.getConditionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_fun_random_widget_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.getCurrentStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_fun_random_widget_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.getStageCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_fun_random_widget_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.getStageMaximumPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_fun_random_widget_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_fun_random_widget_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.getStatusTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_fun_random_widget_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.setConditionText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_fun_random_widget_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.setCurrentStage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_fun_random_widget_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.setStageCurrentPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_fun_random_widget_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.setStageMaximumPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_fun_random_widget_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.setStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_fun_random_widget_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.setStatusTimer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_fun_random_widget_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.SimpleFunProgressionStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "DISABLED", 
    "RESETTABLE", 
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

- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.Enum — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorBaseWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorBaseWidgetModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorBaseWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorBaseWidgetModel.getIsEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorBaseWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorBaseWidgetModel.setIsEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorBaseWidgetModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.getConditionText (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.getCurrentStage (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.getStageCurrentPoints (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.getStageMaximumPoints (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.getStatus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.getStatusTimer (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.setConditionText (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.setCurrentStage (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.setStageCurrentPoints (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.setStageMaximumPoints (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.setStatus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel.setStatusTimer (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.ModeSelectorFunRandomWidgetModel — INHERITS → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_base_widget_model.ModeSelectorBaseWidgetModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_fun_random_widget_model.SimpleFunProgressionStatus — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:14:55Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.

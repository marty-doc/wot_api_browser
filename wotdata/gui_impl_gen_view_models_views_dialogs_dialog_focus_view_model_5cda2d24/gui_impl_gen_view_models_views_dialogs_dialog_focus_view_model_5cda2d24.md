# gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model runtime API

- Module: gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:11:09Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DialogBaseFocusViewModel", 
    "DialogFocusViewModel"
  ]
}

### gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getFocusedIndex", 
    "setFocusedIndex"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_base_focus_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel.getFocusedIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_base_focus_view_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel.setFocusedIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_base_focus_view_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogFocusViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT_FOCUSED_INDEX", 
    "NOT_FOCUSED_INDEX", 
    "_initialize", 
    "onTabPressed"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.dialogs.dialog_base_focus_view_model.DialogBaseFocusViewModel"
  ]
}

### gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogFocusViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogFocusViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_focus_view_model.py", 
    "first_line": 25, 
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

- gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel.getFocusedIndex (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel.setFocusedIndex (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogBaseFocusViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogFocusViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogFocusViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.dialogs.dialog_focus_view_model.DialogFocusViewModel — INHERITS → gui.impl.gen.view_models.views.dialogs.dialog_base_focus_view_model.DialogBaseFocusViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:11:09Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.

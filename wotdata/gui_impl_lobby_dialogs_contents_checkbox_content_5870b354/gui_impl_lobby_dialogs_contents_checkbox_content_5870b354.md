# gui.impl.lobby.dialogs.contents.checkbox_content runtime API

- Module: gui.impl.lobby.dialogs.contents.checkbox_content
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:27Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dialogs.contents.checkbox_content

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CheckBoxDialogContent", 
    "CheckBoxModel", 
    "DialogContent", 
    "R", 
    "ViewSettings"
  ]
}

### gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_CheckBoxDialogContent__onCheckBoxSelected", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogContent"
  ]
}

### gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent._CheckBoxDialogContent__onCheckBoxSelected

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/checkbox_content.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/checkbox_content.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent._onLoading

- Kind: method
- Signature: (self, label, selected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "label", 
      "selected"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/contents/checkbox_content.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent"
}

### gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_initialize"
  ], 
  "bases": [
    "gui.impl.gen.view_models.ui_kit.button_common_model.ButtonCommonModel"
  ]
}

### gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/ui_kit/check_box_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.checkbox_content.DialogContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent._CheckBoxDialogContent__onCheckBoxSelected (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent — INHERITS → gui.impl.pub.dialog_window.DialogContent (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxModel — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxModel — INHERITS → gui.impl.gen.view_models.ui_kit.button_common_model.ButtonCommonModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.checkbox_content.DialogContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings — DECLARES_METHOD → gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:27Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.

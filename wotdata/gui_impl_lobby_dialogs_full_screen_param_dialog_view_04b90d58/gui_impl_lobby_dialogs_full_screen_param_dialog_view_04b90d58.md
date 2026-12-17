# gui.impl.lobby.dialogs.full_screen_param_dialog_view runtime API

- Module: gui.impl.lobby.dialogs.full_screen_param_dialog_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:31Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dialogs.full_screen_param_dialog_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DialogButtons", 
    "DialogTemplateParamViewModel", 
    "FullScreenDialogBaseView", 
    "FullScreenParamDialogView", 
    "ViewSettings", 
    "_logger", 
    "logging"
  ]
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getParams", 
    "getType", 
    "onAction", 
    "onClose", 
    "setParams", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_param_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_param_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_param_view_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel.setParams

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_param_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_param_view_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BLUEPRINTS_CONVERSION", 
    "_FullScreenDialogBaseView__event", 
    "_FullScreenDialogBaseView__result", 
    "_FullScreenDialogBaseView__scope", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdditionalData", 
    "_setResult", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView._setResult

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView.stopWaiting

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "VIEW_MODEL", 
    "_FullScreenParamDialogView__additionalData", 
    "_FullScreenParamDialogView__params", 
    "_FullScreenParamDialogView__type", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_actionHandler", 
    "_closeHandler", 
    "_finalize", 
    "_getAdditionalData", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._actionHandler

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_param_dialog_view.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._closeHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_param_dialog_view.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_param_dialog_view.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_param_dialog_view.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_param_dialog_view.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings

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

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings", 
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

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel.getParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel.getType (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel.setParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel.setType (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView._setResult (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView.stopWaiting (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView.wait (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._actionHandler (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._closeHandler (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:31Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 29 relationships.

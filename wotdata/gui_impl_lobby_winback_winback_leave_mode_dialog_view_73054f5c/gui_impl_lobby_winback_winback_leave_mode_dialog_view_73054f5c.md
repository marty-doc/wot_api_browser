# gui.impl.lobby.winback.winback_leave_mode_dialog_view runtime API

- Module: gui.impl.lobby.winback.winback_leave_mode_dialog_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:03Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### gui.impl.lobby.winback.winback_leave_mode_dialog_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DialogButtons", 
    "FullScreenDialogBaseView", 
    "R", 
    "ViewFlags", 
    "ViewSettings", 
    "WinbackLeaveModeDialogView", 
    "WinbackLeaveModeDialogViewModel", 
    "partial"
  ]
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.DialogButtons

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

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView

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

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView", 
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

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView", 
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

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView._setResult

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView", 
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

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView.stopWaiting

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView", 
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

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView", 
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

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings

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

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings", 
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

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_leave_mode_dialog_view.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "onClose", 
    "onLeaveMode"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/winback_leave_mode_dialog_view_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.winback.winback_leave_mode_dialog_view.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView._finalize (Runtime class dictionary)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView._setResult (Runtime class dictionary)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView.stopWaiting (Runtime class dictionary)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView — DECLARES_METHOD → gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView.wait (Runtime class dictionary)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogViewModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView — DECLARES_METHOD → gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView._getEvents (Runtime class dictionary)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView.viewModel (Runtime property descriptor)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.partial — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:03Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 22 relationships.

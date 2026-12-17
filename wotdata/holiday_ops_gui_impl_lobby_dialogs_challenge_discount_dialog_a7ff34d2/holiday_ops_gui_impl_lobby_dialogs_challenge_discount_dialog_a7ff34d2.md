# holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog runtime API

- Module: holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:54:43Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DialogButtons", 
    "DiscountDialogModel", 
    "DiscountDialogView", 
    "FullScreenDialogBaseView", 
    "R", 
    "ViewSettings", 
    "absolute_import"
  ]
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DialogButtons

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

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getDiscountInPercent", 
    "getVehicleInfoType", 
    "onAccept", 
    "onCancel", 
    "setDiscountInPercent", 
    "vehicleInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/dialogs/challenge/discount_dialog_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel.getDiscountInPercent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/dialogs/challenge/discount_dialog_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel.getVehicleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/dialogs/challenge/discount_dialog_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel.setDiscountInPercent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/dialogs/challenge/discount_dialog_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel.vehicleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onAccept", 
    "_onCancel", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/challenge/discount_dialog.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView._onAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/challenge/discount_dialog.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView._onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/challenge/discount_dialog.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView._onLoading

- Kind: method
- Signature: (self, vehicle, discountValue, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "discountValue"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/challenge/discount_dialog.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView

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

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView", 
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

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView._getAdditionalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView", 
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

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView._setResult

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView", 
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

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView.stopWaiting

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView", 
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

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView", 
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

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings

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

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings", 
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

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel.getDiscountInPercent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel.getVehicleInfoType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel.setDiscountInPercent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel.vehicleInfo (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView._onAccept (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView._onCancel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView._getAdditionalData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView._setResult (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView.stopWaiting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView.wait (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:54:43Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 26 relationships.

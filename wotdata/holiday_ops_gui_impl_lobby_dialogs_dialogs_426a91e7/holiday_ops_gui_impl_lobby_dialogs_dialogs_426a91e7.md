# holiday_ops.gui.impl.lobby.dialogs.dialogs runtime API

- Module: holiday_ops.gui.impl.lobby.dialogs.dialogs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:54:44Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.dialogs.dialogs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AsyncReturn", 
    "DiscountDialogView", 
    "FullScreenDialogWindowWrapper", 
    "NameChangeDialog", 
    "ResourcesConvertDialogView", 
    "WindowLayer", 
    "absolute_import", 
    "dialogs", 
    "showBuyDialog", 
    "showDiscountDialog", 
    "showFullscreenConfirmDialog", 
    "showHangarNameChangeConfirmDialog", 
    "showResourcesConvertDialog", 
    "showSimple", 
    "wg_async", 
    "wg_await"
  ]
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView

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

### holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView", 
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

### holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._onAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView", 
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

### holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView", 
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

### holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._onLoading

- Kind: method
- Signature: (self, vehicle, discountValue, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView", 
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

### holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_FullScreenDialogWindowWrapper__NOTIFICATIONS_LOCK_KEY", 
    "_FullScreenDialogWindowWrapper__gui", 
    "_FullScreenDialogWindowWrapper__makeNotificationLockKey", 
    "_blur", 
    "_doBlur", 
    "_finalize", 
    "_initialize", 
    "_wrappedView", 
    "createIfNotExist", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper.createIfNotExist

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "layoutID", 
      "wrappedViewClass", 
      "parent"
    ], 
    "code_flags": 79, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper.stopWaiting

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_NameChangeDialog__descriptionId", 
    "_NameChangeDialog__hasChanges", 
    "_NameChangeDialog__onAccept", 
    "_NameChangeDialog__onCancel", 
    "_NameChangeDialog__titleId", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._NameChangeDialog__onAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/hangar_name/name_change_dialog.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._NameChangeDialog__onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/hangar_name/name_change_dialog.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/hangar_name/name_change_dialog.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/hangar_name/name_change_dialog.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ResourcesConvertDialogView__fromResourceType", 
    "_ResourcesConvertDialogView__hoController", 
    "_ResourcesConvertDialogView__onBalanceUpdated", 
    "_ResourcesConvertDialogView__onWalletChanged", 
    "_ResourcesConvertDialogView__updateBalance", 
    "_ResourcesConvertDialogView__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onAccept", 
    "_onCancel", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._ResourcesConvertDialogView__onBalanceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/resources_converter/resources_convert_dialog.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._ResourcesConvertDialogView__onWalletChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/resources_converter/resources_convert_dialog.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._ResourcesConvertDialogView__updateBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/resources_converter/resources_convert_dialog.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/resources_converter/resources_convert_dialog.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._onAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/resources_converter/resources_convert_dialog.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/resources_converter/resources_convert_dialog.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._onLoading

- Kind: method
- Signature: (self, fromResourceType, fromValue, toResourceType, toValue, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "fromResourceType", 
      "fromValue", 
      "toResourceType", 
      "toValue"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/resources_converter/resources_convert_dialog.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/resources_converter/resources_convert_dialog.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.showBuyDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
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

### holiday_ops.gui.impl.lobby.dialogs.dialogs.showDiscountDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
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

### holiday_ops.gui.impl.lobby.dialogs.dialogs.showFullscreenConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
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

### holiday_ops.gui.impl.lobby.dialogs.dialogs.showHangarNameChangeConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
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

### holiday_ops.gui.impl.lobby.dialogs.dialogs.showResourcesConvertDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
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

### holiday_ops.gui.impl.lobby.dialogs.dialogs.showSimple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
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

### holiday_ops.gui.impl.lobby.dialogs.dialogs.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- holiday_ops.gui.impl.lobby.dialogs.dialogs.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._onAccept (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._onCancel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper.createIfNotExist (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper.stopWaiting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper.wait (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._NameChangeDialog__onAccept (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._NameChangeDialog__onCancel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._ResourcesConvertDialogView__onBalanceUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._ResourcesConvertDialogView__onWalletChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._ResourcesConvertDialogView__updateBalance (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._onAccept (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._onCancel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView — DECLARES_METHOD → holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView — INHERITS → gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.dialogs — IMPORTS → gui.impl.dialogs.dialogs (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:54:44Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 32 relationships.

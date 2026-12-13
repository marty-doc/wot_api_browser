# holiday_ops.gui.impl.lobby.dialogs.dialogs runtime API

- Module: holiday_ops.gui.impl.lobby.dialogs.dialogs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:00Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.dialogs.dialogs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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
  "attribute_count": 5, 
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
  "attribute_count": 14, 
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
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._onAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._onLoading

- Kind: method
- Signature: (self, vehicle, discountValue, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView"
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
  "attribute_count": 15, 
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
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper.createIfNotExist

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper.stopWaiting

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._NameChangeDialog__onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog"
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
  "attribute_count": 21, 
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
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._ResourcesConvertDialogView__onWalletChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._ResourcesConvertDialogView__updateBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._onAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._onLoading

- Kind: method
- Signature: (self, fromResourceType, fromValue, toResourceType, toValue, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView"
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
  "attribute_count": 19, 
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
  "callable": true
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.showDiscountDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.showFullscreenConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.showHangarNameChangeConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.showResourcesConvertDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.showSimple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:32:00Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 32 relationships.

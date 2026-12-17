# open_bundle.gui.impl.lobby.notifications.start_notification runtime API

- Module: open_bundle.gui.impl.lobby.notifications.start_notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:10:31Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### open_bundle.gui.impl.lobby.notifications.start_notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "IOpenBundleController", 
    "NotificationBase", 
    "StartNotification", 
    "StartNotificationModel", 
    "absolute_import", 
    "dependency", 
    "setStartNotificationShown", 
    "showOpenBundleMainView"
  ]
}

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController"
}

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_NotificationBase__updatePrebattleControls", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_closeNotificationCenter", 
    "_finalize", 
    "_getEvents", 
    "_getPayload", 
    "_isPopUp", 
    "_linkageData", 
    "_onLoading", 
    "_update", 
    "linkageData"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._closeNotificationCenter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._getPayload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase.linkageData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase"
}

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_StartNotification__onOpenBundle", 
    "_StartNotification__onSettingsChanged", 
    "_StartNotification__onStatusChanged", 
    "_StartNotification__openBundle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_update", 
    "bundleID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._StartNotification__onOpenBundle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/start_notification.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._StartNotification__onSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/start_notification.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._StartNotification__onStatusChanged

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/start_notification.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/start_notification.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/start_notification.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/start_notification.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification.bundleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification"
}

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification"
}

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getBundleID", 
    "getBundleType", 
    "getIsButtonDisabled", 
    "onOpenBundle", 
    "setBundleID", 
    "setBundleType", 
    "setIsButtonDisabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/notifications/start_notification_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.getBundleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/notifications/start_notification_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.getBundleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/notifications/start_notification_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.getIsButtonDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/notifications/start_notification_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.setBundleID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/notifications/start_notification_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.setBundleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/notifications/start_notification_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.setIsButtonDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/notifications/start_notification_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.setStartNotificationShown

- Kind: function
- Signature: (bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/account_settings.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.gui.impl.lobby.notifications.start_notification.showOpenBundleMainView

- Kind: function
- Signature: (bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/shared/event_dispatcher.py", 
    "first_line": 7, 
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

- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.start_notification.IOpenBundleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._canNavigate (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._finalize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._getEvents (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._getPayload (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._onLoading (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase._update (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase.linkageData (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.start_notification.NotificationBase — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel._initialize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.getBundleID (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.getBundleType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.getIsButtonDisabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.setBundleID (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.setBundleType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel.setIsButtonDisabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotificationModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._StartNotification__onOpenBundle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._StartNotification__onSettingsChanged (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._StartNotification__onStatusChanged (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._canNavigate (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._getEvents (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification — DECLARES_METHOD → open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification._update (Runtime class dictionary)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification.bundleID (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification.viewModel (Runtime property descriptor)
- open_bundle.gui.impl.lobby.notifications.start_notification.StartNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- open_bundle.gui.impl.lobby.notifications.start_notification — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:10:31Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 45 relationships.

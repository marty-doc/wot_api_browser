# open_bundle.notification runtime API

- Module: open_bundle.notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:01Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### open_bundle.notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "GFNotificationTemplates", 
    "OpenBundleListener", 
    "OpenBundleReminderHandler", 
    "R", 
    "SpecialRewardsNotification", 
    "StartNotification", 
    "absolute_import", 
    "actions_handlers", 
    "decorators", 
    "listeners", 
    "registerGamefaceNotifications", 
    "registerNotificationsActionsHandlers", 
    "registerNotificationsListeners", 
    "registerOpenBundleNotifications"
  ]
}

### open_bundle.notification.GFNotificationTemplates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "SPECIAL_REWARDS_NOTIFICATION", 
    "START_NOTIFICATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### open_bundle.notification.OpenBundleListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_OpenBundleListener__ENTITY_ID", 
    "_OpenBundleListener__hangarSpace", 
    "_OpenBundleListener__isNYIntroPending", 
    "_OpenBundleListener__onOverlayStateChanged", 
    "_OpenBundleListener__onStatusChanged", 
    "_OpenBundleListener__openBundle", 
    "_OpenBundleListener__overlay", 
    "_OpenBundleListener__pushEventNotification", 
    "_OpenBundleListener__pushReminderNotification", 
    "_OpenBundleListener__pushStartNotification", 
    "_OpenBundleListener__settingsCore", 
    "_OpenBundleListener__tryNotify", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### open_bundle.notification.OpenBundleListener._OpenBundleListener__isNYIntroPending

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/notification/listeners.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.OpenBundleListener._OpenBundleListener__onOverlayStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/notification/listeners.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.OpenBundleListener._OpenBundleListener__onStatusChanged

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/notification/listeners.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.OpenBundleListener._OpenBundleListener__pushEventNotification

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/notification/listeners.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.OpenBundleListener._OpenBundleListener__pushReminderNotification

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/notification/listeners.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.OpenBundleListener._OpenBundleListener__pushStartNotification

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/notification/listeners.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.OpenBundleListener._OpenBundleListener__tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/notification/listeners.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.OpenBundleListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/notification/listeners.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.OpenBundleListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/notification/listeners.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.OpenBundleReminderHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

### open_bundle.notification.OpenBundleReminderHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleReminderHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/notification/actions_handlers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.OpenBundleReminderHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleReminderHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/notification/actions_handlers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.OpenBundleReminderHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleReminderHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/notification/actions_handlers.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.SpecialRewardsNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_SpecialRewardsNotification__c11nService", 
    "_SpecialRewardsNotification__fillBonuses", 
    "_SpecialRewardsNotification__getAllRewards", 
    "_SpecialRewardsNotification__itemsCache", 
    "_SpecialRewardsNotification__onInventoryUpdate", 
    "_SpecialRewardsNotification__onShowReward", 
    "_SpecialRewardsNotification__openBundle", 
    "_SpecialRewardsNotification__selectVehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getCallbacks", 
    "_getEvents", 
    "_update", 
    "bundleID", 
    "cellRewards", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

### open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__fillBonuses

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__getAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/special_rewards_notification.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__onInventoryUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/special_rewards_notification.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__onShowReward

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__selectVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/special_rewards_notification.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.SpecialRewardsNotification._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/special_rewards_notification.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.SpecialRewardsNotification._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/special_rewards_notification.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.SpecialRewardsNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/special_rewards_notification.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.SpecialRewardsNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/impl/lobby/notifications/special_rewards_notification.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.SpecialRewardsNotification.bundleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

### open_bundle.notification.SpecialRewardsNotification.cellRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

### open_bundle.notification.SpecialRewardsNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

### open_bundle.notification.StartNotification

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

### open_bundle.notification.StartNotification._StartNotification__onOpenBundle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.StartNotification", 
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

### open_bundle.notification.StartNotification._StartNotification__onSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.StartNotification", 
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

### open_bundle.notification.StartNotification._StartNotification__onStatusChanged

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.StartNotification", 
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

### open_bundle.notification.StartNotification._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.StartNotification", 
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

### open_bundle.notification.StartNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.StartNotification", 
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

### open_bundle.notification.StartNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.StartNotification", 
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

### open_bundle.notification.StartNotification.bundleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.notification.StartNotification"
}

### open_bundle.notification.StartNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.notification.StartNotification"
}

### open_bundle.notification.registerGamefaceNotifications

- Kind: function
- Signature: (gamefaceNotifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gamefaceNotifications"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1036, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.registerNotificationsActionsHandlers

- Kind: function
- Signature: (handlersClasses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "handlersClasses"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.registerNotificationsListeners

- Kind: function
- Signature: (listenerClasses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "listenerClasses"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.notification.registerOpenBundleNotifications

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/notification/__init__.py", 
    "first_line": 15, 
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

- open_bundle.notification.GFNotificationTemplates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.notification.OpenBundleListener — DECLARES_METHOD → open_bundle.notification.OpenBundleListener._OpenBundleListener__isNYIntroPending (Runtime class dictionary)
- open_bundle.notification.OpenBundleListener — DECLARES_METHOD → open_bundle.notification.OpenBundleListener._OpenBundleListener__onOverlayStateChanged (Runtime class dictionary)
- open_bundle.notification.OpenBundleListener — DECLARES_METHOD → open_bundle.notification.OpenBundleListener._OpenBundleListener__onStatusChanged (Runtime class dictionary)
- open_bundle.notification.OpenBundleListener — DECLARES_METHOD → open_bundle.notification.OpenBundleListener._OpenBundleListener__pushEventNotification (Runtime class dictionary)
- open_bundle.notification.OpenBundleListener — DECLARES_METHOD → open_bundle.notification.OpenBundleListener._OpenBundleListener__pushReminderNotification (Runtime class dictionary)
- open_bundle.notification.OpenBundleListener — DECLARES_METHOD → open_bundle.notification.OpenBundleListener._OpenBundleListener__pushStartNotification (Runtime class dictionary)
- open_bundle.notification.OpenBundleListener — DECLARES_METHOD → open_bundle.notification.OpenBundleListener._OpenBundleListener__tryNotify (Runtime class dictionary)
- open_bundle.notification.OpenBundleListener — DECLARES_METHOD → open_bundle.notification.OpenBundleListener.start (Runtime class dictionary)
- open_bundle.notification.OpenBundleListener — DECLARES_METHOD → open_bundle.notification.OpenBundleListener.stop (Runtime class dictionary)
- open_bundle.notification.OpenBundleListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- open_bundle.notification.OpenBundleReminderHandler — DECLARES_METHOD → open_bundle.notification.OpenBundleReminderHandler.doAction (Runtime class dictionary)
- open_bundle.notification.OpenBundleReminderHandler — DECLARES_METHOD → open_bundle.notification.OpenBundleReminderHandler.getActions (Runtime class dictionary)
- open_bundle.notification.OpenBundleReminderHandler — DECLARES_METHOD → open_bundle.notification.OpenBundleReminderHandler.getNotType (Runtime class dictionary)
- open_bundle.notification.OpenBundleReminderHandler — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- open_bundle.notification.SpecialRewardsNotification — DECLARES_METHOD → open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__fillBonuses (Runtime class dictionary)
- open_bundle.notification.SpecialRewardsNotification — DECLARES_METHOD → open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__getAllRewards (Runtime class dictionary)
- open_bundle.notification.SpecialRewardsNotification — DECLARES_METHOD → open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__onInventoryUpdate (Runtime class dictionary)
- open_bundle.notification.SpecialRewardsNotification — DECLARES_METHOD → open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__onShowReward (Runtime class dictionary)
- open_bundle.notification.SpecialRewardsNotification — DECLARES_METHOD → open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__selectVehicle (Runtime class dictionary)
- open_bundle.notification.SpecialRewardsNotification — DECLARES_METHOD → open_bundle.notification.SpecialRewardsNotification._canNavigate (Runtime class dictionary)
- open_bundle.notification.SpecialRewardsNotification — DECLARES_METHOD → open_bundle.notification.SpecialRewardsNotification._getCallbacks (Runtime class dictionary)
- open_bundle.notification.SpecialRewardsNotification — DECLARES_METHOD → open_bundle.notification.SpecialRewardsNotification._getEvents (Runtime class dictionary)
- open_bundle.notification.SpecialRewardsNotification — DECLARES_METHOD → open_bundle.notification.SpecialRewardsNotification._update (Runtime class dictionary)
- open_bundle.notification.SpecialRewardsNotification — DECLARES_PROPERTY → open_bundle.notification.SpecialRewardsNotification.bundleID (Runtime property descriptor)
- open_bundle.notification.SpecialRewardsNotification — DECLARES_PROPERTY → open_bundle.notification.SpecialRewardsNotification.cellRewards (Runtime property descriptor)
- open_bundle.notification.SpecialRewardsNotification — DECLARES_PROPERTY → open_bundle.notification.SpecialRewardsNotification.viewModel (Runtime property descriptor)
- open_bundle.notification.SpecialRewardsNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- open_bundle.notification.StartNotification — DECLARES_METHOD → open_bundle.notification.StartNotification._StartNotification__onOpenBundle (Runtime class dictionary)
- open_bundle.notification.StartNotification — DECLARES_METHOD → open_bundle.notification.StartNotification._StartNotification__onSettingsChanged (Runtime class dictionary)
- open_bundle.notification.StartNotification — DECLARES_METHOD → open_bundle.notification.StartNotification._StartNotification__onStatusChanged (Runtime class dictionary)
- open_bundle.notification.StartNotification — DECLARES_METHOD → open_bundle.notification.StartNotification._canNavigate (Runtime class dictionary)
- open_bundle.notification.StartNotification — DECLARES_METHOD → open_bundle.notification.StartNotification._getEvents (Runtime class dictionary)
- open_bundle.notification.StartNotification — DECLARES_METHOD → open_bundle.notification.StartNotification._update (Runtime class dictionary)
- open_bundle.notification.StartNotification — DECLARES_PROPERTY → open_bundle.notification.StartNotification.bundleID (Runtime property descriptor)
- open_bundle.notification.StartNotification — DECLARES_PROPERTY → open_bundle.notification.StartNotification.viewModel (Runtime property descriptor)
- open_bundle.notification.StartNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- open_bundle.notification — IMPORTS → open_bundle.notification.actions_handlers (Runtime module namespace reference)
- open_bundle.notification — IMPORTS → open_bundle.notification.decorators (Runtime module namespace reference)
- open_bundle.notification — IMPORTS → open_bundle.notification.listeners (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:01Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 40 relationships.

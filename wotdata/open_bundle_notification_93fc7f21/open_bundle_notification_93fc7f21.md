# open_bundle.notification runtime API

- Module: open_bundle.notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:06Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### open_bundle.notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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
  "attribute_count": 4, 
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
  "attribute_count": 12, 
  "attribute_names": [
    "_OpenBundleListener__ENTITY_ID", 
    "_OpenBundleListener__onStatusChanged", 
    "_OpenBundleListener__openBundle", 
    "_OpenBundleListener__pushEventNotification", 
    "_OpenBundleListener__pushReminderNotification", 
    "_OpenBundleListener__pushStartNotification", 
    "_OpenBundleListener__tryNotify", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### open_bundle.notification.OpenBundleListener._OpenBundleListener__onStatusChanged

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleListener"
}

### open_bundle.notification.OpenBundleListener._OpenBundleListener__pushEventNotification

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleListener"
}

### open_bundle.notification.OpenBundleListener._OpenBundleListener__pushReminderNotification

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleListener"
}

### open_bundle.notification.OpenBundleListener._OpenBundleListener__pushStartNotification

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleListener"
}

### open_bundle.notification.OpenBundleListener._OpenBundleListener__tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleListener"
}

### open_bundle.notification.OpenBundleListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleListener"
}

### open_bundle.notification.OpenBundleListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleListener"
}

### open_bundle.notification.OpenBundleReminderHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "open_bundle.notification.OpenBundleReminderHandler"
}

### open_bundle.notification.OpenBundleReminderHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleReminderHandler"
}

### open_bundle.notification.OpenBundleReminderHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.OpenBundleReminderHandler"
}

### open_bundle.notification.SpecialRewardsNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

### open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__getAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

### open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__onInventoryUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

### open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__onShowReward

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

### open_bundle.notification.SpecialRewardsNotification._SpecialRewardsNotification__selectVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

### open_bundle.notification.SpecialRewardsNotification._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

### open_bundle.notification.SpecialRewardsNotification._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

### open_bundle.notification.SpecialRewardsNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
}

### open_bundle.notification.SpecialRewardsNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.SpecialRewardsNotification"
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
  "attribute_count": 17, 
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
  "owner_class": "open_bundle.notification.StartNotification"
}

### open_bundle.notification.StartNotification._StartNotification__onSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.StartNotification"
}

### open_bundle.notification.StartNotification._StartNotification__onStatusChanged

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.StartNotification"
}

### open_bundle.notification.StartNotification._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.StartNotification"
}

### open_bundle.notification.StartNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.StartNotification"
}

### open_bundle.notification.StartNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.StartNotification"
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
  "callable": true
}

### open_bundle.notification.registerNotificationsActionsHandlers

- Kind: function
- Signature: (handlersClasses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.notification.registerNotificationsListeners

- Kind: function
- Signature: (listenerClasses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.notification.registerOpenBundleNotifications

- Kind: function
- Signature: ()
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

- open_bundle.notification.GFNotificationTemplates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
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

- 2026-12-13T12:35:06Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 38 relationships.

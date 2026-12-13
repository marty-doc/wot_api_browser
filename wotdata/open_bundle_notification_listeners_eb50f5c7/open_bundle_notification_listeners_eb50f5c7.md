# open_bundle.notification.listeners runtime API

- Module: open_bundle.notification.listeners
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:07Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### open_bundle.notification.listeners

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "GFNotificationTemplates", 
    "IOpenBundleController", 
    "ONE_DAY", 
    "OpenBundleListener", 
    "OpenBundleReminderDecorator", 
    "OpenBundleStartDecorator", 
    "TimeFormatter", 
    "_NotificationListener", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getCache", 
    "getServerUTCTime", 
    "getTextResource", 
    "isReminderNotificationShown", 
    "isStartNotificationShown", 
    "makeLocalServerTime", 
    "setReminderNotificationShown", 
    "uuid"
  ]
}

### open_bundle.notification.listeners.GFNotificationTemplates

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

### open_bundle.notification.listeners.IOpenBundleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### open_bundle.notification.listeners.IOpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

### open_bundle.notification.listeners.IOpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

### open_bundle.notification.listeners.IOpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

### open_bundle.notification.listeners.IOpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

### open_bundle.notification.listeners.IOpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

### open_bundle.notification.listeners.IOpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

### open_bundle.notification.listeners.IOpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

### open_bundle.notification.listeners.IOpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

### open_bundle.notification.listeners.IOpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

### open_bundle.notification.listeners.IOpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

### open_bundle.notification.listeners.IOpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

### open_bundle.notification.listeners.IOpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

### open_bundle.notification.listeners.IOpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

### open_bundle.notification.listeners.IOpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

### open_bundle.notification.listeners.IOpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.IOpenBundleController"
}

### open_bundle.notification.listeners.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### open_bundle.notification.listeners.OpenBundleListener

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

### open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__onStatusChanged

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.OpenBundleListener"
}

### open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__pushEventNotification

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.OpenBundleListener"
}

### open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__pushReminderNotification

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.OpenBundleListener"
}

### open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__pushStartNotification

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.OpenBundleListener"
}

### open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.OpenBundleListener"
}

### open_bundle.notification.listeners.OpenBundleListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.OpenBundleListener"
}

### open_bundle.notification.listeners.OpenBundleListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.OpenBundleListener"
}

### open_bundle.notification.listeners.OpenBundleReminderDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_OpenBundleReminderDecorator__ENTITY_ID", 
    "_OpenBundleReminderDecorator__makeEntity", 
    "_OpenBundleReminderDecorator__makeSettings", 
    "_OpenBundleReminderDecorator__openBundle", 
    "_OpenBundleReminderDecorator__update", 
    "_OpenBundleReminderDecorator__updateEntityButtons", 
    "_getEvents", 
    "_make", 
    "getSavedData"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### open_bundle.notification.listeners.OpenBundleReminderDecorator._OpenBundleReminderDecorator__makeEntity

- Kind: method
- Signature: (self, message, savedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.OpenBundleReminderDecorator"
}

### open_bundle.notification.listeners.OpenBundleReminderDecorator._OpenBundleReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.OpenBundleReminderDecorator"
}

### open_bundle.notification.listeners.OpenBundleReminderDecorator._OpenBundleReminderDecorator__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.OpenBundleReminderDecorator"
}

### open_bundle.notification.listeners.OpenBundleReminderDecorator._OpenBundleReminderDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.OpenBundleReminderDecorator"
}

### open_bundle.notification.listeners.OpenBundleReminderDecorator._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.OpenBundleReminderDecorator"
}

### open_bundle.notification.listeners.OpenBundleReminderDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.OpenBundleReminderDecorator"
}

### open_bundle.notification.listeners.OpenBundleReminderDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.OpenBundleReminderDecorator"
}

### open_bundle.notification.listeners.OpenBundleStartDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_OpenBundleStartDecorator__makeEntity", 
    "_OpenBundleStartDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### open_bundle.notification.listeners.OpenBundleStartDecorator._OpenBundleStartDecorator__makeEntity

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.OpenBundleStartDecorator"
}

### open_bundle.notification.listeners.OpenBundleStartDecorator._OpenBundleStartDecorator__makeSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.OpenBundleStartDecorator"
}

### open_bundle.notification.listeners.OpenBundleStartDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.OpenBundleStartDecorator"
}

### open_bundle.notification.listeners.OpenBundleStartDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.OpenBundleStartDecorator"
}

### open_bundle.notification.listeners.TimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.notification.listeners.TimeFormatter.getActualMsgTimeStr

- Kind: method
- Signature: (cls, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

### open_bundle.notification.listeners.TimeFormatter.getLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

### open_bundle.notification.listeners.TimeFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

### open_bundle.notification.listeners.TimeFormatter.getMessageEmptyFormatU

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

### open_bundle.notification.listeners.TimeFormatter.getMessageLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

### open_bundle.notification.listeners.TimeFormatter.getMessageLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

### open_bundle.notification.listeners.TimeFormatter.getMessageShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

### open_bundle.notification.listeners.TimeFormatter.getMessageTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

### open_bundle.notification.listeners.TimeFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

### open_bundle.notification.listeners.TimeFormatter.getShortDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

### open_bundle.notification.listeners.TimeFormatter.getShortTimeDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

### open_bundle.notification.listeners.TimeFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners.TimeFormatter"
}

### open_bundle.notification.listeners._NotificationListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "request", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.notification.listeners._NotificationListener.request

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners._NotificationListener"
}

### open_bundle.notification.listeners._NotificationListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners._NotificationListener"
}

### open_bundle.notification.listeners._NotificationListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.notification.listeners._NotificationListener"
}

### open_bundle.notification.listeners.getCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.notification.listeners.getServerUTCTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.notification.listeners.getTextResource

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.notification.listeners.isReminderNotificationShown

- Kind: function
- Signature: (bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.notification.listeners.isStartNotificationShown

- Kind: function
- Signature: (bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.notification.listeners.makeLocalServerTime

- Kind: function
- Signature: (serverTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.notification.listeners.setReminderNotificationShown

- Kind: function
- Signature: (bundleID)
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

- open_bundle.notification.listeners.GFNotificationTemplates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.notification.listeners.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.listeners.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.listeners.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.listeners.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.listeners.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.listeners.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.listeners.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.listeners.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.listeners.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.listeners.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.listeners.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.listeners.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.listeners.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController — DECLARES_METHOD → open_bundle.notification.listeners.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.notification.listeners.IOpenBundleController — DECLARES_PROPERTY → open_bundle.notification.listeners.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.notification.listeners.IOpenBundleController — DECLARES_PROPERTY → open_bundle.notification.listeners.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.notification.listeners.IOpenBundleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.notification.listeners.OpenBundleListener — DECLARES_METHOD → open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__onStatusChanged (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleListener — DECLARES_METHOD → open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__pushEventNotification (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleListener — DECLARES_METHOD → open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__pushReminderNotification (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleListener — DECLARES_METHOD → open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__pushStartNotification (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleListener — DECLARES_METHOD → open_bundle.notification.listeners.OpenBundleListener._OpenBundleListener__tryNotify (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleListener — DECLARES_METHOD → open_bundle.notification.listeners.OpenBundleListener.start (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleListener — DECLARES_METHOD → open_bundle.notification.listeners.OpenBundleListener.stop (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- open_bundle.notification.listeners.OpenBundleReminderDecorator — DECLARES_METHOD → open_bundle.notification.listeners.OpenBundleReminderDecorator._OpenBundleReminderDecorator__makeEntity (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleReminderDecorator — DECLARES_METHOD → open_bundle.notification.listeners.OpenBundleReminderDecorator._OpenBundleReminderDecorator__makeSettings (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleReminderDecorator — DECLARES_METHOD → open_bundle.notification.listeners.OpenBundleReminderDecorator._OpenBundleReminderDecorator__update (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleReminderDecorator — DECLARES_METHOD → open_bundle.notification.listeners.OpenBundleReminderDecorator._OpenBundleReminderDecorator__updateEntityButtons (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleReminderDecorator — DECLARES_METHOD → open_bundle.notification.listeners.OpenBundleReminderDecorator._getEvents (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleReminderDecorator — DECLARES_METHOD → open_bundle.notification.listeners.OpenBundleReminderDecorator._make (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleReminderDecorator — DECLARES_METHOD → open_bundle.notification.listeners.OpenBundleReminderDecorator.getSavedData (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleReminderDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- open_bundle.notification.listeners.OpenBundleStartDecorator — DECLARES_METHOD → open_bundle.notification.listeners.OpenBundleStartDecorator._OpenBundleStartDecorator__makeEntity (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleStartDecorator — DECLARES_METHOD → open_bundle.notification.listeners.OpenBundleStartDecorator._OpenBundleStartDecorator__makeSettings (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleStartDecorator — DECLARES_METHOD → open_bundle.notification.listeners.OpenBundleStartDecorator.getGroup (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleStartDecorator — DECLARES_METHOD → open_bundle.notification.listeners.OpenBundleStartDecorator.getType (Runtime class dictionary)
- open_bundle.notification.listeners.OpenBundleStartDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- open_bundle.notification.listeners.TimeFormatter — DECLARES_METHOD → open_bundle.notification.listeners.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter — DECLARES_METHOD → open_bundle.notification.listeners.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter — DECLARES_METHOD → open_bundle.notification.listeners.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter — DECLARES_METHOD → open_bundle.notification.listeners.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter — DECLARES_METHOD → open_bundle.notification.listeners.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter — DECLARES_METHOD → open_bundle.notification.listeners.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter — DECLARES_METHOD → open_bundle.notification.listeners.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter — DECLARES_METHOD → open_bundle.notification.listeners.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter — DECLARES_METHOD → open_bundle.notification.listeners.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter — DECLARES_METHOD → open_bundle.notification.listeners.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter — DECLARES_METHOD → open_bundle.notification.listeners.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter — DECLARES_METHOD → open_bundle.notification.listeners.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- open_bundle.notification.listeners.TimeFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.notification.listeners._NotificationListener — DECLARES_METHOD → open_bundle.notification.listeners._NotificationListener.request (Runtime class dictionary)
- open_bundle.notification.listeners._NotificationListener — DECLARES_METHOD → open_bundle.notification.listeners._NotificationListener.start (Runtime class dictionary)
- open_bundle.notification.listeners._NotificationListener — DECLARES_METHOD → open_bundle.notification.listeners._NotificationListener.stop (Runtime class dictionary)
- open_bundle.notification.listeners._NotificationListener — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.notification.listeners — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- open_bundle.notification.listeners — IMPORTS → helpers.dependency (Runtime module namespace reference)
- open_bundle.notification.listeners — IMPORTS → uuid (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:07Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 58 relationships.

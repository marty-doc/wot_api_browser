# notification.NotificationsModel runtime API

- Module: notification.NotificationsModel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:46Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### notification.NotificationsModel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Event", 
    "NOTIFICATION_STATE", 
    "NotificationsCollection", 
    "NotificationsListeners", 
    "NotificationsModel", 
    "absolute_import"
  ]
}

### notification.NotificationsModel.NOTIFICATION_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LIST", 
    "POPUPS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.NotificationsModel.NotificationsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_NotificationsCollection__removeNotification", 
    "addItem", 
    "clear", 
    "default", 
    "getItem", 
    "getListIterator", 
    "removeItem", 
    "removeItemsByType", 
    "updateItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.NotificationsModel.NotificationsCollection._NotificationsCollection__removeNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsCollection"
}

### notification.NotificationsModel.NotificationsCollection.addItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsCollection"
}

### notification.NotificationsModel.NotificationsCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsCollection"
}

### notification.NotificationsModel.NotificationsCollection.default

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsCollection"
}

### notification.NotificationsModel.NotificationsCollection.getItem

- Kind: method
- Signature: (self, typeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsCollection"
}

### notification.NotificationsModel.NotificationsCollection.getListIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsCollection"
}

### notification.NotificationsModel.NotificationsCollection.removeItem

- Kind: method
- Signature: (self, typeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsCollection"
}

### notification.NotificationsModel.NotificationsCollection.removeItemsByType

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsCollection"
}

### notification.NotificationsModel.NotificationsCollection.updateItem

- Kind: method
- Signature: (self, typeID, itemID, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsCollection"
}

### notification.NotificationsModel.NotificationsListeners

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### notification.NotificationsModel.NotificationsListeners.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsListeners"
}

### notification.NotificationsModel.NotificationsListeners.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsListeners"
}

### notification.NotificationsModel.NotificationsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_NotificationsModel__onNotificationRemoved", 
    "_NotificationsModel__setDisplayState", 
    "addNotification", 
    "cleanUp", 
    "collection", 
    "decrementNotifiedMessagesCount", 
    "getDisplayState", 
    "getFirstEntry", 
    "getNotification", 
    "getNotifiedMessagesCount", 
    "hasNotification", 
    "incrementNotifiedMessagesCount", 
    "removeNotification", 
    "removeNotificationsByType", 
    "resetNotifiedMessagesCount", 
    "setListDisplayState", 
    "setPopupsDisplayState", 
    "setup", 
    "updateNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.NotificationsModel.NotificationsModel._NotificationsModel__onNotificationRemoved

- Kind: method
- Signature: (self, typeID, entityID, groupID, countOnce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

### notification.NotificationsModel.NotificationsModel._NotificationsModel__setDisplayState

- Kind: method
- Signature: (self, newState, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

### notification.NotificationsModel.NotificationsModel.addNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

### notification.NotificationsModel.NotificationsModel.cleanUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

### notification.NotificationsModel.NotificationsModel.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

### notification.NotificationsModel.NotificationsModel.decrementNotifiedMessagesCount

- Kind: method
- Signature: (self, group, typeID, entityID, countOnlyOnce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

### notification.NotificationsModel.NotificationsModel.getDisplayState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

### notification.NotificationsModel.NotificationsModel.getFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

### notification.NotificationsModel.NotificationsModel.getNotification

- Kind: method
- Signature: (self, typeID, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

### notification.NotificationsModel.NotificationsModel.getNotifiedMessagesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

### notification.NotificationsModel.NotificationsModel.hasNotification

- Kind: method
- Signature: (self, typeID, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

### notification.NotificationsModel.NotificationsModel.incrementNotifiedMessagesCount

- Kind: method
- Signature: (self, group, typeID, entityID, countOnlyOnce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

### notification.NotificationsModel.NotificationsModel.removeNotification

- Kind: method
- Signature: (self, typeID, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

### notification.NotificationsModel.NotificationsModel.removeNotificationsByType

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

### notification.NotificationsModel.NotificationsModel.resetNotifiedMessagesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

### notification.NotificationsModel.NotificationsModel.setListDisplayState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

### notification.NotificationsModel.NotificationsModel.setPopupsDisplayState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

### notification.NotificationsModel.NotificationsModel.setup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

### notification.NotificationsModel.NotificationsModel.updateNotification

- Kind: method
- Signature: (self, typeID, entityID, entity, isStateChanged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationsModel.NotificationsModel"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- notification.NotificationsModel.NOTIFICATION_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationsModel.NotificationsCollection — DECLARES_METHOD → notification.NotificationsModel.NotificationsCollection._NotificationsCollection__removeNotification (Runtime class dictionary)
- notification.NotificationsModel.NotificationsCollection — DECLARES_METHOD → notification.NotificationsModel.NotificationsCollection.addItem (Runtime class dictionary)
- notification.NotificationsModel.NotificationsCollection — DECLARES_METHOD → notification.NotificationsModel.NotificationsCollection.clear (Runtime class dictionary)
- notification.NotificationsModel.NotificationsCollection — DECLARES_METHOD → notification.NotificationsModel.NotificationsCollection.default (Runtime class dictionary)
- notification.NotificationsModel.NotificationsCollection — DECLARES_METHOD → notification.NotificationsModel.NotificationsCollection.getItem (Runtime class dictionary)
- notification.NotificationsModel.NotificationsCollection — DECLARES_METHOD → notification.NotificationsModel.NotificationsCollection.getListIterator (Runtime class dictionary)
- notification.NotificationsModel.NotificationsCollection — DECLARES_METHOD → notification.NotificationsModel.NotificationsCollection.removeItem (Runtime class dictionary)
- notification.NotificationsModel.NotificationsCollection — DECLARES_METHOD → notification.NotificationsModel.NotificationsCollection.removeItemsByType (Runtime class dictionary)
- notification.NotificationsModel.NotificationsCollection — DECLARES_METHOD → notification.NotificationsModel.NotificationsCollection.updateItem (Runtime class dictionary)
- notification.NotificationsModel.NotificationsCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationsModel.NotificationsListeners — DECLARES_METHOD → notification.NotificationsModel.NotificationsListeners.start (Runtime class dictionary)
- notification.NotificationsModel.NotificationsListeners — DECLARES_METHOD → notification.NotificationsModel.NotificationsListeners.stop (Runtime class dictionary)
- notification.NotificationsModel.NotificationsListeners — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- notification.NotificationsModel.NotificationsModel — DECLARES_METHOD → notification.NotificationsModel.NotificationsModel._NotificationsModel__onNotificationRemoved (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel — DECLARES_METHOD → notification.NotificationsModel.NotificationsModel._NotificationsModel__setDisplayState (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel — DECLARES_METHOD → notification.NotificationsModel.NotificationsModel.addNotification (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel — DECLARES_METHOD → notification.NotificationsModel.NotificationsModel.cleanUp (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel — DECLARES_METHOD → notification.NotificationsModel.NotificationsModel.decrementNotifiedMessagesCount (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel — DECLARES_METHOD → notification.NotificationsModel.NotificationsModel.getDisplayState (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel — DECLARES_METHOD → notification.NotificationsModel.NotificationsModel.getFirstEntry (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel — DECLARES_METHOD → notification.NotificationsModel.NotificationsModel.getNotification (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel — DECLARES_METHOD → notification.NotificationsModel.NotificationsModel.getNotifiedMessagesCount (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel — DECLARES_METHOD → notification.NotificationsModel.NotificationsModel.hasNotification (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel — DECLARES_METHOD → notification.NotificationsModel.NotificationsModel.incrementNotifiedMessagesCount (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel — DECLARES_METHOD → notification.NotificationsModel.NotificationsModel.removeNotification (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel — DECLARES_METHOD → notification.NotificationsModel.NotificationsModel.removeNotificationsByType (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel — DECLARES_METHOD → notification.NotificationsModel.NotificationsModel.resetNotifiedMessagesCount (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel — DECLARES_METHOD → notification.NotificationsModel.NotificationsModel.setListDisplayState (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel — DECLARES_METHOD → notification.NotificationsModel.NotificationsModel.setPopupsDisplayState (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel — DECLARES_METHOD → notification.NotificationsModel.NotificationsModel.setup (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel — DECLARES_METHOD → notification.NotificationsModel.NotificationsModel.updateNotification (Runtime class dictionary)
- notification.NotificationsModel.NotificationsModel — DECLARES_PROPERTY → notification.NotificationsModel.NotificationsModel.collection (Runtime property descriptor)
- notification.NotificationsModel.NotificationsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationsModel — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:46Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 35 relationships.

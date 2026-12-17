# notification.NotificationMVC runtime API

- Module: notification.NotificationMVC
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:42Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### notification.NotificationMVC

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AlertController", 
    "NotificationsActionsHandlers", 
    "NotificationsCounter", 
    "NotificationsModel", 
    "_NotificationMVC", 
    "absolute_import", 
    "g_instance"
  ]
}

### notification.NotificationMVC.AlertController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isAlertShowing", 
    "showAlertMessage"
  ], 
  "bases": [
    "notification.BaseMessagesController.BaseMessagesController"
  ]
}

### notification.NotificationMVC.AlertController.isAlertShowing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.AlertController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/AlertController.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.AlertController.showAlertMessage

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.AlertController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### notification.NotificationMVC.NotificationsActionsHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_NotificationsActionsHandlers__multi", 
    "_NotificationsActionsHandlers__single", 
    "cleanUp", 
    "handleAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.NotificationMVC.NotificationsActionsHandlers.cleanUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsActionsHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsActionsHandlers.handleAction

- Kind: method
- Signature: (self, model, typeID, entityID, actionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsActionsHandlers", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "model", 
      "typeID", 
      "entityID", 
      "actionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/actions_handlers.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsCounter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "notification.NotificationsCounter._CounterCollection"
  ]
}

### notification.NotificationMVC.NotificationsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### notification.NotificationMVC.NotificationsModel._NotificationsModel__onNotificationRemoved

- Kind: method
- Signature: (self, typeID, entityID, groupID, countOnce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsModel", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "typeID", 
      "entityID", 
      "groupID", 
      "countOnce"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsModel.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsModel._NotificationsModel__setDisplayState

- Kind: method
- Signature: (self, newState, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newState", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsModel.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsModel.addNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsModel.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsModel.cleanUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsModel.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsModel.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationMVC.NotificationsModel"
}

### notification.NotificationMVC.NotificationsModel.decrementNotifiedMessagesCount

- Kind: method
- Signature: (self, group, typeID, entityID, countOnlyOnce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsModel", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "group", 
      "typeID", 
      "entityID", 
      "countOnlyOnce"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsModel.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsModel.getDisplayState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsModel.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsModel.getFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsModel.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsModel.getNotification

- Kind: method
- Signature: (self, typeID, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeID", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsModel.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsModel.getNotifiedMessagesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/notification/NotificationsModel.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsModel.hasNotification

- Kind: method
- Signature: (self, typeID, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeID", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsModel.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsModel.incrementNotifiedMessagesCount

- Kind: method
- Signature: (self, group, typeID, entityID, countOnlyOnce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsModel", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "group", 
      "typeID", 
      "entityID", 
      "countOnlyOnce"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsModel.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsModel.removeNotification

- Kind: method
- Signature: (self, typeID, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeID", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsModel.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsModel.removeNotificationsByType

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsModel.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsModel.resetNotifiedMessagesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/notification/NotificationsModel.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsModel.setListDisplayState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/notification/NotificationsModel.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsModel.setPopupsDisplayState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/notification/NotificationsModel.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsModel.setup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsModel.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.NotificationsModel.updateNotification

- Kind: method
- Signature: (self, typeID, entityID, entity, isStateChanged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC.NotificationsModel", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "typeID", 
      "entityID", 
      "entity", 
      "isStateChanged"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationsModel.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC._NotificationMVC

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "cleanUp", 
    "getAlertController", 
    "getModel", 
    "handleAction", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.NotificationMVC._NotificationMVC.cleanUp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC._NotificationMVC", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resetCounter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/NotificationMVC.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC._NotificationMVC.getAlertController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC._NotificationMVC", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationMVC.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC._NotificationMVC.getModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC._NotificationMVC", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationMVC.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC._NotificationMVC.handleAction

- Kind: method
- Signature: (self, typeID, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC._NotificationMVC", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "typeID", 
      "entityID", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationMVC.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC._NotificationMVC.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.NotificationMVC._NotificationMVC", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/NotificationMVC.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.NotificationMVC.g_instance

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "_NotificationMVC__model", 
      "type": "notification.NotificationsModel.NotificationsModel"
    }, 
    {
      "name": "_NotificationMVC__alertsController", 
      "type": "notification.AlertController.AlertController"
    }, 
    {
      "name": "_NotificationMVC__unreadMessagesCounter", 
      "type": "notification.NotificationsCounter.NotificationsCounter"
    }, 
    {
      "name": "_NotificationMVC__firstEntry", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_NotificationMVC__actionsHandlers", 
      "type": "notification.actions_handlers.NotificationsActionsHandlers"
    }
  ], 
  "class": "notification.NotificationMVC._NotificationMVC"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- notification.NotificationMVC.AlertController — DECLARES_METHOD → notification.NotificationMVC.AlertController.isAlertShowing (Runtime class dictionary)
- notification.NotificationMVC.AlertController — DECLARES_METHOD → notification.NotificationMVC.AlertController.showAlertMessage (Runtime class dictionary)
- notification.NotificationMVC.AlertController — INHERITS → notification.BaseMessagesController.BaseMessagesController (Runtime class __bases__)
- notification.NotificationMVC.NotificationsActionsHandlers — DECLARES_METHOD → notification.NotificationMVC.NotificationsActionsHandlers.cleanUp (Runtime class dictionary)
- notification.NotificationMVC.NotificationsActionsHandlers — DECLARES_METHOD → notification.NotificationMVC.NotificationsActionsHandlers.handleAction (Runtime class dictionary)
- notification.NotificationMVC.NotificationsActionsHandlers — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationMVC.NotificationsCounter — INHERITS → notification.NotificationsCounter._CounterCollection (Runtime class __bases__)
- notification.NotificationMVC.NotificationsModel — DECLARES_METHOD → notification.NotificationMVC.NotificationsModel._NotificationsModel__onNotificationRemoved (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel — DECLARES_METHOD → notification.NotificationMVC.NotificationsModel._NotificationsModel__setDisplayState (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel — DECLARES_METHOD → notification.NotificationMVC.NotificationsModel.addNotification (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel — DECLARES_METHOD → notification.NotificationMVC.NotificationsModel.cleanUp (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel — DECLARES_METHOD → notification.NotificationMVC.NotificationsModel.decrementNotifiedMessagesCount (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel — DECLARES_METHOD → notification.NotificationMVC.NotificationsModel.getDisplayState (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel — DECLARES_METHOD → notification.NotificationMVC.NotificationsModel.getFirstEntry (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel — DECLARES_METHOD → notification.NotificationMVC.NotificationsModel.getNotification (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel — DECLARES_METHOD → notification.NotificationMVC.NotificationsModel.getNotifiedMessagesCount (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel — DECLARES_METHOD → notification.NotificationMVC.NotificationsModel.hasNotification (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel — DECLARES_METHOD → notification.NotificationMVC.NotificationsModel.incrementNotifiedMessagesCount (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel — DECLARES_METHOD → notification.NotificationMVC.NotificationsModel.removeNotification (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel — DECLARES_METHOD → notification.NotificationMVC.NotificationsModel.removeNotificationsByType (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel — DECLARES_METHOD → notification.NotificationMVC.NotificationsModel.resetNotifiedMessagesCount (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel — DECLARES_METHOD → notification.NotificationMVC.NotificationsModel.setListDisplayState (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel — DECLARES_METHOD → notification.NotificationMVC.NotificationsModel.setPopupsDisplayState (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel — DECLARES_METHOD → notification.NotificationMVC.NotificationsModel.setup (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel — DECLARES_METHOD → notification.NotificationMVC.NotificationsModel.updateNotification (Runtime class dictionary)
- notification.NotificationMVC.NotificationsModel — DECLARES_PROPERTY → notification.NotificationMVC.NotificationsModel.collection (Runtime property descriptor)
- notification.NotificationMVC.NotificationsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationMVC._NotificationMVC — DECLARES_METHOD → notification.NotificationMVC._NotificationMVC.cleanUp (Runtime class dictionary)
- notification.NotificationMVC._NotificationMVC — DECLARES_METHOD → notification.NotificationMVC._NotificationMVC.getAlertController (Runtime class dictionary)
- notification.NotificationMVC._NotificationMVC — DECLARES_METHOD → notification.NotificationMVC._NotificationMVC.getModel (Runtime class dictionary)
- notification.NotificationMVC._NotificationMVC — DECLARES_METHOD → notification.NotificationMVC._NotificationMVC.handleAction (Runtime class dictionary)
- notification.NotificationMVC._NotificationMVC — DECLARES_METHOD → notification.NotificationMVC._NotificationMVC.initialize (Runtime class dictionary)
- notification.NotificationMVC._NotificationMVC — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.NotificationMVC — EXPOSES_RUNTIME_INSTANCE → notification.NotificationMVC._NotificationMVC (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:42Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 34 relationships.

# notification.BaseNotificationView runtime API

- Module: notification.BaseNotificationView
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:43Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### notification.BaseNotificationView

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BaseNotificationView", 
    "LOG_ERROR", 
    "_NOT_ID_TUPLE_INDEX", 
    "absolute_import"
  ]
}

### notification.BaseNotificationView.BaseNotificationView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getFlashID", 
    "_getNotificationID", 
    "cleanUp", 
    "setModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.BaseNotificationView.BaseNotificationView._getFlashID

- Kind: method
- Signature: (self, notificationInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.BaseNotificationView.BaseNotificationView"
}

### notification.BaseNotificationView.BaseNotificationView._getNotificationID

- Kind: method
- Signature: (self, flashId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.BaseNotificationView.BaseNotificationView"
}

### notification.BaseNotificationView.BaseNotificationView.cleanUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.BaseNotificationView.BaseNotificationView"
}

### notification.BaseNotificationView.BaseNotificationView.setModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.BaseNotificationView.BaseNotificationView"
}

### notification.BaseNotificationView.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### notification.BaseNotificationView._NOT_ID_TUPLE_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- notification.BaseNotificationView.BaseNotificationView — DECLARES_METHOD → notification.BaseNotificationView.BaseNotificationView._getFlashID (Runtime class dictionary)
- notification.BaseNotificationView.BaseNotificationView — DECLARES_METHOD → notification.BaseNotificationView.BaseNotificationView._getNotificationID (Runtime class dictionary)
- notification.BaseNotificationView.BaseNotificationView — DECLARES_METHOD → notification.BaseNotificationView.BaseNotificationView.cleanUp (Runtime class dictionary)
- notification.BaseNotificationView.BaseNotificationView — DECLARES_METHOD → notification.BaseNotificationView.BaseNotificationView.setModel (Runtime class dictionary)
- notification.BaseNotificationView.BaseNotificationView — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:43Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 5 relationships.

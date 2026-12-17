# notification.BaseNotificationView runtime API

- Module: notification.BaseNotificationView
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:33Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### notification.BaseNotificationView

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 4, 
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
  "owner_class": "notification.BaseNotificationView.BaseNotificationView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificationInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/BaseNotificationView.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.BaseNotificationView.BaseNotificationView._getNotificationID

- Kind: method
- Signature: (self, flashId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.BaseNotificationView.BaseNotificationView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flashId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/BaseNotificationView.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.BaseNotificationView.BaseNotificationView.cleanUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.BaseNotificationView.BaseNotificationView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/BaseNotificationView.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.BaseNotificationView.BaseNotificationView.setModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.BaseNotificationView.BaseNotificationView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/BaseNotificationView.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.BaseNotificationView.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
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

- 2026-12-17T13:08:33Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 5 relationships.

# one_time_gift.notification runtime API

- Module: one_time_gift.notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:09:29Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### one_time_gift.notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "RewardAvailableListener", 
    "absolute_import", 
    "decorators", 
    "listeners", 
    "registerNotificationsListeners", 
    "registerOTGNotificationsListeners"
  ]
}

### one_time_gift.notification.RewardAvailableListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_RewardAvailableListener__ENTITY_ID", 
    "_RewardAvailableListener__hasNotification", 
    "_RewardAvailableListener__isLoginPopup", 
    "_RewardAvailableListener__isLoginPopupBlocked", 
    "_RewardAvailableListener__isPopUpNotification", 
    "_RewardAvailableListener__isSeniorityAwardsStageCompleted", 
    "_RewardAvailableListener__itemsCache", 
    "_RewardAvailableListener__notifyAsPopup", 
    "_RewardAvailableListener__oneTimeGiftController", 
    "_RewardAvailableListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__hasNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isLoginPopup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isLoginPopupBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isPopUpNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isSeniorityAwardsStageCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__notifyAsPopup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__tryNotify

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.notification.RewardAvailableListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.RewardAvailableListener._createNotificationData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "priority"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "low"
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### one_time_gift.notification.RewardAvailableListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.RewardAvailableListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.notification.RewardAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/listeners.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.notification.registerNotificationsListeners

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

### one_time_gift.notification.registerOTGNotificationsListeners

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
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/__init__.py", 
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

- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__hasNotification (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isLoginPopup (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isLoginPopupBlocked (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isPopUpNotification (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__isSeniorityAwardsStageCompleted (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__notifyAsPopup (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener._RewardAvailableListener__tryNotify (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener._createDecorator (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener._createNotificationData (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener.start (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — DECLARES_METHOD → one_time_gift.notification.RewardAvailableListener.stop (Runtime class dictionary)
- one_time_gift.notification.RewardAvailableListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- one_time_gift.notification — IMPORTS → one_time_gift.notification.decorators (Runtime module namespace reference)
- one_time_gift.notification — IMPORTS → one_time_gift.notification.listeners (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:09:29Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 14 relationships.

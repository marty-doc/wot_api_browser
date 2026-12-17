# gui.shared.utils.scheduled_notifications runtime API

- Module: gui.shared.utils.scheduled_notifications
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:51Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### gui.shared.utils.scheduled_notifications

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AcyclicNotifier", 
    "BigWorld", 
    "DeltaNotifier", 
    "Notifiable", 
    "PeriodicNotifier", 
    "SimpleNotifier", 
    "TimerNotifier", 
    "_Notifier", 
    "_logger", 
    "absolute_import", 
    "findFirst", 
    "forEach", 
    "logging", 
    "operator", 
    "time_utils"
  ]
}

### gui.shared.utils.scheduled_notifications.AcyclicNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_onNotification"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.SimpleNotifier"
  ]
}

### gui.shared.utils.scheduled_notifications.AcyclicNotifier._onNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications.AcyclicNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications.DeltaNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.shared.utils.scheduled_notifications.DeltaNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications.DeltaNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.scheduled_notifications.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications.PeriodicNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.shared.utils.scheduled_notifications.PeriodicNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications.PeriodicNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.shared.utils.scheduled_notifications.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications.SimpleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications.TimerNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.shared.utils.scheduled_notifications.TimerNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications.TimerNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications._Notifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Notifier__cancelNotification", 
    "_Notifier__scheduleNextNotification", 
    "_cancelCallback", 
    "_getNextNotificationDelta", 
    "_onNotification", 
    "_registerCallback", 
    "clear", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.scheduled_notifications._Notifier._Notifier__cancelNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications._Notifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications._Notifier._Notifier__scheduleNextNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications._Notifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications._Notifier._cancelCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications._Notifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications._Notifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications._Notifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications._Notifier._onNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications._Notifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications._Notifier._registerCallback

- Kind: method
- Signature: (self, nextNotification, notificationHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications._Notifier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nextNotification", 
      "notificationHandler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications._Notifier.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications._Notifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications._Notifier.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications._Notifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications._Notifier.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.scheduled_notifications._Notifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.shared.utils.scheduled_notifications.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.scheduled_notifications.forEach

- Kind: function
- Signature: (function, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "function", 
      "sequence"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 60, 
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

- gui.shared.utils.scheduled_notifications.AcyclicNotifier — DECLARES_METHOD → gui.shared.utils.scheduled_notifications.AcyclicNotifier._onNotification (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications.AcyclicNotifier — INHERITS → gui.shared.utils.scheduled_notifications.SimpleNotifier (Runtime class __bases__)
- gui.shared.utils.scheduled_notifications.DeltaNotifier — DECLARES_METHOD → gui.shared.utils.scheduled_notifications.DeltaNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications.DeltaNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.shared.utils.scheduled_notifications.Notifiable — DECLARES_METHOD → gui.shared.utils.scheduled_notifications.Notifiable.addNotificator (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications.Notifiable — DECLARES_METHOD → gui.shared.utils.scheduled_notifications.Notifiable.addNotificators (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications.Notifiable — DECLARES_METHOD → gui.shared.utils.scheduled_notifications.Notifiable.clearNotification (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications.Notifiable — DECLARES_METHOD → gui.shared.utils.scheduled_notifications.Notifiable.startNotification (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications.Notifiable — DECLARES_METHOD → gui.shared.utils.scheduled_notifications.Notifiable.stopNotification (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.scheduled_notifications.PeriodicNotifier — DECLARES_METHOD → gui.shared.utils.scheduled_notifications.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications.PeriodicNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.shared.utils.scheduled_notifications.SimpleNotifier — DECLARES_METHOD → gui.shared.utils.scheduled_notifications.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.shared.utils.scheduled_notifications.TimerNotifier — DECLARES_METHOD → gui.shared.utils.scheduled_notifications.TimerNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications.TimerNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.shared.utils.scheduled_notifications._Notifier — DECLARES_METHOD → gui.shared.utils.scheduled_notifications._Notifier._Notifier__cancelNotification (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications._Notifier — DECLARES_METHOD → gui.shared.utils.scheduled_notifications._Notifier._Notifier__scheduleNextNotification (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications._Notifier — DECLARES_METHOD → gui.shared.utils.scheduled_notifications._Notifier._cancelCallback (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications._Notifier — DECLARES_METHOD → gui.shared.utils.scheduled_notifications._Notifier._getNextNotificationDelta (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications._Notifier — DECLARES_METHOD → gui.shared.utils.scheduled_notifications._Notifier._onNotification (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications._Notifier — DECLARES_METHOD → gui.shared.utils.scheduled_notifications._Notifier._registerCallback (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications._Notifier — DECLARES_METHOD → gui.shared.utils.scheduled_notifications._Notifier.clear (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications._Notifier — DECLARES_METHOD → gui.shared.utils.scheduled_notifications._Notifier.startNotification (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications._Notifier — DECLARES_METHOD → gui.shared.utils.scheduled_notifications._Notifier.stopNotification (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications._Notifier — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.scheduled_notifications — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.scheduled_notifications — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.scheduled_notifications — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.shared.utils.scheduled_notifications — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.utils.scheduled_notifications — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:51Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 31 relationships.

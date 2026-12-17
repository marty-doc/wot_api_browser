# resource_well.notification runtime API

- Module: resource_well.notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:01Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### resource_well.notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "OpenResourceWellProgressionStartWindow", 
    "OpenResourceWellProgressionWindow", 
    "ResourceWellListener", 
    "absolute_import", 
    "actions_handlers", 
    "decorators", 
    "listeners", 
    "registerNotificationsActionsHandlers", 
    "registerNotificationsListeners", 
    "registerResourceWellNotifications"
  ]
}

### resource_well.notification.OpenResourceWellProgressionStartWindow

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

### resource_well.notification.OpenResourceWellProgressionStartWindow.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.OpenResourceWellProgressionStartWindow", 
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
    "filename": "resource_well/scripts/client/resource_well/notification/actions_handlers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.OpenResourceWellProgressionStartWindow.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.OpenResourceWellProgressionStartWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/actions_handlers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.OpenResourceWellProgressionStartWindow.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.OpenResourceWellProgressionStartWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/actions_handlers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.OpenResourceWellProgressionWindow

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

### resource_well.notification.OpenResourceWellProgressionWindow.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.OpenResourceWellProgressionWindow", 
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
    "filename": "resource_well/scripts/client/resource_well/notification/actions_handlers.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.OpenResourceWellProgressionWindow.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.OpenResourceWellProgressionWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/actions_handlers.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.OpenResourceWellProgressionWindow.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.OpenResourceWellProgressionWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/actions_handlers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.ResourceWellListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ResourceWellListener__RESOURCE_WELL_MESSAGES", 
    "_ResourceWellListener__START_ENTITY_ID", 
    "_ResourceWellListener__checkPause", 
    "_ResourceWellListener__getSingleVehicleText", 
    "_ResourceWellListener__getTwoVehiclesText", 
    "_ResourceWellListener__onEventStateUpdated", 
    "_ResourceWellListener__pushEnabled", 
    "_ResourceWellListener__pushFinished", 
    "_ResourceWellListener__pushPaused", 
    "_ResourceWellListener__pushStarted", 
    "_ResourceWellListener__resourceWell", 
    "_ResourceWellListener__tryNotify", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### resource_well.notification.ResourceWellListener._ResourceWellListener__checkPause

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.ResourceWellListener._ResourceWellListener__getSingleVehicleText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.ResourceWellListener._ResourceWellListener__getTwoVehiclesText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.ResourceWellListener._ResourceWellListener__onEventStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.ResourceWellListener._ResourceWellListener__pushEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.ResourceWellListener._ResourceWellListener__pushFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.ResourceWellListener._ResourceWellListener__pushPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.ResourceWellListener._ResourceWellListener__pushStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.ResourceWellListener._ResourceWellListener__tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.ResourceWellListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.ResourceWellListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.ResourceWellListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.notification.ResourceWellListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/listeners.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.notification.registerNotificationsActionsHandlers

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

### resource_well.notification.registerNotificationsListeners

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

### resource_well.notification.registerResourceWellNotifications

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
    "filename": "resource_well/scripts/client/resource_well/notification/__init__.py", 
    "first_line": 11, 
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

- resource_well.notification.OpenResourceWellProgressionStartWindow — DECLARES_METHOD → resource_well.notification.OpenResourceWellProgressionStartWindow.doAction (Runtime class dictionary)
- resource_well.notification.OpenResourceWellProgressionStartWindow — DECLARES_METHOD → resource_well.notification.OpenResourceWellProgressionStartWindow.getActions (Runtime class dictionary)
- resource_well.notification.OpenResourceWellProgressionStartWindow — DECLARES_METHOD → resource_well.notification.OpenResourceWellProgressionStartWindow.getNotType (Runtime class dictionary)
- resource_well.notification.OpenResourceWellProgressionStartWindow — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- resource_well.notification.OpenResourceWellProgressionWindow — DECLARES_METHOD → resource_well.notification.OpenResourceWellProgressionWindow.doAction (Runtime class dictionary)
- resource_well.notification.OpenResourceWellProgressionWindow — DECLARES_METHOD → resource_well.notification.OpenResourceWellProgressionWindow.getActions (Runtime class dictionary)
- resource_well.notification.OpenResourceWellProgressionWindow — DECLARES_METHOD → resource_well.notification.OpenResourceWellProgressionWindow.getNotType (Runtime class dictionary)
- resource_well.notification.OpenResourceWellProgressionWindow — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- resource_well.notification.ResourceWellListener — DECLARES_METHOD → resource_well.notification.ResourceWellListener._ResourceWellListener__checkPause (Runtime class dictionary)
- resource_well.notification.ResourceWellListener — DECLARES_METHOD → resource_well.notification.ResourceWellListener._ResourceWellListener__getSingleVehicleText (Runtime class dictionary)
- resource_well.notification.ResourceWellListener — DECLARES_METHOD → resource_well.notification.ResourceWellListener._ResourceWellListener__getTwoVehiclesText (Runtime class dictionary)
- resource_well.notification.ResourceWellListener — DECLARES_METHOD → resource_well.notification.ResourceWellListener._ResourceWellListener__onEventStateUpdated (Runtime class dictionary)
- resource_well.notification.ResourceWellListener — DECLARES_METHOD → resource_well.notification.ResourceWellListener._ResourceWellListener__pushEnabled (Runtime class dictionary)
- resource_well.notification.ResourceWellListener — DECLARES_METHOD → resource_well.notification.ResourceWellListener._ResourceWellListener__pushFinished (Runtime class dictionary)
- resource_well.notification.ResourceWellListener — DECLARES_METHOD → resource_well.notification.ResourceWellListener._ResourceWellListener__pushPaused (Runtime class dictionary)
- resource_well.notification.ResourceWellListener — DECLARES_METHOD → resource_well.notification.ResourceWellListener._ResourceWellListener__pushStarted (Runtime class dictionary)
- resource_well.notification.ResourceWellListener — DECLARES_METHOD → resource_well.notification.ResourceWellListener._ResourceWellListener__tryNotify (Runtime class dictionary)
- resource_well.notification.ResourceWellListener — DECLARES_METHOD → resource_well.notification.ResourceWellListener.start (Runtime class dictionary)
- resource_well.notification.ResourceWellListener — DECLARES_METHOD → resource_well.notification.ResourceWellListener.stop (Runtime class dictionary)
- resource_well.notification.ResourceWellListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- resource_well.notification — IMPORTS → resource_well.notification.actions_handlers (Runtime module namespace reference)
- resource_well.notification — IMPORTS → resource_well.notification.decorators (Runtime module namespace reference)
- resource_well.notification — IMPORTS → resource_well.notification.listeners (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:01Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 23 relationships.

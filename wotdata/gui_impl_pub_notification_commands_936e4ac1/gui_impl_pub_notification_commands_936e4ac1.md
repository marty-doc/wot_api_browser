# gui.impl.pub.notification_commands runtime API

- Module: gui.impl.pub.notification_commands
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:08Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.impl.pub.notification_commands

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EventNotificationCommand", 
    "LobbyNotificationWindow", 
    "NonPersistentEventNotificationCommand", 
    "NotificationCommand", 
    "NotificationEvent", 
    "SFWindow", 
    "WindowNotificationCommand", 
    "WindowStatus", 
    "absolute_import", 
    "typing"
  ]
}

### gui.impl.pub.notification_commands.EventNotificationCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EventNotificationCommand__event", 
    "execute", 
    "fini", 
    "getEvent", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

### gui.impl.pub.notification_commands.EventNotificationCommand.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.EventNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.EventNotificationCommand.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.EventNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.EventNotificationCommand.getEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.EventNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.EventNotificationCommand.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.EventNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.EventNotificationCommand.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.EventNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.LobbyNotificationWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_LobbyNotificationWindow__appLoader", 
    "_LobbyNotificationWindow__initialParent", 
    "_getParent", 
    "load"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.impl.pub.notification_commands.LobbyNotificationWindow._getParent

- Kind: method
- Signature: (self, parent, content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.LobbyNotificationWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "parent", 
      "content"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.LobbyNotificationWindow.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.LobbyNotificationWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/lobby_window.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.NonPersistentEventNotificationCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isPersistent"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.EventNotificationCommand"
  ]
}

### gui.impl.pub.notification_commands.NotificationCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "execute", 
    "fini", 
    "getWindow", 
    "init", 
    "isPersistent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.notification_commands.NotificationCommand.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.NotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.NotificationCommand.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.NotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.NotificationCommand.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.NotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.NotificationCommand.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.NotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.NotificationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_args", 
    "_kwargs", 
    "_method", 
    "isEventSet"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.notification_commands.NotificationEvent.isEventSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.NotificationEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.SFWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_SFWindow__fireEvent", 
    "_SFWindow__guiLoader", 
    "_SFWindow__loadParams", 
    "_SFWindow__onViewDispose", 
    "_SFWindow__scope", 
    "_SFWindow__view", 
    "_finalize", 
    "args", 
    "content", 
    "getName", 
    "isParamsEqual", 
    "kwargs", 
    "load", 
    "loadParams", 
    "onContentLoaded", 
    "setContent", 
    "setViewLoaded", 
    "showingStatus", 
    "wait", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.pub.notification_commands.SFWindow._SFWindow__onViewDispose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.SFWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.SFWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.SFWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.SFWindow.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_commands.SFWindow"
}

### gui.impl.pub.notification_commands.SFWindow.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.SFWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.SFWindow.isParamsEqual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.SFWindow", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "loadParams", 
      "scope", 
      "fireEvent"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "0", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.pub.notification_commands.SFWindow.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.SFWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.SFWindow.loadParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_commands.SFWindow"
}

### gui.impl.pub.notification_commands.SFWindow.setContent

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.SFWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.SFWindow.setViewLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.SFWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/sf_window.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.SFWindow.showingStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_commands.SFWindow"
}

### gui.impl.pub.notification_commands.SFWindow.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.SFWindow", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.pub.notification_commands.SFWindow.windowStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_commands.SFWindow"
}

### gui.impl.pub.notification_commands.WindowNotificationCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_WindowNotificationCommand__window", 
    "execute", 
    "fini", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

### gui.impl.pub.notification_commands.WindowNotificationCommand.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.WindowNotificationCommand.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.WindowNotificationCommand.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.WindowNotificationCommand.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_commands.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_commands.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.pub.notification_commands.EventNotificationCommand — DECLARES_METHOD → gui.impl.pub.notification_commands.EventNotificationCommand.execute (Runtime class dictionary)
- gui.impl.pub.notification_commands.EventNotificationCommand — DECLARES_METHOD → gui.impl.pub.notification_commands.EventNotificationCommand.fini (Runtime class dictionary)
- gui.impl.pub.notification_commands.EventNotificationCommand — DECLARES_METHOD → gui.impl.pub.notification_commands.EventNotificationCommand.getEvent (Runtime class dictionary)
- gui.impl.pub.notification_commands.EventNotificationCommand — DECLARES_METHOD → gui.impl.pub.notification_commands.EventNotificationCommand.getWindow (Runtime class dictionary)
- gui.impl.pub.notification_commands.EventNotificationCommand — DECLARES_METHOD → gui.impl.pub.notification_commands.EventNotificationCommand.init (Runtime class dictionary)
- gui.impl.pub.notification_commands.EventNotificationCommand — INHERITS → gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.impl.pub.notification_commands.LobbyNotificationWindow — DECLARES_METHOD → gui.impl.pub.notification_commands.LobbyNotificationWindow._getParent (Runtime class dictionary)
- gui.impl.pub.notification_commands.LobbyNotificationWindow — DECLARES_METHOD → gui.impl.pub.notification_commands.LobbyNotificationWindow.load (Runtime class dictionary)
- gui.impl.pub.notification_commands.LobbyNotificationWindow — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.pub.notification_commands.NonPersistentEventNotificationCommand — INHERITS → gui.impl.pub.notification_commands.EventNotificationCommand (Runtime class __bases__)
- gui.impl.pub.notification_commands.NotificationCommand — DECLARES_METHOD → gui.impl.pub.notification_commands.NotificationCommand.execute (Runtime class dictionary)
- gui.impl.pub.notification_commands.NotificationCommand — DECLARES_METHOD → gui.impl.pub.notification_commands.NotificationCommand.fini (Runtime class dictionary)
- gui.impl.pub.notification_commands.NotificationCommand — DECLARES_METHOD → gui.impl.pub.notification_commands.NotificationCommand.getWindow (Runtime class dictionary)
- gui.impl.pub.notification_commands.NotificationCommand — DECLARES_METHOD → gui.impl.pub.notification_commands.NotificationCommand.init (Runtime class dictionary)
- gui.impl.pub.notification_commands.NotificationCommand — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.notification_commands.NotificationEvent — DECLARES_METHOD → gui.impl.pub.notification_commands.NotificationEvent.isEventSet (Runtime class dictionary)
- gui.impl.pub.notification_commands.NotificationEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.notification_commands.SFWindow — DECLARES_METHOD → gui.impl.pub.notification_commands.SFWindow._SFWindow__onViewDispose (Runtime class dictionary)
- gui.impl.pub.notification_commands.SFWindow — DECLARES_METHOD → gui.impl.pub.notification_commands.SFWindow._finalize (Runtime class dictionary)
- gui.impl.pub.notification_commands.SFWindow — DECLARES_METHOD → gui.impl.pub.notification_commands.SFWindow.getName (Runtime class dictionary)
- gui.impl.pub.notification_commands.SFWindow — DECLARES_METHOD → gui.impl.pub.notification_commands.SFWindow.isParamsEqual (Runtime class dictionary)
- gui.impl.pub.notification_commands.SFWindow — DECLARES_METHOD → gui.impl.pub.notification_commands.SFWindow.load (Runtime class dictionary)
- gui.impl.pub.notification_commands.SFWindow — DECLARES_METHOD → gui.impl.pub.notification_commands.SFWindow.setContent (Runtime class dictionary)
- gui.impl.pub.notification_commands.SFWindow — DECLARES_METHOD → gui.impl.pub.notification_commands.SFWindow.setViewLoaded (Runtime class dictionary)
- gui.impl.pub.notification_commands.SFWindow — DECLARES_METHOD → gui.impl.pub.notification_commands.SFWindow.wait (Runtime class dictionary)
- gui.impl.pub.notification_commands.SFWindow — DECLARES_PROPERTY → gui.impl.pub.notification_commands.SFWindow.content (Runtime property descriptor)
- gui.impl.pub.notification_commands.SFWindow — DECLARES_PROPERTY → gui.impl.pub.notification_commands.SFWindow.loadParams (Runtime property descriptor)
- gui.impl.pub.notification_commands.SFWindow — DECLARES_PROPERTY → gui.impl.pub.notification_commands.SFWindow.showingStatus (Runtime property descriptor)
- gui.impl.pub.notification_commands.SFWindow — DECLARES_PROPERTY → gui.impl.pub.notification_commands.SFWindow.windowStatus (Runtime property descriptor)
- gui.impl.pub.notification_commands.SFWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.pub.notification_commands.WindowNotificationCommand — DECLARES_METHOD → gui.impl.pub.notification_commands.WindowNotificationCommand.execute (Runtime class dictionary)
- gui.impl.pub.notification_commands.WindowNotificationCommand — DECLARES_METHOD → gui.impl.pub.notification_commands.WindowNotificationCommand.fini (Runtime class dictionary)
- gui.impl.pub.notification_commands.WindowNotificationCommand — DECLARES_METHOD → gui.impl.pub.notification_commands.WindowNotificationCommand.getWindow (Runtime class dictionary)
- gui.impl.pub.notification_commands.WindowNotificationCommand — DECLARES_METHOD → gui.impl.pub.notification_commands.WindowNotificationCommand.init (Runtime class dictionary)
- gui.impl.pub.notification_commands.WindowNotificationCommand — INHERITS → gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.impl.pub.notification_commands.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.notification_commands — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:08Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 37 relationships.

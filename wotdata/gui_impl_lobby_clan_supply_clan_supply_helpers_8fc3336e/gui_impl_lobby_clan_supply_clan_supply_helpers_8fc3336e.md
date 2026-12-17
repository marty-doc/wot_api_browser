# gui.impl.lobby.clan_supply.clan_supply_helpers runtime API

- Module: gui.impl.lobby.clan_supply.clan_supply_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:10Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.impl.lobby.clan_supply.clan_supply_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "INotificationWindowController", 
    "WindowNotificationCommand", 
    "dependency", 
    "showClanSupplyRewardWindow", 
    "showClanSupplyView", 
    "typing"
  ]
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.activeQueueLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.append

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.hasLock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.hasWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.isExecuting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.lock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.postponeActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.postponedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.releasePostponed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fireReleased"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.unlock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand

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

### gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand", 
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

### gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand", 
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

### gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand", 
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

### gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand", 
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

### gui.impl.lobby.clan_supply.clan_supply_helpers.showClanSupplyRewardWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.showClanSupplyView

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tabId"
    ], 
    "code_flags": 79, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/clan_supply_helpers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController — DECLARES_METHOD → gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.append (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController — DECLARES_METHOD → gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.clear (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController — DECLARES_METHOD → gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.hasLock (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController — DECLARES_METHOD → gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.hasWindow (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController — DECLARES_METHOD → gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController — DECLARES_METHOD → gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.isExecuting (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController — DECLARES_METHOD → gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.lock (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController — DECLARES_METHOD → gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.postponeActive (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController — DECLARES_METHOD → gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.releasePostponed (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController — DECLARES_METHOD → gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.unlock (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.postponedCount (Runtime property descriptor)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand — DECLARES_METHOD → gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.execute (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand — DECLARES_METHOD → gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.fini (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand — DECLARES_METHOD → gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.getWindow (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand — DECLARES_METHOD → gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.init (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand — INHERITS → gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.impl.lobby.clan_supply.clan_supply_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.clan_supply_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:10Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 20 relationships.

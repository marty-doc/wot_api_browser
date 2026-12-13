# gui.impl.lobby.clan_supply.clan_supply_helpers runtime API

- Module: gui.impl.lobby.clan_supply.clan_supply_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:21Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.impl.lobby.clan_supply.clan_supply_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 14, 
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
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.hasLock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.hasWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.isExecuting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.lock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.postponeActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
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
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.unlock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand"
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand"
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand"
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand"
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.showClanSupplyRewardWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.clan_supply.clan_supply_helpers.showClanSupplyView

- Kind: function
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

- 2026-12-12T22:54:47Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 20 relationships.

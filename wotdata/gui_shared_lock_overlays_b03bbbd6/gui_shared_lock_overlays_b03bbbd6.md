# gui.shared.lock_overlays runtime API

- Module: gui.shared.lock_overlays
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:28Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### gui.shared.lock_overlays

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "INotificationWindowController", 
    "absolute_import", 
    "dependency", 
    "lockNotificationManager"
  ]
}

### gui.shared.lock_overlays.INotificationWindowController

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

### gui.shared.lock_overlays.INotificationWindowController.activeQueueLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

### gui.shared.lock_overlays.INotificationWindowController.append

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

### gui.shared.lock_overlays.INotificationWindowController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

### gui.shared.lock_overlays.INotificationWindowController.hasLock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

### gui.shared.lock_overlays.INotificationWindowController.hasWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

### gui.shared.lock_overlays.INotificationWindowController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

### gui.shared.lock_overlays.INotificationWindowController.isExecuting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

### gui.shared.lock_overlays.INotificationWindowController.lock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

### gui.shared.lock_overlays.INotificationWindowController.postponeActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

### gui.shared.lock_overlays.INotificationWindowController.postponedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

### gui.shared.lock_overlays.INotificationWindowController.releasePostponed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

### gui.shared.lock_overlays.INotificationWindowController.unlock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

### gui.shared.lock_overlays.lockNotificationManager

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → gui.shared.lock_overlays.INotificationWindowController.append (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → gui.shared.lock_overlays.INotificationWindowController.clear (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → gui.shared.lock_overlays.INotificationWindowController.hasLock (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → gui.shared.lock_overlays.INotificationWindowController.hasWindow (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → gui.shared.lock_overlays.INotificationWindowController.isEnabled (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → gui.shared.lock_overlays.INotificationWindowController.isExecuting (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → gui.shared.lock_overlays.INotificationWindowController.lock (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → gui.shared.lock_overlays.INotificationWindowController.postponeActive (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → gui.shared.lock_overlays.INotificationWindowController.releasePostponed (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → gui.shared.lock_overlays.INotificationWindowController.unlock (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController — DECLARES_PROPERTY → gui.shared.lock_overlays.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- gui.shared.lock_overlays.INotificationWindowController — DECLARES_PROPERTY → gui.shared.lock_overlays.INotificationWindowController.postponedCount (Runtime property descriptor)
- gui.shared.lock_overlays.INotificationWindowController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.lock_overlays — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:28Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 14 relationships.

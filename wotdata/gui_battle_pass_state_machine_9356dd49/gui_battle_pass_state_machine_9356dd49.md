# gui.battle_pass.state_machine runtime API

- Module: gui.battle_pass.state_machine
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:00Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.battle_pass.state_machine

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "INotificationWindowController", 
    "_LOCK_SOURCE_NAME", 
    "absolute_import", 
    "delegator", 
    "dependency", 
    "lockNotificationManager", 
    "machine", 
    "state_machine_helpers", 
    "states"
  ]
}

### gui.battle_pass.state_machine.INotificationWindowController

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

### gui.battle_pass.state_machine.INotificationWindowController.activeQueueLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.INotificationWindowController"
}

### gui.battle_pass.state_machine.INotificationWindowController.append

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.INotificationWindowController", 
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

### gui.battle_pass.state_machine.INotificationWindowController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.INotificationWindowController", 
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

### gui.battle_pass.state_machine.INotificationWindowController.hasLock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.INotificationWindowController", 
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

### gui.battle_pass.state_machine.INotificationWindowController.hasWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.INotificationWindowController", 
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

### gui.battle_pass.state_machine.INotificationWindowController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.INotificationWindowController", 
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

### gui.battle_pass.state_machine.INotificationWindowController.isExecuting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.INotificationWindowController", 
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

### gui.battle_pass.state_machine.INotificationWindowController.lock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.INotificationWindowController", 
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

### gui.battle_pass.state_machine.INotificationWindowController.postponeActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.INotificationWindowController", 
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

### gui.battle_pass.state_machine.INotificationWindowController.postponedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.INotificationWindowController"
}

### gui.battle_pass.state_machine.INotificationWindowController.releasePostponed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.INotificationWindowController", 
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

### gui.battle_pass.state_machine.INotificationWindowController.unlock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.INotificationWindowController", 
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

### gui.battle_pass.state_machine._LOCK_SOURCE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.state_machine.lockNotificationManager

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_pass.state_machine.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.INotificationWindowController.append (Runtime class dictionary)
- gui.battle_pass.state_machine.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.INotificationWindowController.clear (Runtime class dictionary)
- gui.battle_pass.state_machine.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.INotificationWindowController.hasLock (Runtime class dictionary)
- gui.battle_pass.state_machine.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.INotificationWindowController.hasWindow (Runtime class dictionary)
- gui.battle_pass.state_machine.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.INotificationWindowController.isEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.INotificationWindowController.isExecuting (Runtime class dictionary)
- gui.battle_pass.state_machine.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.INotificationWindowController.lock (Runtime class dictionary)
- gui.battle_pass.state_machine.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.INotificationWindowController.postponeActive (Runtime class dictionary)
- gui.battle_pass.state_machine.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.INotificationWindowController.releasePostponed (Runtime class dictionary)
- gui.battle_pass.state_machine.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.INotificationWindowController.unlock (Runtime class dictionary)
- gui.battle_pass.state_machine.INotificationWindowController — DECLARES_PROPERTY → gui.battle_pass.state_machine.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- gui.battle_pass.state_machine.INotificationWindowController — DECLARES_PROPERTY → gui.battle_pass.state_machine.INotificationWindowController.postponedCount (Runtime property descriptor)
- gui.battle_pass.state_machine.INotificationWindowController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.state_machine — IMPORTS → gui.battle_pass.state_machine.delegator (Runtime module namespace reference)
- gui.battle_pass.state_machine — IMPORTS → gui.battle_pass.state_machine.machine (Runtime module namespace reference)
- gui.battle_pass.state_machine — IMPORTS → gui.battle_pass.state_machine.state_machine_helpers (Runtime module namespace reference)
- gui.battle_pass.state_machine — IMPORTS → gui.battle_pass.state_machine.states (Runtime module namespace reference)
- gui.battle_pass.state_machine — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:00Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 18 relationships.

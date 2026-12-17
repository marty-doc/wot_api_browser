# gui.game_control.state_tracker runtime API

- Module: gui.game_control.state_tracker
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:54Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.game_control.state_tracker

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "GameStateTracker", 
    "IGameController", 
    "IGameStateTracker", 
    "_logger", 
    "absolute_import", 
    "events", 
    "g_eventBus", 
    "logging", 
    "operator", 
    "print_function", 
    "safeForEach"
  ]
}

### gui.game_control.state_tracker.GameStateTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_invoke", 
    "addController", 
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting", 
    "removeController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameStateTracker"
  ]
}

### gui.game_control.state_tracker.GameStateTracker._invoke

- Kind: method
- Signature: (self, method, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/state_tracker.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.GameStateTracker.addController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/state_tracker.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.GameStateTracker.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/state_tracker.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.GameStateTracker.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/state_tracker.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.GameStateTracker.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/state_tracker.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.GameStateTracker.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/state_tracker.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.GameStateTracker.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/state_tracker.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.GameStateTracker.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/state_tracker.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.GameStateTracker.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/state_tracker.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.GameStateTracker.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/state_tracker.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.GameStateTracker.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/state_tracker.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.GameStateTracker.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/state_tracker.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.GameStateTracker.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/state_tracker.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.GameStateTracker.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/state_tracker.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.GameStateTracker.removeController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/state_tracker.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.IGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.state_tracker.IGameController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.IGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.IGameController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.IGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.IGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.IGameController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.IGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.IGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.IGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.IGameController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.IGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.IGameController.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.IGameController.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.IGameStateTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addController", 
    "onAccountShowGUI", 
    "removeController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.state_tracker.IGameStateTracker.addController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.IGameStateTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.IGameStateTracker.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.IGameStateTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker.IGameStateTracker.removeController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.state_tracker.IGameStateTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.state_tracker._logger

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

### gui.game_control.state_tracker.safeForEach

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
    "first_line": 65, 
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

- gui.game_control.state_tracker.GameStateTracker — DECLARES_METHOD → gui.game_control.state_tracker.GameStateTracker._invoke (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker — DECLARES_METHOD → gui.game_control.state_tracker.GameStateTracker.addController (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker — DECLARES_METHOD → gui.game_control.state_tracker.GameStateTracker.fini (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker — DECLARES_METHOD → gui.game_control.state_tracker.GameStateTracker.init (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker — DECLARES_METHOD → gui.game_control.state_tracker.GameStateTracker.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker — DECLARES_METHOD → gui.game_control.state_tracker.GameStateTracker.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker — DECLARES_METHOD → gui.game_control.state_tracker.GameStateTracker.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker — DECLARES_METHOD → gui.game_control.state_tracker.GameStateTracker.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker — DECLARES_METHOD → gui.game_control.state_tracker.GameStateTracker.onConnected (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker — DECLARES_METHOD → gui.game_control.state_tracker.GameStateTracker.onDisconnected (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker — DECLARES_METHOD → gui.game_control.state_tracker.GameStateTracker.onLobbyInited (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker — DECLARES_METHOD → gui.game_control.state_tracker.GameStateTracker.onLobbyStarted (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker — DECLARES_METHOD → gui.game_control.state_tracker.GameStateTracker.onServerReplayEntering (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker — DECLARES_METHOD → gui.game_control.state_tracker.GameStateTracker.onServerReplayExiting (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker — DECLARES_METHOD → gui.game_control.state_tracker.GameStateTracker.removeController (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker — INHERITS → skeletons.gui.game_control.IGameStateTracker (Runtime class __bases__)
- gui.game_control.state_tracker.IGameController — DECLARES_METHOD → gui.game_control.state_tracker.IGameController.fini (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController — DECLARES_METHOD → gui.game_control.state_tracker.IGameController.init (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController — DECLARES_METHOD → gui.game_control.state_tracker.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController — DECLARES_METHOD → gui.game_control.state_tracker.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController — DECLARES_METHOD → gui.game_control.state_tracker.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController — DECLARES_METHOD → gui.game_control.state_tracker.IGameController.onConnected (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController — DECLARES_METHOD → gui.game_control.state_tracker.IGameController.onDisconnected (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController — DECLARES_METHOD → gui.game_control.state_tracker.IGameController.onLobbyInited (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController — DECLARES_METHOD → gui.game_control.state_tracker.IGameController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController — DECLARES_METHOD → gui.game_control.state_tracker.IGameController.onServerReplayEntering (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController — DECLARES_METHOD → gui.game_control.state_tracker.IGameController.onServerReplayExiting (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.state_tracker.IGameStateTracker — DECLARES_METHOD → gui.game_control.state_tracker.IGameStateTracker.addController (Runtime class dictionary)
- gui.game_control.state_tracker.IGameStateTracker — DECLARES_METHOD → gui.game_control.state_tracker.IGameStateTracker.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.state_tracker.IGameStateTracker — DECLARES_METHOD → gui.game_control.state_tracker.IGameStateTracker.removeController (Runtime class dictionary)
- gui.game_control.state_tracker.IGameStateTracker — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.state_tracker — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.state_tracker — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.game_control.state_tracker — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.state_tracker — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:54Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 36 relationships.

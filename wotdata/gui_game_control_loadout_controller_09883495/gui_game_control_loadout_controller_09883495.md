# gui.game_control.loadout_controller runtime API

- Module: gui.game_control.loadout_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:37Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.game_control.loadout_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Event", 
    "EventManager", 
    "ILoadoutController", 
    "LoadoutController", 
    "absolute_import", 
    "await_callback", 
    "updateInteractor", 
    "wg_async"
  ]
}

### gui.game_control.loadout_controller.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.game_control.loadout_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.loadout_controller.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.loadout_controller.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.loadout_controller.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.loadout_controller.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.loadout_controller.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.loadout_controller.EventManager"
}

### gui.game_control.loadout_controller.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.loadout_controller.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.loadout_controller.ILoadoutController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clearInteractor", 
    "interactor", 
    "onInteractorUpdated", 
    "onResetItem", 
    "onSlotSelected", 
    "onSpecializationSelect", 
    "onUpdateFromItem", 
    "setInteractor"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.loadout_controller.ILoadoutController.clearInteractor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.loadout_controller.ILoadoutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.loadout_controller.ILoadoutController.interactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.loadout_controller.ILoadoutController"
}

### gui.game_control.loadout_controller.ILoadoutController.setInteractor

- Kind: method
- Signature: (self, interactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.loadout_controller.ILoadoutController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "interactor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.loadout_controller.LoadoutController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "clearInteractor", 
    "fini", 
    "interactor", 
    "setInteractor"
  ], 
  "bases": [
    "skeletons.gui.game_control.ILoadoutController"
  ]
}

### gui.game_control.loadout_controller.LoadoutController.clearInteractor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.loadout_controller.LoadoutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/loadout_controller.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.loadout_controller.LoadoutController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.loadout_controller.LoadoutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/loadout_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.loadout_controller.LoadoutController.interactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.loadout_controller.LoadoutController"
}

### gui.game_control.loadout_controller.LoadoutController.setInteractor

- Kind: method
- Signature: (self, interactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.loadout_controller.LoadoutController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "interactor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/loadout_controller.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.loadout_controller.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "timeout"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.loadout_controller.updateInteractor

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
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

### gui.game_control.loadout_controller.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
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

- gui.game_control.loadout_controller.EventManager — DECLARES_METHOD → gui.game_control.loadout_controller.EventManager.clear (Runtime class dictionary)
- gui.game_control.loadout_controller.EventManager — DECLARES_METHOD → gui.game_control.loadout_controller.EventManager.register (Runtime class dictionary)
- gui.game_control.loadout_controller.EventManager — DECLARES_PROPERTY → gui.game_control.loadout_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.loadout_controller.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.loadout_controller.Event — DECLARES_METHOD → gui.game_control.loadout_controller.Event.clear (Runtime class dictionary)
- gui.game_control.loadout_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.game_control.loadout_controller.ILoadoutController — DECLARES_METHOD → gui.game_control.loadout_controller.ILoadoutController.clearInteractor (Runtime class dictionary)
- gui.game_control.loadout_controller.ILoadoutController — DECLARES_METHOD → gui.game_control.loadout_controller.ILoadoutController.setInteractor (Runtime class dictionary)
- gui.game_control.loadout_controller.ILoadoutController — DECLARES_PROPERTY → gui.game_control.loadout_controller.ILoadoutController.interactor (Runtime property descriptor)
- gui.game_control.loadout_controller.ILoadoutController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.loadout_controller.LoadoutController — DECLARES_METHOD → gui.game_control.loadout_controller.LoadoutController.clearInteractor (Runtime class dictionary)
- gui.game_control.loadout_controller.LoadoutController — DECLARES_METHOD → gui.game_control.loadout_controller.LoadoutController.fini (Runtime class dictionary)
- gui.game_control.loadout_controller.LoadoutController — DECLARES_METHOD → gui.game_control.loadout_controller.LoadoutController.setInteractor (Runtime class dictionary)
- gui.game_control.loadout_controller.LoadoutController — DECLARES_PROPERTY → gui.game_control.loadout_controller.LoadoutController.interactor (Runtime property descriptor)
- gui.game_control.loadout_controller.LoadoutController — INHERITS → skeletons.gui.game_control.ILoadoutController (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:37Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 15 relationships.

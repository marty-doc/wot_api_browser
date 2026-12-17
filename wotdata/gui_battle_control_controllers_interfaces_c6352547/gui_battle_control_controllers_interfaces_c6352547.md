# gui.battle_control.controllers.interfaces runtime API

- Module: gui.battle_control.controllers.interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:21Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "IBattleController", 
    "IBattleControllersRepository"
  ]
}

### gui.battle_control.controllers.interfaces.IBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.interfaces.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.interfaces.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.interfaces.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.interfaces.IBattleControllersRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addController", 
    "create", 
    "destroy", 
    "getController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.interfaces.IBattleControllersRepository.addController

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrl"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.interfaces.IBattleControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.interfaces.IBattleControllersRepository.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleControllersRepository", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.interfaces.IBattleControllersRepository.getController

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 26, 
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

- gui.battle_control.controllers.interfaces.IBattleControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.interfaces.IBattleControllersRepository.addController (Runtime class dictionary)
- gui.battle_control.controllers.interfaces.IBattleControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.interfaces.IBattleControllersRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.interfaces.IBattleControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.interfaces.IBattleControllersRepository.destroy (Runtime class dictionary)
- gui.battle_control.controllers.interfaces.IBattleControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.interfaces.IBattleControllersRepository.getController (Runtime class dictionary)
- gui.battle_control.controllers.interfaces.IBattleControllersRepository — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.interfaces.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.interfaces.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.interfaces.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.interfaces.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.interfaces.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.interfaces.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.interfaces.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:21Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.

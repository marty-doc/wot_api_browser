# gui.battle_control.controllers.interfaces runtime API

- Module: gui.battle_control.controllers.interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:17Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 6, 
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
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleController"
}

### gui.battle_control.controllers.interfaces.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleController"
}

### gui.battle_control.controllers.interfaces.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleController"
}

### gui.battle_control.controllers.interfaces.IBattleControllersRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleControllersRepository"
}

### gui.battle_control.controllers.interfaces.IBattleControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleControllersRepository"
}

### gui.battle_control.controllers.interfaces.IBattleControllersRepository.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleControllersRepository"
}

### gui.battle_control.controllers.interfaces.IBattleControllersRepository.getController

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.interfaces.IBattleControllersRepository"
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

- 2026-12-12T22:43:08Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.

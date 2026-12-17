# vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces runtime API

- Module: vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:45Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "IMechanicState", 
    "IShellParamsSwitcherComponentParams", 
    "IShellParamsSwitcherMechanicState", 
    "absolute_import", 
    "typing"
  ]
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fromMechanicParams", 
    "shellSubtypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "params", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_interfaces.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams.shellSubtypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "baseState", 
    "isActive", 
    "isCritState", 
    "isNoAmmo", 
    "lastActiveShotTimestamp", 
    "mechanicSubtype", 
    "state", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState.baseState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState.isCritState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_interfaces.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState.isNoAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_interfaces.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState.lastActiveShotTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState.mechanicSubtype

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState.timeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_interfaces.py", 
    "first_line": 59, 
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

- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams.shellSubtypes (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState.isCritState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState.isNoAmmo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState.timeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState.baseState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState.isActive (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState.lastActiveShotTimestamp (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState.mechanicSubtype (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:45Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 15 relationships.

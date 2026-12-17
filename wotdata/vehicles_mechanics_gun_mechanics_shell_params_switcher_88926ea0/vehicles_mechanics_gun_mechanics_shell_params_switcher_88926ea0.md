# vehicles.mechanics.gun_mechanics.shell_params_switcher runtime API

- Module: vehicles.mechanics.gun_mechanics.shell_params_switcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:44Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.shell_params_switcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "DEFAULT_SHELL_PARAMS_SWITCHER_PARAMS", 
    "DEFAULT_SHELL_PARAMS_SWITCHER_STATE", 
    "IShellParamsSwitcherComponentParams", 
    "IShellParamsSwitcherMechanicState", 
    "SERVER_TICK_LENGTH", 
    "SHELL_PARAMS_SWITCHER_STATE", 
    "ShellParamsSwitcherAmmoMode", 
    "ShellParamsSwitcherAmmoState", 
    "ShellParamsSwitcherComponentParams", 
    "ShellParamsSwitcherMechanicState", 
    "ShellParamsSwitcherStatesEvents", 
    "absolute_import", 
    "activateEventsContainer", 
    "createShellParamsSwitcherStatesEvents", 
    "mechanic_events", 
    "mechanic_interfaces", 
    "mechanic_models", 
    "typing"
  ]
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.DEFAULT_SHELL_PARAMS_SWITCHER_PARAMS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_ShellParamsSwitcherComponentParams__shellSubtypes", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.DEFAULT_SHELL_PARAMS_SWITCHER_STATE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_ShellParamsSwitcherMechanicState__mask", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__isActive", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__state", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__endTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__shellCD", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__params", 
      "type": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__lastActiveShotTimestamp", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__baseState", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams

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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams.shellSubtypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState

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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.baseState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.isCritState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.isNoAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.lastActiveShotTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.mechanicSubtype

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.timeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.SHELL_PARAMS_SWITCHER_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE_STATES_ALL", 
    "CHARGED", 
    "NOT_CHARGED", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "SWITCHING_STATES", 
    "_IDX_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.SHELL_PARAMS_SWITCHER_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.SHELL_PARAMS_SWITCHER_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getActiveMode", 
    "getModifiedShells", 
    "getShellMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
  ]
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode.getActiveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_models.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode.getModifiedShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_models.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_models.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getAmmoMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_models.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams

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
    "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams"
  ]
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "params", 
      "vehIntCD"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_models.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams.shellSubtypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "baseState", 
    "fromComponentStatus", 
    "isActive", 
    "isCritState", 
    "isNoAmmo", 
    "isTransition", 
    "lastActiveShotTimestamp", 
    "mechanicSubtype", 
    "state", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.baseState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, status, publicStatus, params, shellCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "status", 
      "publicStatus", 
      "params", 
      "shellCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_models.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.isCritState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_models.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.isNoAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_models.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_models.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.lastActiveShotTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.mechanicSubtype

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.timeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_models.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createCoreIntegration"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
  ]
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherStatesEvents._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherStatesEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_events.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.activateEventsContainer

- Kind: function
- Signature: (withDebug=True, withCGF=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "withDebug", 
      "withCGF"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.createShellParamsSwitcherStatesEvents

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
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 10, 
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

- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams.shellSubtypes (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.isCritState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.isNoAmmo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.timeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.baseState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.isActive (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.lastActiveShotTimestamp (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.mechanicSubtype (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.SHELL_PARAMS_SWITCHER_STATE — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.SHELL_PARAMS_SWITCHER_STATE.toString (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode.getModifiedShells (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode — INHERITS → gui.battle_control.components_states.ammo.shells.DefaultAmmoMode (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams.shellSubtypes (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.isCritState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.isNoAmmo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.timeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.baseState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.isActive (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.lastActiveShotTimestamp (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.mechanicSubtype (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherStatesEvents — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.shell_params_switcher — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.shell_params_switcher — IMPORTS → typing (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.shell_params_switcher — IMPORTS → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.shell_params_switcher — IMPORTS → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.shell_params_switcher — IMPORTS → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:44Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 41 relationships.

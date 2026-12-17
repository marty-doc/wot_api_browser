# vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models runtime API

- Module: vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:45Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ActiveAmmoMode", 
    "BigWorld", 
    "DefaultAmmoMode", 
    "DefaultComponentAmmoState", 
    "IShellParamsSwitcherComponentParams", 
    "IShellParamsSwitcherMechanicState", 
    "ReprInjector", 
    "SHELL_PARAMS_SWITCHER_MASK", 
    "SHELL_PARAMS_SWITCHER_STATE", 
    "ShellMode", 
    "ShellParamsSwitcherAmmoMode", 
    "ShellParamsSwitcherAmmoState", 
    "ShellParamsSwitcherComponentParams", 
    "ShellParamsSwitcherMechanicState", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "typing", 
    "vehicles"
  ]
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ActiveAmmoMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_SHELLS", 
    "MODIFIED_SHELLS", 
    "NOT_DEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode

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
    "gui.battle_control.components_states.ammo.interfaces.IAmmoMode"
  ]
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode.getActiveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/shells.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode.getModifiedShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/shells.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/shells.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "canChangeVehicleSetting", 
    "canShootValidation", 
    "getAmmoMode", 
    "getShellReloadTimes", 
    "getShootPossibility", 
    "getShotsAmount", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
  ]
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currShell", 
      "shellChangeTime", 
      "shells"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentShells"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams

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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams.shellSubtypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState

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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.baseState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.isCritState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.isNoAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.lastActiveShotTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.mechanicSubtype

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.timeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.SHELL_PARAMS_SWITCHER_MASK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MODULE_CRIT", 
    "NONE", 
    "NO_AMMO"
  ], 
  "bases": []
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.SHELL_PARAMS_SWITCHER_STATE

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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.SHELL_PARAMS_SWITCHER_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.SHELL_PARAMS_SWITCHER_STATE", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BUSTLE_FEED", 
    "LOW_CHARGE_SHOT", 
    "NOT_DEFINED", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode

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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode.getActiveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode.getModifiedShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoState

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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoState", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams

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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams.shellSubtypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState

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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.baseState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, status, publicStatus, params, shellCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.isCritState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.isNoAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.lastActiveShotTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.mechanicSubtype

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.timeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState", 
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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ActiveAmmoMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode.getModifiedShells (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode — INHERITS → gui.battle_control.components_states.ammo.interfaces.IAmmoMode (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState — INHERITS → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams.shellSubtypes (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.isCritState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.isNoAmmo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.timeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.baseState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.isActive (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.lastActiveShotTimestamp (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.mechanicSubtype (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.SHELL_PARAMS_SWITCHER_STATE — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.SHELL_PARAMS_SWITCHER_STATE.toString (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellMode — INHERITS → enum.Enum (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode.getModifiedShells (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode — INHERITS → gui.battle_control.components_states.ammo.shells.DefaultAmmoMode (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams.shellSubtypes (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.isCritState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.isNoAmmo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.timeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.baseState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.isActive (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.lastActiveShotTimestamp (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.mechanicSubtype (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models — IMPORTS → items.vehicles (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:45Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 55 relationships.

# vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models runtime API

- Module: vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:42Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AmmoShootPossibility", 
    "BigWorld", 
    "CANT_SHOOT_ERROR", 
    "DefaultAmmoMode", 
    "DefaultComponentAmmoState", 
    "IMechanicState", 
    "LowChargeShotAmmoMode", 
    "LowChargeShotAmmoState", 
    "LowChargeShotMechanicState", 
    "LowChargeShotReloadingState", 
    "ReprInjector", 
    "ShellMode", 
    "absolute_import", 
    "typing"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.AmmoShootPossibility

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALLOWED", 
    "DENIED", 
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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.CANT_SHOOT_ERROR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CHARGE_SHOT_BLOCKING", 
    "EMPTY_AUTO_CLIP", 
    "EMPTY_CLIP", 
    "GUN_OVERHEATED", 
    "LOW_CHARGE_SHOT_BLOCKING", 
    "NO_AMMO", 
    "RELOADING", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode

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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode.getActiveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode", 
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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode.getModifiedShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode", 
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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode", 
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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState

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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState", 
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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState", 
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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState", 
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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState", 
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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState", 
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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState", 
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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState", 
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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState", 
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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.IMechanicState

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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.IMechanicState", 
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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getShellMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/private/mechanic_models.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "canShootValidation", 
    "getAmmoMode", 
    "getShootPossibility"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/private/mechanic_models.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/private/mechanic_models.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentShells"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/private/mechanic_models.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "calculateTimeLeft", 
    "duration", 
    "fromComponentStatus", 
    "isTransition"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState.calculateTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/private/mechanic_models.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, status, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/private/mechanic_models.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/private/mechanic_models.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotReloadingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALMOST_FINISHED", 
    "EMPTY", 
    "FULL_CHARGE", 
    "INITIAL_RELOAD", 
    "LOW_CHARGE", 
    "NONE", 
    "QUICK_RELOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector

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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector", 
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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector", 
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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ShellMode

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.AmmoShootPossibility — INHERITS → enum.IntEnum (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.CANT_SHOOT_ERROR — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode.getModifiedShells (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode — INHERITS → gui.battle_control.components_states.ammo.interfaces.IAmmoMode (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState — INHERITS → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.IMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.IMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoMode — INHERITS → gui.battle_control.components_states.ammo.shells.DefaultAmmoMode (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState.getShootPossibility (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState.calculateTimeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState.duration (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotReloadingState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ShellMode — INHERITS → enum.Enum (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:42Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 36 relationships.

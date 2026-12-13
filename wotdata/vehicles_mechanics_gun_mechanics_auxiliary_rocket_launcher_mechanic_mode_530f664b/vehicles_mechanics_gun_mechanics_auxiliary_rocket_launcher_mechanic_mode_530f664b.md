# vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models runtime API

- Module: vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:41Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ActiveAmmoMode", 
    "AuxiliaryRocketLauncherAmmoMode", 
    "AuxiliaryRocketLauncherAmmoState", 
    "AuxiliaryRocketLauncherState", 
    "BigWorld", 
    "DefaultAmmoMode", 
    "DefaultComponentAmmoState", 
    "IMechanicState", 
    "SECONDARY_GUN_STATE", 
    "ShellMode", 
    "absolute_import", 
    "division", 
    "namedtuple", 
    "typing"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.ActiveAmmoMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherAmmoMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActiveMode", 
    "getShellMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherAmmoMode.getActiveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherAmmoMode"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherAmmoMode"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getAmmoMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherAmmoState"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "isTransition", 
    "isValidForAimingMode", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState.isValidForAimingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultAmmoMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getActiveMode", 
    "getModifiedShells", 
    "getShellMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.interfaces.IAmmoMode"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultAmmoMode.getActiveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultAmmoMode"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultAmmoMode.getModifiedShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultAmmoMode"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultAmmoMode"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.IMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.IMechanicState"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.SECONDARY_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "DISABLED", 
    "IDLE", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.SECONDARY_GUN_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.SECONDARY_GUN_STATE"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.ShellMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.namedtuple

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

- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.ActiveAmmoMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherAmmoMode — INHERITS → gui.battle_control.components_states.ammo.shells.DefaultAmmoMode (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState.isValidForAimingMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState.progress (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState — INHERITS → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultAmmoMode.getModifiedShells (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultAmmoMode — INHERITS → gui.battle_control.components_states.ammo.interfaces.IAmmoMode (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.DefaultComponentAmmoState — INHERITS → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.IMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.IMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.SECONDARY_GUN_STATE — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.SECONDARY_GUN_STATE.toString (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.ShellMode — INHERITS → enum.Enum (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:41Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 31 relationships.

# vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models runtime API

- Module: vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:39Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "DefaultAmmoMode", 
    "DefaultComponentAmmoState", 
    "ShellCalibrationAmmoMode", 
    "ShellCalibrationAmmoState", 
    "ShellMode", 
    "absolute_import", 
    "division"
  ]
}

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode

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

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode.getActiveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode"
}

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode.getModifiedShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode"
}

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode"
}

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState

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

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getShellMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
  ]
}

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoMode"
}

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoState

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

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoState"
}

### vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellMode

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode.getModifiedShells (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultAmmoMode — INHERITS → gui.battle_control.components_states.ammo.interfaces.IAmmoMode (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.DefaultComponentAmmoState — INHERITS → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoMode — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoMode — INHERITS → gui.battle_control.components_states.ammo.shells.DefaultAmmoMode (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellCalibrationAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.shell_calibration.mechanic_models.ShellMode — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:39Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 18 relationships.

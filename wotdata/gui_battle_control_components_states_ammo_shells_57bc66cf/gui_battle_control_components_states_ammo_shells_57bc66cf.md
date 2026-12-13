# gui.battle_control.components_states.ammo.shells runtime API

- Module: gui.battle_control.components_states.ammo.shells
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:01Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.battle_control.components_states.ammo.shells

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ActiveAmmoMode", 
    "DefaultAmmoMode", 
    "IAmmoMode", 
    "ShellMode", 
    "absolute_import", 
    "typing"
  ]
}

### gui.battle_control.components_states.ammo.shells.ActiveAmmoMode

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

### gui.battle_control.components_states.ammo.shells.DefaultAmmoMode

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

### gui.battle_control.components_states.ammo.shells.DefaultAmmoMode.getActiveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
}

### gui.battle_control.components_states.ammo.shells.DefaultAmmoMode.getModifiedShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
}

### gui.battle_control.components_states.ammo.shells.DefaultAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
}

### gui.battle_control.components_states.ammo.shells.IAmmoMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getActiveMode", 
    "getModifiedShells", 
    "getShellMode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.components_states.ammo.shells.IAmmoMode.getActiveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.shells.IAmmoMode"
}

### gui.battle_control.components_states.ammo.shells.IAmmoMode.getModifiedShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.shells.IAmmoMode"
}

### gui.battle_control.components_states.ammo.shells.IAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.shells.IAmmoMode"
}

### gui.battle_control.components_states.ammo.shells.ShellMode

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

- gui.battle_control.components_states.ammo.shells.ActiveAmmoMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_control.components_states.ammo.shells.DefaultAmmoMode — DECLARES_METHOD → gui.battle_control.components_states.ammo.shells.DefaultAmmoMode.getActiveMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.shells.DefaultAmmoMode — DECLARES_METHOD → gui.battle_control.components_states.ammo.shells.DefaultAmmoMode.getModifiedShells (Runtime class dictionary)
- gui.battle_control.components_states.ammo.shells.DefaultAmmoMode — DECLARES_METHOD → gui.battle_control.components_states.ammo.shells.DefaultAmmoMode.getShellMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.shells.DefaultAmmoMode — INHERITS → gui.battle_control.components_states.ammo.interfaces.IAmmoMode (Runtime class __bases__)
- gui.battle_control.components_states.ammo.shells.IAmmoMode — DECLARES_METHOD → gui.battle_control.components_states.ammo.shells.IAmmoMode.getActiveMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.shells.IAmmoMode — DECLARES_METHOD → gui.battle_control.components_states.ammo.shells.IAmmoMode.getModifiedShells (Runtime class dictionary)
- gui.battle_control.components_states.ammo.shells.IAmmoMode — DECLARES_METHOD → gui.battle_control.components_states.ammo.shells.IAmmoMode.getShellMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.shells.IAmmoMode — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.shells.ShellMode — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.components_states.ammo.shells — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:01Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.

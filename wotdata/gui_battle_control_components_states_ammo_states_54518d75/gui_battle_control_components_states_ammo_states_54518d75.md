# gui.battle_control.components_states.ammo.states runtime API

- Module: gui.battle_control.components_states.ammo.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:01Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.battle_control.components_states.ammo.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AmmoShootPossibility", 
    "CANT_SHOOT_ERROR", 
    "DefaultComponentAmmoState", 
    "IComponentAmmoState", 
    "absolute_import", 
    "typing"
  ]
}

### gui.battle_control.components_states.ammo.states.AmmoShootPossibility

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### gui.battle_control.components_states.ammo.states.CANT_SHOOT_ERROR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState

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

### gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
}

### gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
}

### gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
}

### gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
}

### gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
}

### gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
}

### gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
}

### gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
}

### gui.battle_control.components_states.ammo.states.IComponentAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
    "__builtin__.object"
  ]
}

### gui.battle_control.components_states.ammo.states.IComponentAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.states.IComponentAmmoState"
}

### gui.battle_control.components_states.ammo.states.IComponentAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.states.IComponentAmmoState"
}

### gui.battle_control.components_states.ammo.states.IComponentAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.states.IComponentAmmoState"
}

### gui.battle_control.components_states.ammo.states.IComponentAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.states.IComponentAmmoState"
}

### gui.battle_control.components_states.ammo.states.IComponentAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.states.IComponentAmmoState"
}

### gui.battle_control.components_states.ammo.states.IComponentAmmoState.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.states.IComponentAmmoState"
}

### gui.battle_control.components_states.ammo.states.IComponentAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.states.IComponentAmmoState"
}

### gui.battle_control.components_states.ammo.states.IComponentAmmoState.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.components_states.ammo.states.IComponentAmmoState"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.components_states.ammo.states.AmmoShootPossibility — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.battle_control.components_states.ammo.states.CANT_SHOOT_ERROR — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState — INHERITS → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- gui.battle_control.components_states.ammo.states.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.states.IComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.states.IComponentAmmoState.canShootValidation (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.states.IComponentAmmoState.getAmmoMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.states.IComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.states.IComponentAmmoState.getShootPossibility (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.states.IComponentAmmoState.getShotsAmount (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.states.IComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.IComponentAmmoState — DECLARES_METHOD → gui.battle_control.components_states.ammo.states.IComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.IComponentAmmoState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:01Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 21 relationships.

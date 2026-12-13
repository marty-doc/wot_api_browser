# AvatarInputHandler.commands.mechanic_controls runtime API

- Module: AvatarInputHandler.commands.mechanic_controls
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:35Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### AvatarInputHandler.commands.mechanic_controls

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "VEHICLE_MECHANIC_CONTROLS", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "auto_shoot_gun_control", 
    "createAutoShootGunControl", 
    "createMechanicControls", 
    "createNitroActivationControl", 
    "createSightPointerActivationControl", 
    "createSimpleActivationControl", 
    "createStanceDanceControl", 
    "getVehicleDescrMechanics", 
    "nitro_control", 
    "sight_pointer_control", 
    "simple_activation_control", 
    "stance_dance_control", 
    "typing"
  ]
}

### AvatarInputHandler.commands.mechanic_controls.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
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

### AvatarInputHandler.commands.mechanic_controls.createAutoShootGunControl

- Kind: function
- Signature: (*_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.commands.mechanic_controls.createMechanicControls

- Kind: function
- Signature: (vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.commands.mechanic_controls.createNitroActivationControl

- Kind: function
- Signature: (mechanic, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.commands.mechanic_controls.createSightPointerActivationControl

- Kind: function
- Signature: (mechanic, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.commands.mechanic_controls.createSimpleActivationControl

- Kind: function
- Signature: (mechanic, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.commands.mechanic_controls.createStanceDanceControl

- Kind: function
- Signature: (mechanic, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.commands.mechanic_controls.getVehicleDescrMechanics

- Kind: function
- Signature: (vehicleDescriptor)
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

- AvatarInputHandler.commands.mechanic_controls.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls — IMPORTS → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control (Runtime module namespace reference)
- AvatarInputHandler.commands.mechanic_controls — IMPORTS → AvatarInputHandler.commands.mechanic_controls.nitro_control (Runtime module namespace reference)
- AvatarInputHandler.commands.mechanic_controls — IMPORTS → AvatarInputHandler.commands.mechanic_controls.sight_pointer_control (Runtime module namespace reference)
- AvatarInputHandler.commands.mechanic_controls — IMPORTS → AvatarInputHandler.commands.mechanic_controls.simple_activation_control (Runtime module namespace reference)
- AvatarInputHandler.commands.mechanic_controls — IMPORTS → AvatarInputHandler.commands.mechanic_controls.stance_dance_control (Runtime module namespace reference)
- AvatarInputHandler.commands.mechanic_controls — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:35Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 7 relationships.

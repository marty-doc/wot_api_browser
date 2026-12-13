# AvatarInputHandler.commands.mechanic_controls.simple_activation_control runtime API

- Module: AvatarInputHandler.commands.mechanic_controls.simple_activation_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:18Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### AvatarInputHandler.commands.mechanic_controls.simple_activation_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CommandMapping", 
    "InputHandlerCommand", 
    "SimpleActivationControl", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createSimpleActivationControl", 
    "getPlayerVehicleMechanicComponent", 
    "typing"
  ]
}

### AvatarInputHandler.commands.mechanic_controls.simple_activation_control.InputHandlerCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### AvatarInputHandler.commands.mechanic_controls.simple_activation_control.InputHandlerCommand.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.simple_activation_control.InputHandlerCommand"
}

### AvatarInputHandler.commands.mechanic_controls.simple_activation_control.SimpleActivationControl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_VEHICLE_MECHANIC_KEYS", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.commands.mechanic_controls.simple_activation_control.SimpleActivationControl.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.simple_activation_control.SimpleActivationControl"
}

### AvatarInputHandler.commands.mechanic_controls.simple_activation_control.VehicleMechanicKeys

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

### AvatarInputHandler.commands.mechanic_controls.simple_activation_control.createSimpleActivationControl

- Kind: function
- Signature: (mechanic, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.commands.mechanic_controls.simple_activation_control.getPlayerVehicleMechanicComponent

- Kind: function
- Signature: (mechanicKey)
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

- AvatarInputHandler.commands.mechanic_controls.simple_activation_control.InputHandlerCommand — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.simple_activation_control.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.simple_activation_control.InputHandlerCommand — INHERITS → components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.simple_activation_control.SimpleActivationControl — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.simple_activation_control.SimpleActivationControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.simple_activation_control.SimpleActivationControl — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.simple_activation_control.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.simple_activation_control — IMPORTS → CommandMapping (Runtime module namespace reference)
- AvatarInputHandler.commands.mechanic_controls.simple_activation_control — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:36Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.

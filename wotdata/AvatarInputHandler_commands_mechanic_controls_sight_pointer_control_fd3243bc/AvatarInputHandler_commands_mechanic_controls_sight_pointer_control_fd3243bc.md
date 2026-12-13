# AvatarInputHandler.commands.mechanic_controls.sight_pointer_control runtime API

- Module: AvatarInputHandler.commands.mechanic_controls.sight_pointer_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:36Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### AvatarInputHandler.commands.mechanic_controls.sight_pointer_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CommandMapping", 
    "InputHandlerCommand", 
    "SightPointerActivationControl", 
    "absolute_import", 
    "createSightPointerActivationControl", 
    "getPlayerVehicleMechanicComponent", 
    "typing"
  ]
}

### AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.InputHandlerCommand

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

### AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.InputHandlerCommand.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.InputHandlerCommand"
}

### AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.SightPointerActivationControl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.SightPointerActivationControl.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.SightPointerActivationControl"
}

### AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.createSightPointerActivationControl

- Kind: function
- Signature: (mechanic, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.getPlayerVehicleMechanicComponent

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

- AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.InputHandlerCommand — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.InputHandlerCommand — INHERITS → components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.SightPointerActivationControl — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.SightPointerActivationControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.sight_pointer_control.SightPointerActivationControl — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.sight_pointer_control — IMPORTS → CommandMapping (Runtime module namespace reference)
- AvatarInputHandler.commands.mechanic_controls.sight_pointer_control — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:36Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.

# AvatarInputHandler.commands.input_handler_command runtime API

- Module: AvatarInputHandler.commands.input_handler_command
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:18Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### AvatarInputHandler.commands.input_handler_command

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Component", 
    "InputHandlerCommand", 
    "absolute_import", 
    "typing"
  ]
}

### AvatarInputHandler.commands.input_handler_command.Component

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.commands.input_handler_command.Component.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.input_handler_command.Component"
}

### AvatarInputHandler.commands.input_handler_command.Component.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.input_handler_command.Component"
}

### AvatarInputHandler.commands.input_handler_command.Component.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.input_handler_command.Component"
}

### AvatarInputHandler.commands.input_handler_command.InputHandlerCommand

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

### AvatarInputHandler.commands.input_handler_command.InputHandlerCommand.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarInputHandler.commands.input_handler_command.Component — DECLARES_METHOD → AvatarInputHandler.commands.input_handler_command.Component.activate (Runtime class dictionary)
- AvatarInputHandler.commands.input_handler_command.Component — DECLARES_METHOD → AvatarInputHandler.commands.input_handler_command.Component.deactivate (Runtime class dictionary)
- AvatarInputHandler.commands.input_handler_command.Component — DECLARES_METHOD → AvatarInputHandler.commands.input_handler_command.Component.destroy (Runtime class dictionary)
- AvatarInputHandler.commands.input_handler_command.Component — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.commands.input_handler_command.InputHandlerCommand — DECLARES_METHOD → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.input_handler_command.InputHandlerCommand — INHERITS → components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.input_handler_command — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:35Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 7 relationships.

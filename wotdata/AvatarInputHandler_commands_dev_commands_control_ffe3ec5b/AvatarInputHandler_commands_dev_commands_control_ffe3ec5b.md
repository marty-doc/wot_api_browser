# AvatarInputHandler.commands.dev_commands_control runtime API

- Module: AvatarInputHandler.commands.dev_commands_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:35Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### AvatarInputHandler.commands.dev_commands_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "DevCommandsControl", 
    "HAS_DEV_RESOURCES", 
    "IS_DEVELOPMENT", 
    "InputHandlerCommand", 
    "Keys", 
    "absolute_import", 
    "createDevCommandsControl"
  ]
}

### AvatarInputHandler.commands.dev_commands_control.DevCommandsControl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.commands.dev_commands_control.DevCommandsControl.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.dev_commands_control.DevCommandsControl"
}

### AvatarInputHandler.commands.dev_commands_control.HAS_DEV_RESOURCES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### AvatarInputHandler.commands.dev_commands_control.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### AvatarInputHandler.commands.dev_commands_control.InputHandlerCommand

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

### AvatarInputHandler.commands.dev_commands_control.InputHandlerCommand.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.dev_commands_control.InputHandlerCommand"
}

### AvatarInputHandler.commands.dev_commands_control.createDevCommandsControl

- Kind: function
- Signature: ()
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

- AvatarInputHandler.commands.dev_commands_control.DevCommandsControl — DECLARES_METHOD → AvatarInputHandler.commands.dev_commands_control.DevCommandsControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.dev_commands_control.DevCommandsControl — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.commands.dev_commands_control.InputHandlerCommand — DECLARES_METHOD → AvatarInputHandler.commands.dev_commands_control.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.dev_commands_control.InputHandlerCommand — INHERITS → components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.dev_commands_control — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.commands.dev_commands_control — IMPORTS → Keys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:35Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 6 relationships.

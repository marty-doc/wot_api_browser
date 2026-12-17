# AvatarInputHandler.commands.dev_commands_control runtime API

- Module: AvatarInputHandler.commands.dev_commands_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:54Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### AvatarInputHandler.commands.dev_commands_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 1, 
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
  "owner_class": "AvatarInputHandler.commands.dev_commands_control.DevCommandsControl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/commands/dev_commands_control.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 1, 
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
  "owner_class": "AvatarInputHandler.commands.dev_commands_control.InputHandlerCommand", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/commands/input_handler_command.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.dev_commands_control.createDevCommandsControl

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/commands/dev_commands_control.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T11:47:54Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 6 relationships.

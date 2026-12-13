# AvatarInputHandler.commands.prebattle_setups_control runtime API

- Module: AvatarInputHandler.commands.prebattle_setups_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:36Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### AvatarInputHandler.commands.prebattle_setups_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CommandMapping", 
    "InputHandlerCommand", 
    "PrebattleSetupsControl", 
    "_SETUP_CMDS", 
    "absolute_import", 
    "event_dispatcher"
  ]
}

### AvatarInputHandler.commands.prebattle_setups_control.InputHandlerCommand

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

### AvatarInputHandler.commands.prebattle_setups_control.InputHandlerCommand.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.prebattle_setups_control.InputHandlerCommand"
}

### AvatarInputHandler.commands.prebattle_setups_control.PrebattleSetupsControl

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

### AvatarInputHandler.commands.prebattle_setups_control.PrebattleSetupsControl.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.prebattle_setups_control.PrebattleSetupsControl"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarInputHandler.commands.prebattle_setups_control.InputHandlerCommand — DECLARES_METHOD → AvatarInputHandler.commands.prebattle_setups_control.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.prebattle_setups_control.InputHandlerCommand — INHERITS → components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.prebattle_setups_control.PrebattleSetupsControl — DECLARES_METHOD → AvatarInputHandler.commands.prebattle_setups_control.PrebattleSetupsControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.prebattle_setups_control.PrebattleSetupsControl — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.commands.prebattle_setups_control — IMPORTS → CommandMapping (Runtime module namespace reference)
- AvatarInputHandler.commands.prebattle_setups_control — IMPORTS → gui.battle_control.event_dispatcher (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:36Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 6 relationships.

# one_time_gift.gui.state_machine runtime API

- Module: one_time_gift.gui.state_machine
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:09:21Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### one_time_gift.gui.state_machine

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "OTGEvent", 
    "OneTimeGiftStateMachine", 
    "absolute_import", 
    "machine", 
    "state_helpers", 
    "states"
  ]
}

### one_time_gift.gui.state_machine.OTGEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CONFIRM", 
    "ENTRY_POINT_CLICK", 
    "ERROR", 
    "INFO_CLICK", 
    "INTRO_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.state_machine.OneTimeGiftStateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Node__counter", 
    "configure"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine"
  ]
}

### one_time_gift.gui.state_machine.OneTimeGiftStateMachine.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.OneTimeGiftStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/state_machine/machine.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- one_time_gift.gui.state_machine.OTGEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.state_machine.OneTimeGiftStateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.OneTimeGiftStateMachine.configure (Runtime class dictionary)
- one_time_gift.gui.state_machine.OneTimeGiftStateMachine — INHERITS → frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- one_time_gift.gui.state_machine — IMPORTS → one_time_gift.gui.state_machine.machine (Runtime module namespace reference)
- one_time_gift.gui.state_machine — IMPORTS → one_time_gift.gui.state_machine.state_helpers (Runtime module namespace reference)
- one_time_gift.gui.state_machine — IMPORTS → one_time_gift.gui.state_machine.states (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:09:21Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 6 relationships.

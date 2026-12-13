# frameworks_common.state_machine.exceptions runtime API

- Module: frameworks_common.state_machine.exceptions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:33Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### frameworks_common.state_machine.exceptions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "NodeError", 
    "SoftException", 
    "StateError", 
    "StateMachineError", 
    "TransitionError", 
    "absolute_import"
  ]
}

### frameworks_common.state_machine.exceptions.NodeError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### frameworks_common.state_machine.exceptions.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### frameworks_common.state_machine.exceptions.StateError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### frameworks_common.state_machine.exceptions.StateMachineError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### frameworks_common.state_machine.exceptions.TransitionError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frameworks_common.state_machine.exceptions.NodeError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- frameworks_common.state_machine.exceptions.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- frameworks_common.state_machine.exceptions.StateError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- frameworks_common.state_machine.exceptions.StateMachineError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- frameworks_common.state_machine.exceptions.TransitionError — INHERITS → soft_exception.SoftException (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:33Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.

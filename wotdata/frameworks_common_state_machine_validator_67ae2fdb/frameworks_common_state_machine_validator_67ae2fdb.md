# frameworks_common.state_machine.validator runtime API

- Module: frameworks_common.state_machine.validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:59Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### frameworks_common.state_machine.validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "StateMachineError", 
    "_states", 
    "_validateInitialState", 
    "_validateState", 
    "_validateTransition", 
    "absolute_import", 
    "typing", 
    "validate", 
    "visitor"
  ]
}

### frameworks_common.state_machine.validator.StateMachineError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### frameworks_common.state_machine.validator._validateInitialState

- Kind: function
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/validator.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.validator._validateState

- Kind: function
- Signature: (state, machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "state", 
      "machine"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/validator.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.validator._validateTransition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "transition", 
      "upper"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/validator.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.validator.validate

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "machine"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/validator.py", 
    "first_line": 62, 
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

- frameworks_common.state_machine.validator.StateMachineError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- frameworks_common.state_machine.validator — IMPORTS → frameworks_common.state_machine.states (Runtime module namespace reference)
- frameworks_common.state_machine.validator — IMPORTS → frameworks_common.state_machine.visitor (Runtime module namespace reference)
- frameworks_common.state_machine.validator — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:59Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 4 relationships.

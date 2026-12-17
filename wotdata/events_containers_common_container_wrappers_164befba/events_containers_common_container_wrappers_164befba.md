# events_containers.common.container_wrappers runtime API

- Module: events_containers.common.container_wrappers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:34Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### events_containers.common.container_wrappers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "IS_DEVELOPMENT", 
    "absolute_import", 
    "activateEventsContainer", 
    "wraps"
  ]
}

### events_containers.common.container_wrappers.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### events_containers.common.container_wrappers.activateEventsContainer

- Kind: function
- Signature: (withDebug=True, withCGF=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "withDebug", 
      "withCGF"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.common.container_wrappers.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "wrapped", 
      "assigned", 
      "updated"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 39, 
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

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:34Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 0 relationships.

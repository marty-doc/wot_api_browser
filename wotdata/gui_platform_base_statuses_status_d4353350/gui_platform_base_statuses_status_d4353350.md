# gui.platform.base.statuses.status runtime API

- Module: gui.platform.base.statuses.status
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:21Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.platform.base.statuses.status

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Status", 
    "StatusTypes", 
    "typing"
  ]
}

### gui.platform.base.statuses.status.Status

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_data", 
    "_type", 
    "data", 
    "isUndefined", 
    "type", 
    "typeIs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.base.statuses.status.Status.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.status.Status"
}

### gui.platform.base.statuses.status.Status.isUndefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.status.Status"
}

### gui.platform.base.statuses.status.Status.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.status.Status"
}

### gui.platform.base.statuses.status.Status.typeIs

- Kind: method
- Signature: (self, statusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.base.statuses.status.Status", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "statusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/base/statuses/status.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.base.statuses.status.StatusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ADDED", 
    "ADD_NEEDED", 
    "CONFIRMATION_SENT", 
    "CONFIRMED", 
    "PROCESSING", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.base.statuses.status.StatusTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.platform.base.statuses.status.Status — DECLARES_METHOD → gui.platform.base.statuses.status.Status.typeIs (Runtime class dictionary)
- gui.platform.base.statuses.status.Status — DECLARES_PROPERTY → gui.platform.base.statuses.status.Status.data (Runtime property descriptor)
- gui.platform.base.statuses.status.Status — DECLARES_PROPERTY → gui.platform.base.statuses.status.Status.isUndefined (Runtime property descriptor)
- gui.platform.base.statuses.status.Status — DECLARES_PROPERTY → gui.platform.base.statuses.status.Status.type (Runtime property descriptor)
- gui.platform.base.statuses.status.Status — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.base.statuses.status — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:21Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 7 relationships.

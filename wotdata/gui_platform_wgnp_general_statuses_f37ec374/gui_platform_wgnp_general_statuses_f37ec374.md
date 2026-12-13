# gui.platform.wgnp.general.statuses runtime API

- Module: gui.platform.wgnp.general.statuses
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:41Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.platform.wgnp.general.statuses

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Codes", 
    "GeneralAccountCountryStatus", 
    "Status", 
    "StatusTypes", 
    "createAccountCountryStatusFromResponse", 
    "typing"
  ]
}

### gui.platform.wgnp.general.statuses.Codes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AUTHORIZATION_ERROR", 
    "HTTP_REQUEST_ERROR", 
    "POW_NOT_SOLVED", 
    "REQUEST_CANCELED", 
    "REQUEST_DESTROYED", 
    "REQUEST_TIMEOUT", 
    "SERVICE_DISABLED", 
    "SERVICE_NOT_STARTED", 
    "SUCCESS", 
    "UNEXPECTED_ERROR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.platform.wgnp.general.statuses.GeneralAccountCountryStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "country"
  ], 
  "bases": [
    "gui.platform.base.statuses.status.Status"
  ]
}

### gui.platform.wgnp.general.statuses.GeneralAccountCountryStatus.country

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.general.statuses.GeneralAccountCountryStatus"
}

### gui.platform.wgnp.general.statuses.Status

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### gui.platform.wgnp.general.statuses.Status.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.general.statuses.Status"
}

### gui.platform.wgnp.general.statuses.Status.isUndefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.general.statuses.Status"
}

### gui.platform.wgnp.general.statuses.Status.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.general.statuses.Status"
}

### gui.platform.wgnp.general.statuses.Status.typeIs

- Kind: method
- Signature: (self, statusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.general.statuses.Status"
}

### gui.platform.wgnp.general.statuses.StatusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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

### gui.platform.wgnp.general.statuses.createAccountCountryStatusFromResponse

- Kind: function
- Signature: (response)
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

- gui.platform.wgnp.general.statuses.Codes — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.platform.wgnp.general.statuses.GeneralAccountCountryStatus — DECLARES_PROPERTY → gui.platform.wgnp.general.statuses.GeneralAccountCountryStatus.country (Runtime property descriptor)
- gui.platform.wgnp.general.statuses.GeneralAccountCountryStatus — INHERITS → gui.platform.base.statuses.status.Status (Runtime class __bases__)
- gui.platform.wgnp.general.statuses.StatusTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.platform.wgnp.general.statuses.Status — DECLARES_METHOD → gui.platform.wgnp.general.statuses.Status.typeIs (Runtime class dictionary)
- gui.platform.wgnp.general.statuses.Status — DECLARES_PROPERTY → gui.platform.wgnp.general.statuses.Status.data (Runtime property descriptor)
- gui.platform.wgnp.general.statuses.Status — DECLARES_PROPERTY → gui.platform.wgnp.general.statuses.Status.isUndefined (Runtime property descriptor)
- gui.platform.wgnp.general.statuses.Status — DECLARES_PROPERTY → gui.platform.wgnp.general.statuses.Status.type (Runtime property descriptor)
- gui.platform.wgnp.general.statuses.Status — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.wgnp.general.statuses — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:41Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.

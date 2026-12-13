# gui.platform.wgnp.steam_account.statuses runtime API

- Module: gui.platform.wgnp.steam_account.statuses
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:41Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.platform.wgnp.steam_account.statuses

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Codes", 
    "Status", 
    "StatusTypes", 
    "SteamAccEmailStatus", 
    "createEmailStatusFromResponse", 
    "typing"
  ]
}

### gui.platform.wgnp.steam_account.statuses.Codes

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

### gui.platform.wgnp.steam_account.statuses.Status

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

### gui.platform.wgnp.steam_account.statuses.Status.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.statuses.Status"
}

### gui.platform.wgnp.steam_account.statuses.Status.isUndefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.statuses.Status"
}

### gui.platform.wgnp.steam_account.statuses.Status.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.statuses.Status"
}

### gui.platform.wgnp.steam_account.statuses.Status.typeIs

- Kind: method
- Signature: (self, statusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.wgnp.steam_account.statuses.Status"
}

### gui.platform.wgnp.steam_account.statuses.StatusTypes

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

### gui.platform.wgnp.steam_account.statuses.SteamAccEmailStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "email"
  ], 
  "bases": [
    "gui.platform.base.statuses.status.Status"
  ]
}

### gui.platform.wgnp.steam_account.statuses.SteamAccEmailStatus.email

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.wgnp.steam_account.statuses.SteamAccEmailStatus"
}

### gui.platform.wgnp.steam_account.statuses.createEmailStatusFromResponse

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

- gui.platform.wgnp.steam_account.statuses.Codes — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.platform.wgnp.steam_account.statuses.StatusTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.platform.wgnp.steam_account.statuses.Status — DECLARES_METHOD → gui.platform.wgnp.steam_account.statuses.Status.typeIs (Runtime class dictionary)
- gui.platform.wgnp.steam_account.statuses.Status — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.statuses.Status.data (Runtime property descriptor)
- gui.platform.wgnp.steam_account.statuses.Status — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.statuses.Status.isUndefined (Runtime property descriptor)
- gui.platform.wgnp.steam_account.statuses.Status — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.statuses.Status.type (Runtime property descriptor)
- gui.platform.wgnp.steam_account.statuses.Status — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.wgnp.steam_account.statuses.SteamAccEmailStatus — DECLARES_PROPERTY → gui.platform.wgnp.steam_account.statuses.SteamAccEmailStatus.email (Runtime property descriptor)
- gui.platform.wgnp.steam_account.statuses.SteamAccEmailStatus — INHERITS → gui.platform.base.statuses.status.Status (Runtime class __bases__)
- gui.platform.wgnp.steam_account.statuses — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:41Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.

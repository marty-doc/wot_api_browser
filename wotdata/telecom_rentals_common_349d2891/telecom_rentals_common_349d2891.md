# telecom_rentals_common runtime API

- Module: telecom_rentals_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:53Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### telecom_rentals_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "IntEnum", 
    "PARTNERSHIP_BLOCKED_TOKEN_NAME", 
    "PARTNERSHIP_TOKEN_NAME", 
    "PartnershipState", 
    "RENT_TOKEN_NAME", 
    "ROSTER_EXPIRATION_TOKEN_NAME", 
    "TELECOM_RENTALS_CONFIG", 
    "TELECOM_RENTALS_RENT_KEY", 
    "absolute_import"
  ]
}

### telecom_rentals_common.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### telecom_rentals_common.PARTNERSHIP_BLOCKED_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### telecom_rentals_common.PARTNERSHIP_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### telecom_rentals_common.PartnershipState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ACTIVE_PARTNERSHIP", 
    "BLOCKED_PARTNERSHIP", 
    "NO_PARTNERSHIP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### telecom_rentals_common.RENT_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### telecom_rentals_common.ROSTER_EXPIRATION_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### telecom_rentals_common.TELECOM_RENTALS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### telecom_rentals_common.TELECOM_RENTALS_RENT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- telecom_rentals_common.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- telecom_rentals_common.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- telecom_rentals_common.PartnershipState — INHERITS → enum.IntEnum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:53Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 3 relationships.

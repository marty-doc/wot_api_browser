# uilogging.core.core_constants runtime API

- Module: uilogging.core.core_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:55Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### uilogging.core.core_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AUTH_TOKEN_REQUEST_TIMEOUT", 
    "DEFAULT_COMPRESSION_LEVEL", 
    "ENSURE_SESSION_TICK", 
    "Enum", 
    "FINAL_FLUSH_TIMEOUT", 
    "HTTP_DEFAULT_TIMEOUT", 
    "HTTP_OK_STATUS", 
    "HTTP_SESSION_EXPIRED", 
    "HttpHeaders", 
    "LOGS_FORCE_SEND_PERIOD", 
    "LOGS_MAX_COUNT_PER_SEND", 
    "LOGS_MAX_QUEUE_SIZE", 
    "LOGS_SEND_PERIOD", 
    "LOG_RECORD_MAX_PROPERTIES_COUNT", 
    "MAX_SESSION_GET_RETRIES", 
    "MIN_SESSION_LIFE_TIME", 
    "REQUEST_SESSION_TIMEOUT", 
    "REQUEST_TIMEOUT", 
    "RETRY_REQUEST_SESSION_DELAY", 
    "absolute_import"
  ]
}

### uilogging.core.core_constants.AUTH_TOKEN_REQUEST_TIMEOUT

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.float"
}

### uilogging.core.core_constants.DEFAULT_COMPRESSION_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### uilogging.core.core_constants.ENSURE_SESSION_TICK

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.float"
}

### uilogging.core.core_constants.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.core.core_constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.core_constants.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.core_constants.FINAL_FLUSH_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### uilogging.core.core_constants.HTTP_DEFAULT_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### uilogging.core.core_constants.HTTP_OK_STATUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### uilogging.core.core_constants.HTTP_SESSION_EXPIRED

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### uilogging.core.core_constants.HttpHeaders

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AUTH_TOKEN", 
    "CONTENT_TYPE", 
    "USER_ID", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.core.core_constants.LOGS_FORCE_SEND_PERIOD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### uilogging.core.core_constants.LOGS_MAX_COUNT_PER_SEND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### uilogging.core.core_constants.LOGS_MAX_QUEUE_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### uilogging.core.core_constants.LOGS_SEND_PERIOD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### uilogging.core.core_constants.LOG_RECORD_MAX_PROPERTIES_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### uilogging.core.core_constants.MAX_SESSION_GET_RETRIES

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### uilogging.core.core_constants.MIN_SESSION_LIFE_TIME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.float"
}

### uilogging.core.core_constants.REQUEST_SESSION_TIMEOUT

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.float"
}

### uilogging.core.core_constants.REQUEST_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### uilogging.core.core_constants.RETRY_REQUEST_SESSION_DELAY

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- uilogging.core.core_constants.Enum — DECLARES_METHOD → uilogging.core.core_constants.Enum._convert (Runtime class dictionary)
- uilogging.core.core_constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.core.core_constants.HttpHeaders — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.core.core_constants.HttpHeaders — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:55Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 4 relationships.

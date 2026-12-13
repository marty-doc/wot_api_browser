# gui.shared.utils.requesters.TokenResponse runtime API

- Module: gui.shared.utils.requesters.TokenResponse
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:48Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.TokenResponse

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BigWorld", 
    "TOKEN_EXPIRED_TIME", 
    "TokenResponse", 
    "absolute_import"
  ]
}

### gui.shared.utils.requesters.TokenResponse.TOKEN_EXPIRED_TIME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### gui.shared.utils.requesters.TokenResponse.TokenResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_databaseID", 
    "_error", 
    "_receivedAt", 
    "_token", 
    "clear", 
    "getDatabaseID", 
    "getError", 
    "getToken", 
    "hasError", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.TokenResponse.TokenResponse.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenResponse.TokenResponse"
}

### gui.shared.utils.requesters.TokenResponse.TokenResponse.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenResponse.TokenResponse"
}

### gui.shared.utils.requesters.TokenResponse.TokenResponse.getError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenResponse.TokenResponse"
}

### gui.shared.utils.requesters.TokenResponse.TokenResponse.getToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenResponse.TokenResponse"
}

### gui.shared.utils.requesters.TokenResponse.TokenResponse.hasError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenResponse.TokenResponse"
}

### gui.shared.utils.requesters.TokenResponse.TokenResponse.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenResponse.TokenResponse"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.requesters.TokenResponse.TokenResponse — DECLARES_METHOD → gui.shared.utils.requesters.TokenResponse.TokenResponse.clear (Runtime class dictionary)
- gui.shared.utils.requesters.TokenResponse.TokenResponse — DECLARES_METHOD → gui.shared.utils.requesters.TokenResponse.TokenResponse.getDatabaseID (Runtime class dictionary)
- gui.shared.utils.requesters.TokenResponse.TokenResponse — DECLARES_METHOD → gui.shared.utils.requesters.TokenResponse.TokenResponse.getError (Runtime class dictionary)
- gui.shared.utils.requesters.TokenResponse.TokenResponse — DECLARES_METHOD → gui.shared.utils.requesters.TokenResponse.TokenResponse.getToken (Runtime class dictionary)
- gui.shared.utils.requesters.TokenResponse.TokenResponse — DECLARES_METHOD → gui.shared.utils.requesters.TokenResponse.TokenResponse.hasError (Runtime class dictionary)
- gui.shared.utils.requesters.TokenResponse.TokenResponse — DECLARES_METHOD → gui.shared.utils.requesters.TokenResponse.TokenResponse.isValid (Runtime class dictionary)
- gui.shared.utils.requesters.TokenResponse.TokenResponse — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.TokenResponse — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:48Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.

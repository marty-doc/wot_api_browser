# avatar_helpers runtime API

- Module: avatar_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:47Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### avatar_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AvatarSyncData", 
    "BigWorld", 
    "VehicleTelemetry", 
    "absolute_import", 
    "getAvatarDatabaseID", 
    "getAvatarSessionID"
  ]
}

### avatar_helpers.getAvatarDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_helpers/__init__.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_helpers.getAvatarSessionID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_helpers/__init__.py", 
    "first_line": 26, 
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

- avatar_helpers — IMPORTS → BigWorld (Runtime module namespace reference)
- avatar_helpers — IMPORTS → avatar_helpers.AvatarSyncData (Runtime module namespace reference)
- avatar_helpers — IMPORTS → shared_utils.avatar_helpers.VehicleTelemetry (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:47Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.

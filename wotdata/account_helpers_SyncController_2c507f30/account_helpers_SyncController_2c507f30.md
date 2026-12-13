# account_helpers.SyncController runtime API

- Module: account_helpers.SyncController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:47Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### account_helpers.SyncController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AccountCommands", 
    "BigWorld", 
    "LOG_CODEPOINT_WARNING", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "SyncController", 
    "absolute_import", 
    "partial", 
    "pickle", 
    "zlib"
  ]
}

### account_helpers.SyncController.LOG_CODEPOINT_WARNING

- Kind: function
- Signature: (*kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.SyncController.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.SyncController.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.SyncController.SyncController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SyncController__STREAM_ERRORS_LIMIT", 
    "_SyncController__onSyncResponse", 
    "_SyncController__onSyncStreamComplete", 
    "destroy", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.SyncController.SyncController._SyncController__onSyncResponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.SyncController.SyncController"
}

### account_helpers.SyncController.SyncController._SyncController__onSyncStreamComplete

- Kind: method
- Signature: (self, syncID, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.SyncController.SyncController"
}

### account_helpers.SyncController.SyncController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.SyncController.SyncController"
}

### account_helpers.SyncController.SyncController.request

- Kind: method
- Signature: (self, syncID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.SyncController.SyncController"
}

### account_helpers.SyncController.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- account_helpers.SyncController.SyncController — DECLARES_METHOD → account_helpers.SyncController.SyncController._SyncController__onSyncResponse (Runtime class dictionary)
- account_helpers.SyncController.SyncController — DECLARES_METHOD → account_helpers.SyncController.SyncController._SyncController__onSyncStreamComplete (Runtime class dictionary)
- account_helpers.SyncController.SyncController — DECLARES_METHOD → account_helpers.SyncController.SyncController.destroy (Runtime class dictionary)
- account_helpers.SyncController.SyncController — DECLARES_METHOD → account_helpers.SyncController.SyncController.request (Runtime class dictionary)
- account_helpers.SyncController.SyncController — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.SyncController.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.SyncController — IMPORTS → AccountCommands (Runtime module namespace reference)
- account_helpers.SyncController — IMPORTS → BigWorld (Runtime module namespace reference)
- account_helpers.SyncController — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- account_helpers.SyncController — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:09Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 10 relationships.

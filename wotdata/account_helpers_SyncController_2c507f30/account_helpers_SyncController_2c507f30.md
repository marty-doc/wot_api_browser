# account_helpers.SyncController runtime API

- Module: account_helpers.SyncController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:29Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### account_helpers.SyncController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### account_helpers.SyncController.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.SyncController.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.SyncController.SyncController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "account_helpers.SyncController.SyncController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "syncID", 
      "requestID", 
      "resultID", 
      "errorStr", 
      "ext"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/SyncController.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.SyncController.SyncController._SyncController__onSyncStreamComplete

- Kind: method
- Signature: (self, syncID, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.SyncController.SyncController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncID", 
      "isSuccess", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/SyncController.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.SyncController.SyncController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.SyncController.SyncController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/SyncController.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.SyncController.SyncController.request

- Kind: method
- Signature: (self, syncID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.SyncController.SyncController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/SyncController.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.SyncController.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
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

- 2026-12-17T11:46:29Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 10 relationships.

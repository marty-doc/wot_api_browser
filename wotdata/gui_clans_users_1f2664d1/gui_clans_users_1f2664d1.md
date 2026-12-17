# gui.clans.users runtime API

- Module: gui.clans.users
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:47Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.clans.users

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AccountClanRatingsCtx", 
    "UserCache", 
    "adisp_async", 
    "adisp_process", 
    "weakref"
  ]
}

### gui.clans.users.AccountClanRatingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.AccountsInfoBaseCtx"
  ]
}

### gui.clans.users.AccountClanRatingsCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.users.AccountClanRatingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.users.AccountClanRatingsCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.users.AccountClanRatingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.users.AccountClanRatingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.users.AccountClanRatingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.users.UserCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "requestUsers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.clans.users.UserCache.requestUsers

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.users.UserCache", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.clans.users.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.clans.users.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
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

- gui.clans.users.AccountClanRatingsCtx — DECLARES_METHOD → gui.clans.users.AccountClanRatingsCtx.getDataObj (Runtime class dictionary)
- gui.clans.users.AccountClanRatingsCtx — DECLARES_METHOD → gui.clans.users.AccountClanRatingsCtx.getDefDataObj (Runtime class dictionary)
- gui.clans.users.AccountClanRatingsCtx — DECLARES_METHOD → gui.clans.users.AccountClanRatingsCtx.getRequestType (Runtime class dictionary)
- gui.clans.users.AccountClanRatingsCtx — INHERITS → gui.wgcg.base.contexts.AccountsInfoBaseCtx (Runtime class __bases__)
- gui.clans.users.UserCache — DECLARES_METHOD → gui.clans.users.UserCache.requestUsers (Runtime class dictionary)
- gui.clans.users.UserCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.users — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:47Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 7 relationships.

# gui.clans.users runtime API

- Module: gui.clans.users
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:44:52Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.clans.users

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "attribute_count": 7, 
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
  "owner_class": "gui.clans.users.AccountClanRatingsCtx"
}

### gui.clans.users.AccountClanRatingsCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.users.AccountClanRatingsCtx"
}

### gui.clans.users.AccountClanRatingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.users.AccountClanRatingsCtx"
}

### gui.clans.users.UserCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.clans.users.UserCache"
}

### gui.clans.users.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.clans.users.adisp_process

- Kind: function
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

- gui.clans.users.AccountClanRatingsCtx — DECLARES_METHOD → gui.clans.users.AccountClanRatingsCtx.getDataObj (Runtime class dictionary)
- gui.clans.users.AccountClanRatingsCtx — DECLARES_METHOD → gui.clans.users.AccountClanRatingsCtx.getDefDataObj (Runtime class dictionary)
- gui.clans.users.AccountClanRatingsCtx — DECLARES_METHOD → gui.clans.users.AccountClanRatingsCtx.getRequestType (Runtime class dictionary)
- gui.clans.users.AccountClanRatingsCtx — INHERITS → gui.wgcg.base.contexts.AccountsInfoBaseCtx (Runtime class __bases__)
- gui.clans.users.UserCache — DECLARES_METHOD → gui.clans.users.UserCache.requestUsers (Runtime class dictionary)
- gui.clans.users.UserCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.clans.users — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:52Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 7 relationships.

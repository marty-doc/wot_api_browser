# gui.battle_results.emblems runtime API

- Module: gui.battle_results.emblems
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:10Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.battle_results.emblems

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ClanEmblemFetcher", 
    "EMBLEM_TYPE", 
    "EmblemFetcher", 
    "adisp_process", 
    "createFetcher", 
    "g_clanCache"
  ]
}

### gui.battle_results.emblems.ClanEmblemFetcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "fetch"
  ], 
  "bases": [
    "gui.battle_results.emblems.EmblemFetcher"
  ]
}

### gui.battle_results.emblems.ClanEmblemFetcher.fetch

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.emblems.ClanEmblemFetcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_results.emblems.EMBLEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "CLAN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.emblems.EmblemFetcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_formationDBID", 
    "_url", 
    "fetch", 
    "getURL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.emblems.EmblemFetcher.fetch

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.emblems.EmblemFetcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/emblems.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.emblems.EmblemFetcher.getURL

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.emblems.EmblemFetcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/emblems.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.emblems.adisp_process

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

### gui.battle_results.emblems.createFetcher

- Kind: function
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/emblems.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.emblems.g_clanCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.emblems.ClanEmblemFetcher — DECLARES_METHOD → gui.battle_results.emblems.ClanEmblemFetcher.fetch (Runtime class dictionary)
- gui.battle_results.emblems.ClanEmblemFetcher — INHERITS → gui.battle_results.emblems.EmblemFetcher (Runtime class __bases__)
- gui.battle_results.emblems.EMBLEM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.emblems.EmblemFetcher — DECLARES_METHOD → gui.battle_results.emblems.EmblemFetcher.fetch (Runtime class dictionary)
- gui.battle_results.emblems.EmblemFetcher — DECLARES_METHOD → gui.battle_results.emblems.EmblemFetcher.getURL (Runtime class dictionary)
- gui.battle_results.emblems.EmblemFetcher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.emblems — EXPOSES_RUNTIME_INSTANCE → gui.clans.clan_cache._ClanCache (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:10Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 7 relationships.

# BattleRoyaleTournament runtime API

- Module: BattleRoyaleTournament
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:49Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### BattleRoyaleTournament

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BattleRoyaleTourmanentToken", 
    "CMD_BATTLE_ROYALE_TRN_JOIN", 
    "CMD_BATTLE_ROYALE_TRN_LEAVE", 
    "CMD_BATTLE_ROYALE_TRN_NOT_READY", 
    "CMD_BATTLE_ROYALE_TRN_READY", 
    "CMD_BATTLE_ROYALE_TRN_START_BATTLE", 
    "CMD_DEV_BATTLE_ROYALE_TRN_ADD_TOKEN", 
    "CMD_DEV_BATTLE_ROYALE_TRN_REM_TOKEN", 
    "LOG_CURRENT_EXCEPTION", 
    "MAX_PLAYERS_IN_SQUAD", 
    "RESULT", 
    "RESULT_NAMES", 
    "ROLE", 
    "TYPE", 
    "absolute_import", 
    "datetime", 
    "participantsHash", 
    "viewitems"
  ]
}

### BattleRoyaleTournament.BattleRoyaleTourmanentToken

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isCommander", 
    "isObserver", 
    "isSolo", 
    "participantShortDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BattleRoyaleTournament.BattleRoyaleTourmanentToken.isCommander

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleRoyaleTournament.BattleRoyaleTourmanentToken"
}

### BattleRoyaleTournament.BattleRoyaleTourmanentToken.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleRoyaleTournament.BattleRoyaleTourmanentToken"
}

### BattleRoyaleTournament.BattleRoyaleTourmanentToken.isSolo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleRoyaleTournament.BattleRoyaleTourmanentToken"
}

### BattleRoyaleTournament.BattleRoyaleTourmanentToken.participantShortDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleRoyaleTournament.BattleRoyaleTourmanentToken"
}

### BattleRoyaleTournament.CMD_BATTLE_ROYALE_TRN_JOIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### BattleRoyaleTournament.CMD_BATTLE_ROYALE_TRN_LEAVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### BattleRoyaleTournament.CMD_BATTLE_ROYALE_TRN_NOT_READY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### BattleRoyaleTournament.CMD_BATTLE_ROYALE_TRN_READY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### BattleRoyaleTournament.CMD_BATTLE_ROYALE_TRN_START_BATTLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### BattleRoyaleTournament.CMD_DEV_BATTLE_ROYALE_TRN_ADD_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### BattleRoyaleTournament.CMD_DEV_BATTLE_ROYALE_TRN_REM_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### BattleRoyaleTournament.LOG_CURRENT_EXCEPTION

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

### BattleRoyaleTournament.MAX_PLAYERS_IN_SQUAD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### BattleRoyaleTournament.RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ACCOUNT_LOCKED", 
    "ALWAYS_JOINED", 
    "DIFFERENT_ROSTER", 
    "INVALID_TOKEN", 
    "NEVER_JOINED", 
    "NO_PLACES", 
    "OK", 
    "SOME_ERROR", 
    "WRONG_PERIPHERY", 
    "WRONG_ROLE", 
    "WRONG_VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BattleRoyaleTournament.ROLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "OBSERVER", 
    "PLAYER", 
    "PLAYER_COMMANDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BattleRoyaleTournament.TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ANY", 
    "SOLO", 
    "SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BattleRoyaleTournament.participantsHash

- Kind: function
- Signature: (dbIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dbIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/BattleRoyaleTournament.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BattleRoyaleTournament.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- BattleRoyaleTournament.BattleRoyaleTourmanentToken — DECLARES_PROPERTY → BattleRoyaleTournament.BattleRoyaleTourmanentToken.isCommander (Runtime property descriptor)
- BattleRoyaleTournament.BattleRoyaleTourmanentToken — DECLARES_PROPERTY → BattleRoyaleTournament.BattleRoyaleTourmanentToken.isObserver (Runtime property descriptor)
- BattleRoyaleTournament.BattleRoyaleTourmanentToken — DECLARES_PROPERTY → BattleRoyaleTournament.BattleRoyaleTourmanentToken.isSolo (Runtime property descriptor)
- BattleRoyaleTournament.BattleRoyaleTourmanentToken — DECLARES_PROPERTY → BattleRoyaleTournament.BattleRoyaleTourmanentToken.participantShortDescr (Runtime property descriptor)
- BattleRoyaleTournament.BattleRoyaleTourmanentToken — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleRoyaleTournament.RESULT — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleRoyaleTournament.ROLE — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleRoyaleTournament.TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleRoyaleTournament — IMPORTS → datetime (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:49Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 9 relationships.

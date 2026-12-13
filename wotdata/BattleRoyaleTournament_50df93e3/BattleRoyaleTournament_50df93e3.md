# BattleRoyaleTournament runtime API

- Module: BattleRoyaleTournament
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:17Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### BattleRoyaleTournament

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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
  "attribute_count": 10, 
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
  "callable": true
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
  "attribute_count": 15, 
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
  "attribute_count": 7, 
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
  "attribute_count": 7, 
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
  "callable": true
}

### BattleRoyaleTournament.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- 2026-12-12T22:38:17Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 9 relationships.

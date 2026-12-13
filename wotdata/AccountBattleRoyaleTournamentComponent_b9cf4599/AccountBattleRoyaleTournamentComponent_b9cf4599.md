# AccountBattleRoyaleTournamentComponent runtime API

- Module: AccountBattleRoyaleTournamentComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:10Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### AccountBattleRoyaleTournamentComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountBattleRoyaleTournamentComponent", 
    "BattleRoyaleTournament", 
    "BigWorld", 
    "IBattleRoyaleTournamentController", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

### AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_AccountBattleRoyaleTournamentComponent__battleRoyaleTournamentController", 
    "setParticipants", 
    "setTournamentToken", 
    "tournamentForceStart", 
    "tournamentJoin", 
    "tournamentLeave", 
    "tournamentNotReady", 
    "tournamentReady"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

### AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.setParticipants

- Kind: method
- Signature: (self, participants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent"
}

### AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.setTournamentToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent"
}

### AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.tournamentForceStart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent"
}

### AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.tournamentJoin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent"
}

### AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.tournamentLeave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent"
}

### AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.tournamentNotReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent"
}

### AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.tournamentReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent"
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "getParticipants", 
    "getSelectedToken", 
    "getTokens", 
    "isAvailable", 
    "isSelected", 
    "join", 
    "leave", 
    "leaveBattleRoyaleTournament", 
    "leaveCurrentAndJoinToAnotherTournament", 
    "notReady", 
    "onSelectBattleRoyaleTournament", 
    "onUpdatedParticipants", 
    "ready", 
    "resetReady", 
    "selectBattleRoyaleTournament", 
    "updateParticipants"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.getParticipants

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController"
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.getSelectedToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController"
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController"
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController"
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.isSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController"
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.join

- Kind: method
- Signature: (self, tokenStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController"
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController"
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController"
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Kind: method
- Signature: (self, tournamentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController"
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.notReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController"
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.ready

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController"
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.resetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController"
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.selectBattleRoyaleTournament

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController"
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.updateParticipants

- Kind: method
- Signature: (self, participants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController"
}

### AccountBattleRoyaleTournamentComponent._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.setParticipants (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.setTournamentToken (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.tournamentForceStart (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.tournamentJoin (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.tournamentLeave (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.tournamentNotReady (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.tournamentReady (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)
- AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.join (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.leave (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.notReady (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.ready (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController — DECLARES_METHOD → AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- AccountBattleRoyaleTournamentComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AccountBattleRoyaleTournamentComponent — IMPORTS → BattleRoyaleTournament (Runtime module namespace reference)
- AccountBattleRoyaleTournamentComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- AccountBattleRoyaleTournamentComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AccountBattleRoyaleTournamentComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:10Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 28 relationships.

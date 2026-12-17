# AccountBattleRoyaleTournamentComponent runtime API

- Module: AccountBattleRoyaleTournamentComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:31Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### AccountBattleRoyaleTournamentComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 8, 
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
  "owner_class": "AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "participants"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/AccountBattleRoyaleTournamentComponent.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.setTournamentToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/AccountBattleRoyaleTournamentComponent.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.tournamentForceStart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mapID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/AccountBattleRoyaleTournamentComponent.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.tournamentJoin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tournamentID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/AccountBattleRoyaleTournamentComponent.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.tournamentLeave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/AccountBattleRoyaleTournamentComponent.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.tournamentNotReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tournamentID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/AccountBattleRoyaleTournamentComponent.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent.tournamentReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.AccountBattleRoyaleTournamentComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "tournamentID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/AccountBattleRoyaleTournamentComponent.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.getSelectedToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.isSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.join

- Kind: method
- Signature: (self, tokenStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isChangingToBattleRoyaleHangar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Kind: method
- Signature: (self, tournamentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.notReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.ready

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.resetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.selectBattleRoyaleTournament

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController.updateParticipants

- Kind: method
- Signature: (self, participants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AccountBattleRoyaleTournamentComponent.IBattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "participants"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T11:46:31Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 28 relationships.

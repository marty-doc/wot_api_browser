# battle_royale.gui.prb_control.entities.tournament.legacy.entity runtime API

- Module: battle_royale.gui.prb_control.entities.tournament.legacy.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:08Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### battle_royale.gui.prb_control.entities.tournament.legacy.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BattleRoyaleTournamentEntryPoint", 
    "FUNCTIONAL_FLAG", 
    "IBattleRoyaleTournamentController", 
    "LegacyEntryPoint", 
    "absolute_import", 
    "dependency", 
    "prb_getters", 
    "prb_seqs"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.BattleRoyaleTournamentEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BattleRoyaleTournamentEntryPoint__battleRoyaleTournamentController", 
    "join"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.BattleRoyaleTournamentEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.BattleRoyaleTournamentEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/legacy/entity.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController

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

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.getParticipants

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.getSelectedToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.isSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.join

- Kind: method
- Signature: (self, tokenStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Kind: method
- Signature: (self, tournamentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.notReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.ready

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.resetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.selectBattleRoyaleTournament

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.updateParticipants

- Kind: method
- Signature: (self, participants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "create", 
    "join", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 271, 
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

- battle_royale.gui.prb_control.entities.tournament.legacy.entity.BattleRoyaleTournamentEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.legacy.entity.BattleRoyaleTournamentEntryPoint.join (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.BattleRoyaleTournamentEntryPoint — INHERITS → gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.join (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.leave (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.notReady (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.ready (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint.create (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint.join (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint.select (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity — IMPORTS → gui.prb_control.items.prb_seqs (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:08Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 25 relationships.

# battle_royale.gui.game_control.battle_royale_tournament_controller runtime API

- Module: battle_royale.gui.game_control.battle_royale_tournament_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:11Z
- Symbols: 110
- Resources: 0

## Runtime symbols

### battle_royale.gui.game_control.battle_royale_tournament_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountCommands", 
    "BattleRoyaleTourmanentToken", 
    "BattleRoyaleTournamentController", 
    "BigWorld", 
    "Counter", 
    "Event", 
    "IBattleRoyaleTournamentController", 
    "IItemsCache", 
    "ILobbyContext", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PrbAction", 
    "R", 
    "SystemMessages", 
    "_INVITE_START_ID", 
    "_R_BR_TOURNAMENT_TYPE", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "calendar", 
    "dependency", 
    "g_eventDispatcher", 
    "g_playerEvents", 
    "g_prbLoader", 
    "listitems", 
    "logging", 
    "prb_seqs"
  ]
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken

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

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken.isCommander

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken"
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken"
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken.isSolo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken"
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken.participantShortDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken"
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_BattleRoyaleTournamentController__clear", 
    "_BattleRoyaleTournamentController__clearInternalData", 
    "_BattleRoyaleTournamentController__doSelectRandomPrb", 
    "_BattleRoyaleTournamentController__itemsCache", 
    "_BattleRoyaleTournamentController__joinResult", 
    "_BattleRoyaleTournamentController__leaveResult", 
    "_BattleRoyaleTournamentController__lobbyContext", 
    "_BattleRoyaleTournamentController__notReadyResult", 
    "_BattleRoyaleTournamentController__onClientUpdated", 
    "_BattleRoyaleTournamentController__onCollectPrebattleInvites", 
    "_BattleRoyaleTournamentController__onPrebattleAutoInvitesChanged", 
    "_BattleRoyaleTournamentController__pushErrorSystemMessage", 
    "_BattleRoyaleTournamentController__readyResult", 
    "_BattleRoyaleTournamentController__selectRandom", 
    "_BattleRoyaleTournamentController__tournamentComponent", 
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
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "ready", 
    "resetReady", 
    "selectBattleRoyaleTournament", 
    "updateParticipants"
  ], 
  "bases": [
    "skeletons.gui.game_control.IBattleRoyaleTournamentController"
  ]
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__clearInternalData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__doSelectRandomPrb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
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

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__joinResult

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "resultID", 
      "errorStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__leaveResult

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "resultID", 
      "errorStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__notReadyResult

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "resultID", 
      "errorStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__onCollectPrebattleInvites

- Kind: method
- Signature: (self, autoInvites)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "autoInvites"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__onPrebattleAutoInvitesChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__pushErrorSystemMessage

- Kind: method
- Signature: (self, stringCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stringCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__readyResult

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "resultID", 
      "errorStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__selectRandom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__tournamentComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.getParticipants

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.getSelectedToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.isSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.join

- Kind: method
- Signature: (self, tokenStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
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
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Kind: method
- Signature: (self, tournamentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.notReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.ready

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.resetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.selectBattleRoyaleTournament

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.updateParticipants

- Kind: method
- Signature: (self, participants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "participants"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.Counter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "copy", 
    "elements", 
    "fromkeys", 
    "most_common", 
    "subtract", 
    "update"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.Counter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.elements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.Counter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.Counter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "v"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.most_common

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.Counter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "n"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.subtract

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.Counter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.Counter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController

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

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.getParticipants

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.getSelectedToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.isSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.join

- Kind: method
- Signature: (self, tokenStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Kind: method
- Signature: (self, tournamentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.notReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.ready

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.resetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.selectBattleRoyaleTournament

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.updateParticipants

- Kind: method
- Signature: (self, participants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache"
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache"
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache"
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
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
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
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
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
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
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.game_control.battle_royale_tournament_controller._INVITE_START_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_royale.gui.game_control.battle_royale_tournament_controller._logger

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

### battle_royale.gui.game_control.battle_royale_tournament_controller.adisp_process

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

### battle_royale.gui.game_control.battle_royale_tournament_controller.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### battle_royale.gui.game_control.battle_royale_tournament_controller.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 721, 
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

- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken.isCommander (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken.isObserver (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken.isSolo (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken.participantShortDescr (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__clear (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__clearInternalData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__doSelectRandomPrb (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__joinResult (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__leaveResult (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__notReadyResult (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__onClientUpdated (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__onCollectPrebattleInvites (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__onPrebattleAutoInvitesChanged (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__pushErrorSystemMessage (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__readyResult (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__selectRandom (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.join (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.leave (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.notReady (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.onAvatarBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.onDisconnected (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.onLobbyInited (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.ready (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__tournamentComponent (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController — INHERITS → skeletons.gui.game_control.IBattleRoyaleTournamentController (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_tournament_controller.Counter — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.copy (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.Counter — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.elements (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.Counter — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.fromkeys (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.Counter — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.most_common (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.Counter — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.subtract (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.Counter — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.update (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.Counter — INHERITS → __builtin__.dict (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.join (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.leave (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.notReady (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.ready (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.fini (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.init (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.update (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.items (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.clear (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.update (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_METHOD → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — DECLARES_PROPERTY → battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_tournament_controller.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_tournament_controller.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_tournament_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.game_control.battle_royale_tournament_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- battle_royale.gui.game_control.battle_royale_tournament_controller — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- battle_royale.gui.game_control.battle_royale_tournament_controller — IMPORTS → AccountCommands (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_tournament_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_tournament_controller — IMPORTS → Event (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_tournament_controller — IMPORTS → calendar (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_tournament_controller — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_tournament_controller — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_tournament_controller — IMPORTS → gui.prb_control.items.prb_seqs (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_tournament_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_tournament_controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:11Z | runtime_introspection | Read-only REPL inventory: 110 symbols and 114 relationships.

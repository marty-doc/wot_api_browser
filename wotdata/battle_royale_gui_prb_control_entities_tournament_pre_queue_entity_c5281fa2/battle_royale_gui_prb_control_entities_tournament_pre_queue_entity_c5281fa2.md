# battle_royale.gui.prb_control.entities.tournament.pre_queue.entity runtime API

- Module: battle_royale.gui.prb_control.entities.tournament.pre_queue.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:09Z
- Symbols: 106
- Resources: 0

## Runtime symbols

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BattleRoyaleTournamentActionsValidator", 
    "BattleRoyaleTournamentEntity", 
    "BattleRoyaleTournamentEntryPoint", 
    "BattleRoyaleTournamentPermissions", 
    "BattleRoyaleTournamentQueueState", 
    "BattleRoyaleVehiclesWatcher", 
    "FUNCTIONAL_FLAG", 
    "IBattleRoyaleTournamentController", 
    "IGuiLoader", 
    "PREBATTLE_TYPE", 
    "PRE_QUEUE_JOIN_ERRORS", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "PrimeTimeStatus", 
    "QUEUE_TYPE", 
    "SpecialModeQueueCtx", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "g_prbCtrlEvents", 
    "logging", 
    "prequeue_storage_getter"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createStateValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/action_validator.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_BattleRoyaleTournamentEntity__battleRoyaleTournamentController", 
    "_BattleRoyaleTournamentEntity__findSpectatorPreBattleView", 
    "_BattleRoyaleTournamentEntity__gui", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "canInvite", 
    "fini", 
    "getPermissions", 
    "init", 
    "isPlayerJoined", 
    "resetPlayerState", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._BattleRoyaleTournamentEntity__findSpectatorPreBattleView

- Kind: method
- Signature: (view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/entity.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/entity.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/entity.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/entity.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/entity.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/entity.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/entity.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.canInvite

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/entity.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/entity.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pID"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/entity.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/entity.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.isPlayerJoined

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/entity.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/entity.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/entity.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BattleRoyaleTournamentEntryPoint__battleRoyaleTournamentController", 
    "_getFilterStates", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint._getFilterStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/entity.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint", 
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
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/entity.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/permissions.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentQueueState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentQueueState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentQueueState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/states.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getUnsuitableVehicles", 
    "itemsCache", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleVehiclesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onClear"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/vehicles_watcher.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.FUNCTIONAL_FLAG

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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController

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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.getParticipants

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.getSelectedToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.isSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.join

- Kind: method
- Signature: (self, tokenStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Kind: method
- Signature: (self, tournamentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.notReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.ready

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.resetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.selectBattleRoyaleTournament

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.updateParticipants

- Kind: method
- Signature: (self, participants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController", 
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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PREBATTLE_TYPE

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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DISABLED", 
    "NOT_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "_validateParentControl", 
    "dequeue", 
    "doAction", 
    "exitFromQueue", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "isInQueue", 
    "leave", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "queue", 
    "request", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._validateParentControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.dequeue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pID"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getRequestCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onEnqueueError

- Kind: method
- Signature: (self, queueType, errorCode, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "queueType", 
      "errorCode"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.queue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_goToEntity", 
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint", 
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
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint", 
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
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint", 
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
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber.subscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.SpecialModeQueueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.SpecialModeQueueCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.SpecialModeQueueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/special_mode/pre_queue/ctx.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity._logger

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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.g_eventDispatcher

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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.prequeue_storage_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentActionsValidator._createStateValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentActionsValidator — INHERITS → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._BattleRoyaleTournamentEntity__findSpectatorPreBattleView (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._createActionsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._doDequeue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._doQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._exitFromQueueUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._goToQueueUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._makeQueueCtxByAction (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.canInvite (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.getPermissions (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.init (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.isPlayerJoined (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.resetPlayerState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.showGUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint._getFilterStates (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint.select (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentPermissions — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentPermissions.canCreateSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentPermissions — INHERITS → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentQueueState — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentQueueState.getNavigationDescription (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentQueueState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleVehiclesWatcher — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.join (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.leave (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.notReady (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.ready (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.init (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.entitiesFactory (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.formatters (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.layoutManager (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.resourceManager (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.scale (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.systemLocale (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.tutorial (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.uiLogger (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.windowsManager (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.SpecialModeQueueCtx — DECLARES_METHOD → battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.SpecialModeQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.SpecialModeQueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.prequeue_storage_getter — INHERITS → gui.prb_control.storages.storage_getter (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:09Z | runtime_introspection | Read-only REPL inventory: 106 symbols and 106 relationships.

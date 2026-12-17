# battle_royale.gui.prb_control.entities.regular.pre_queue.entity runtime API

- Module: battle_royale.gui.prb_control.entities.regular.pre_queue.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:04Z
- Symbols: 133
- Resources: 0

## Runtime symbols

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BRQueueCtx", 
    "BattleRoyaleActionsValidator", 
    "BattleRoyaleEntity", 
    "BattleRoyaleEntryPoint", 
    "BattleRoyalePermissions", 
    "BattleRoyaleSubMode", 
    "BattleRoyaleVehiclesWatcher", 
    "BigWorld", 
    "FUNCTIONAL_FLAG", 
    "IBattleRoyaleController", 
    "JoinBRPreQueueModeCtx", 
    "JoinPreQueueModeCtx", 
    "PREBATTLE_ACTION_NAME", 
    "PRE_QUEUE_JOIN_ERRORS", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "PrimeTimeStatus", 
    "QUEUE_TYPE", 
    "RoyaleScheduler", 
    "SUB_MODE_ID_KEY", 
    "SelectResult", 
    "SpecialModeQueueCtx", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "g_prbCtrlEvents", 
    "isBattleResultsStateEntered", 
    "logging", 
    "prequeue_storage_getter", 
    "typing"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BRQueueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getCurrentSubModeID"
  ], 
  "bases": [
    "gui.prb_control.entities.special_mode.pre_queue.ctx.SpecialModeQueueCtx"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BRQueueCtx.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BRQueueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleActionsValidator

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/actions_validator.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BattleRoyaleEntity__battleRoyaleController", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToHangar", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "fini", 
    "getPermissions", 
    "init", 
    "resetPlayerState"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity", 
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
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity", 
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
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity", 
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
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity", 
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
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattleRoyaleEntryPoint__battleRoyaleController", 
    "_getFilterStates", 
    "makeDefCtx", 
    "select", 
    "setExtData"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint._getFilterStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint", 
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
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint.setExtData

- Kind: method
- Signature: (self, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyalePermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BattleRoyalePermissions__battleRoyaleController", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyalePermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyalePermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/permissions.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleSubMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL_RANGE", 
    "SOLO_DYNAMIC_MODE_ID", 
    "SOLO_MODE_ID", 
    "SQUAD_MODE_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleVehiclesWatcher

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleVehiclesWatcher", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.FUNCTIONAL_FLAG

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "place"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isModeSelector"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSubModeID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "updateNeeded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "parent", 
      "guiLoader"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinBRPreQueueModeCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_JoinBRPreQueueModeCtx__selectedSubModeID", 
    "getSelectedSubModeID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinBRPreQueueModeCtx.getSelectedSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinBRPreQueueModeCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/pre_queue/entity.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinPreQueueModeCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinPreQueueModeCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinPreQueueModeCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/ctx.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PREBATTLE_ACTION_NAME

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._validateParentControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.dequeue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getRequestCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onEnqueueError

- Kind: method
- Signature: (self, queueType, errorCode, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.queue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber.subscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PrimeTimeStatus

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.QUEUE_TYPE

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_RoyaleScheduler__battleRoyaleController", 
    "_RoyaleScheduler__update", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler._RoyaleScheduler__update

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/scheduler.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/scheduler.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/prb_control/entities/regular/scheduler.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SUB_MODE_ID_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SelectResult(isProcessed, newEntry)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SelectResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SelectResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult.newEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult"
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SpecialModeQueueCtx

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SpecialModeQueueCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SpecialModeQueueCtx", 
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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity._logger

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.g_currentVehicle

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.g_eventDispatcher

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

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.isBattleResultsStateEntered

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/br_helpers/utils.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.prb_control.entities.regular.pre_queue.entity.prequeue_storage_getter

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

- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BRQueueCtx — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BRQueueCtx.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BRQueueCtx — INHERITS → gui.prb_control.entities.special_mode.pre_queue.ctx.SpecialModeQueueCtx (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleActionsValidator — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleActionsValidator._createStateValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleActionsValidator — INHERITS → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._createActionsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._createScheduler (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._doDequeue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._doQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._exitFromQueueUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._goToHangar (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._goToQueueUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity._makeQueueCtxByAction (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.doSelectAction (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.getPermissions (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.init (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity.resetPlayerState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint._getFilterStates (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint.makeDefCtx (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint.select (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint.setExtData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleEntryPoint — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyalePermissions — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyalePermissions.canCreateSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyalePermissions — INHERITS → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleSubMode — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleVehiclesWatcher — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.BattleRoyaleVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinBRPreQueueModeCtx — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinBRPreQueueModeCtx.getSelectedSubModeID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinBRPreQueueModeCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinPreQueueModeCtx — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinPreQueueModeCtx.getID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.JoinPreQueueModeCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntity — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PreQueueSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler._RoyaleScheduler__update (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler.init (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.RoyaleScheduler — INHERITS → gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult — DECLARES_PROPERTY → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SelectResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SpecialModeQueueCtx — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SpecialModeQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.SpecialModeQueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity.prequeue_storage_getter — INHERITS → gui.prb_control.storages.storage_getter (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity — IMPORTS → BigWorld (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity — IMPORTS → logging (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.regular.pre_queue.entity — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:04Z | runtime_introspection | Read-only REPL inventory: 133 symbols and 135 relationships.

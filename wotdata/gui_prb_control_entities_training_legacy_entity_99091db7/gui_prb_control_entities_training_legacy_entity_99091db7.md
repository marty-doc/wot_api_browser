# gui.prb_control.entities.training.legacy.entity runtime API

- Module: gui.prb_control.entities.training.legacy.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:48Z
- Symbols: 187
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.training.legacy.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "BaseVehiclesWatcher", 
    "BigWorld", 
    "FUNCTIONAL_FLAG", 
    "LOG_ERROR", 
    "LegacyEntity", 
    "LegacyEntryPoint", 
    "LegacyIntroEntity", 
    "LegacyIntroEntryPoint", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_ALIASES", 
    "PREBATTLE_RESTRICTION", 
    "PREBATTLE_ROSTER", 
    "PREBATTLE_SETTING_NAME", 
    "PREBATTLE_TYPE", 
    "REQUEST_TYPE", 
    "SelectResult", 
    "SetPlayerObserverStateCtx", 
    "SetPlayerStateCtx", 
    "SystemMessages", 
    "TrainingActionsValidator", 
    "TrainingEntity", 
    "TrainingEntryPoint", 
    "TrainingIntroActionsValidator", 
    "TrainingIntroEntity", 
    "TrainingIntroEntryPoint", 
    "TrainingIntroPermissions", 
    "TrainingLimits", 
    "TrainingListRequester", 
    "TrainingPermissions", 
    "TrainingSettingsCtx", 
    "ValidationResult", 
    "account_helpers", 
    "cooldown", 
    "decodeRoster", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "getTrainingRoomHandler", 
    "legacy_storage_getter", 
    "messages", 
    "partial", 
    "prb_getters", 
    "prb_items", 
    "typing"
  ]
}

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_BaseVehiclesWatcher__compareVehStateByPriority", 
    "_BaseVehiclesWatcher__itemsCache", 
    "_BaseVehiclesWatcher__setCustomStates", 
    "_VEH_STATE_PRIORITIES", 
    "_clearCustomsStates", 
    "_getUnsuitableVehicles", 
    "_getUnsuitableVehiclesBase", 
    "_getVehiclesCustomStates", 
    "_update", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority

- Kind: method
- Signature: (self, oldState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldState", 
      "newState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._clearCustomsStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onClear"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._getUnsuitableVehiclesBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._getVehiclesCustomStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onClear"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.FUNCTIONAL_FLAG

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

### gui.prb_control.entities.training.legacy.entity.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "_createActionsValidator", 
    "_getPlayersStateStats", 
    "_getRoleByDatabaseID", 
    "_processValidationResult", 
    "_setPlayerNotReady", 
    "_setPlayerReady", 
    "_setTeamNotReady", 
    "_setTeamReady", 
    "assign", 
    "fini", 
    "getBonusType", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getID", 
    "getLimits", 
    "getPermissions", 
    "getPlayerInfo", 
    "getPlayerInfoByDbID", 
    "getPlayerTeam", 
    "getProps", 
    "getRoles", 
    "getRosterKey", 
    "getSettings", 
    "getTeamState", 
    "hasLockedState", 
    "init", 
    "isCommander", 
    "isPlayerJoined", 
    "kickPlayer", 
    "leave", 
    "prb_onKickedFromQueue", 
    "prb_onPlayerAdded", 
    "prb_onPlayerRemoved", 
    "prb_onPlayerRosterChanged", 
    "prb_onPlayerStateChanged", 
    "prb_onPropertyUpdated", 
    "prb_onRosterReceived", 
    "prb_onSettingUpdated", 
    "prb_onTeamStatesReceived", 
    "resetPlayerState", 
    "sendInvites", 
    "setLimits", 
    "setPlayerState", 
    "setTeamState", 
    "swapTeams"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity._LegacyEntity"
  ]
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity._getPlayersStateStats

- Kind: method
- Signature: (self, rosterKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rosterKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 1184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity._getRoleByDatabaseID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity._processValidationResult

- Kind: method
- Signature: (self, ctx, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity._setPlayerNotReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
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
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity._setPlayerReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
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
    "first_line": 1127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity._setTeamNotReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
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
    "first_line": 1070, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity._setTeamReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.assign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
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
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "clientPrb", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getPlayerInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pID", 
      "rosterKey"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getPlayerInfoByDbID

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getPlayerTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getProps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getRoles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "pDatabaseID", 
      "clanDBID", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getRosterKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.getTeamState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientPrb", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.isCommander

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pDatabaseID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.isPlayerJoined

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.kickPlayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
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
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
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
    "first_line": 680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onKickedFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 1007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPlayerAdded

- Kind: method
- Signature: (self, pID, roster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pID", 
      "roster"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 981, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPlayerRemoved

- Kind: method
- Signature: (self, pID, roster, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "pID", 
      "roster", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPlayerRosterChanged

- Kind: method
- Signature: (self, pID, prevRoster, roster, actorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "pID", 
      "prevRoster", 
      "roster", 
      "actorID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPlayerStateChanged

- Kind: method
- Signature: (self, pID, roster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pID", 
      "roster"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPropertyUpdated

- Kind: method
- Signature: (self, propertyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "propertyName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onRosterReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onSettingUpdated

- Kind: method
- Signature: (self, settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onTeamStatesReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 921, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.sendInvites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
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
    "first_line": 866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.setLimits

- Kind: method
- Signature: (self, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "limits"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.setPlayerState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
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
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.setTeamState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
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
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntity.swapTeams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntity", 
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
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint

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

### gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint", 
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

### gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint", 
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

### gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint", 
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

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_onListReceived", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "init", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity._LegacyEntity"
  ]
}

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity._onListReceived

- Kind: method
- Signature: (self, prebattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "clientPrb", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientPrb", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity", 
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
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint", 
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
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint", 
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
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/entity.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint", 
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
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_ACTION_NAME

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

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "CREW_NOT_FULL", 
    "HAS_PLAYER_IN_BATTLE", 
    "LIMIT_AMMO", 
    "LIMIT_AT_SPG", 
    "LIMIT_CLASSES", 
    "LIMIT_CLASS_LEVEL", 
    "LIMIT_COMPONENTS", 
    "LIMIT_HEAVY_TANK", 
    "LIMIT_LEVEL", 
    "LIMIT_LIGHT_TANK", 
    "LIMIT_MAX_COUNT", 
    "LIMIT_MAX_OBSERVERS", 
    "LIMIT_MEDIUM_TANK", 
    "LIMIT_MIN_COUNT", 
    "LIMIT_NATIONS", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_SHELLS", 
    "LIMIT_SPG", 
    "LIMIT_TAGS", 
    "LIMIT_TOTAL_LEVEL", 
    "LIMIT_VEHICLES", 
    "PREVIEW_VEHICLE_IS_PRESENT", 
    "SERVER_LIMITS", 
    "TEAM_IS_IN_QUEUE", 
    "TUTORIAL_NOT_FINISHED", 
    "UNDEFINED", 
    "UNIT_NOT_FULL", 
    "UNSUITABLE_VEHICLE_FOR_BATTLE_ROYALE", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CLASS_LIMITS", 
    "VEHICLE_EPIC_ONLY", 
    "VEHICLE_GROUP_IS_NOT_READY", 
    "VEHICLE_GROUP_MIN", 
    "VEHICLE_GROUP_REQUIRED", 
    "VEHICLE_IGR_RENTALS_IS_OVER", 
    "VEHICLE_INVALID_STATES", 
    "VEHICLE_IN_BATTLE", 
    "VEHICLE_IN_PREMIUM_IGR_ONLY", 
    "VEHICLE_NOT_PRESENT", 
    "VEHICLE_NOT_READY", 
    "VEHICLE_NOT_SUPPORTED", 
    "VEHICLE_RENTALS_IS_OVER", 
    "VEHICLE_ROAMING", 
    "VEHICLE_ROTATION_GROUP_LOCKED", 
    "VEHICLE_TELECOM_RENTALS_IS_OVER", 
    "VEHICLE_WILL_BE_UNLOCKED", 
    "VEHICLE_WOT_PLUS_EXCLUSIVE_UNAVAILABLE", 
    "getVehClassRestrictions", 
    "getVehClassTags", 
    "inVehClassLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION.getVehClassTags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION.inVehClassLimit

- Kind: method
- Signature: (cls, search)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "search"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_ROSTER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "ASSIGNED", 
    "ASSIGNED_IN_TEAM1", 
    "ASSIGNED_IN_TEAM2", 
    "PREBATTLE_RANGES", 
    "UNASSIGNED", 
    "UNASSIGNED_IN_TEAM1", 
    "UNASSIGNED_IN_TEAM2", 
    "UNKNOWN", 
    "getRange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_ROSTER.getRange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.PREBATTLE_ROSTER", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "pbType", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_SETTING_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "ARENA_TYPE_ID", 
    "ARENA_VOIP_CHANNELS", 
    "BATTLES_LIMIT", 
    "BATTLE_TYPE", 
    "COMMENT", 
    "CREATOR", 
    "CURRENT_USER_STATUS", 
    "DEFAULT_ROSTER", 
    "DESTROY_IF_CREATOR_OUT", 
    "DIVISION", 
    "EXTRA_DATA", 
    "IS_OPENED", 
    "LIMITS", 
    "ROUND_LENGTH", 
    "START_TIME", 
    "SWITCH_TEAMS", 
    "VEHICLE_LOCK_MODE", 
    "WINNER_IF_DRAW", 
    "WINS_LIMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.training.legacy.entity.PREBATTLE_TYPE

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

### gui.prb_control.entities.training.legacy.entity.REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.training.legacy.entity.SelectResult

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

### gui.prb_control.entities.training.legacy.entity.SelectResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SelectResult", 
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

### gui.prb_control.entities.training.legacy.entity.SelectResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SelectResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SelectResult", 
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

### gui.prb_control.entities.training.legacy.entity.SelectResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SelectResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SelectResult", 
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

### gui.prb_control.entities.training.legacy.entity.SelectResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SelectResult"
}

### gui.prb_control.entities.training.legacy.entity.SelectResult.newEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SelectResult"
}

### gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SetPlayerObserverStateCtx__isObserver", 
    "doVehicleValidation", 
    "getRequestType", 
    "getVehicleInventoryID", 
    "isObserver"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
  ]
}

### gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx.doVehicleValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx.isObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_SetPlayerStateCtx__errorString", 
    "_SetPlayerStateCtx__isInitial", 
    "_SetPlayerStateCtx__isReadyState", 
    "doVehicleValidation", 
    "getLastErrorString", 
    "getRequestType", 
    "getVehicleInventoryID", 
    "isInitial", 
    "isReadyState", 
    "onResponseReceived", 
    "setErrorString", 
    "silently"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.doVehicleValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.getLastErrorString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.isReadyState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.onResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "errorStr"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.setErrorString

- Kind: method
- Signature: (self, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorString"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.training.legacy.actions_validator.TrainingIntroActionsValidator"
  ]
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_TrainingEntity__enterTrainingRoom", 
    "_TrainingEntity__onPlayerReady", 
    "_TrainingEntity__onSettingChanged", 
    "_TrainingEntity__updateTrainingLimits", 
    "_TrainingEntity__updateVehiclesWatcher", 
    "_TrainingEntity__validateStatus", 
    "_createActionsValidator", 
    "_setPlayerReady", 
    "_validateStatusIfModeChanged", 
    "assign", 
    "canPlayerDoAction", 
    "changeArenaGui", 
    "changeArenaVoip", 
    "changeSettings", 
    "changeUserObserverStatus", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getRosters", 
    "getTeamLimits", 
    "hasGUIPage", 
    "init", 
    "prb_onPlayerStateChanged", 
    "prb_onPropertyUpdated", 
    "resetPlayerState", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
  ]
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__enterTrainingRoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInitial"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__onPlayerReady

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__onSettingChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "record", 
      "errorCode", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__updateTrainingLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__updateVehiclesWatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__validateStatus

- Kind: method
- Signature: (self, resetResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resetResult"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity._setPlayerReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity._validateStatusIfModeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.assign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.canPlayerDoAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.changeArenaGui

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.changeArenaVoip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.changeSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.changeUserObserverStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "clientPrb", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.getRosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keys"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.getTeamLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.hasGUIPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientPrb", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.prb_onPlayerStateChanged

- Kind: method
- Signature: (self, pID, roster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pID", 
      "roster"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.prb_onPropertyUpdated

- Kind: method
- Signature: (self, propertyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "propertyName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "canCreate", 
    "create"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
  ]
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint.canCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingIntroActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

### gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_createActionsValidator", 
    "_goToHangar", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getPermissions", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity"
  ]
}

### gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "clientPrb", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientPrb", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/entity.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingIntroEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint"
  ]
}

### gui.prb_control.entities.training.legacy.entity.TrainingIntroPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
  ]
}

### gui.prb_control.entities.training.legacy.entity.TrainingIntroPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingIntroPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/permissions.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.limits.LimitsCollection"
  ]
}

### gui.prb_control.entities.training.legacy.entity.TrainingListRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "UPDATE_LIST_TIMEOUT", 
    "_TrainingListRequester__pe_onPrebattlesListReceived", 
    "_TrainingListRequester__request", 
    "_TrainingListRequester__setTimeout", 
    "request", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.requester.IPrbListRequester"
  ]
}

### gui.prb_control.entities.training.legacy.entity.TrainingListRequester._TrainingListRequester__pe_onPrebattlesListReceived

- Kind: method
- Signature: (self, prbType, count, prebattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingListRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "prbType", 
      "count", 
      "prebattles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/requester.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingListRequester._TrainingListRequester__request

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingListRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/requester.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingListRequester._TrainingListRequester__setTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingListRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/requester.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingListRequester.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingListRequester", 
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
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/requester.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingListRequester.start

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingListRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/requester.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingListRequester.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingListRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/requester.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "canChangeSetting", 
    "canChangeVehicle", 
    "canCreateSquad", 
    "canStartBattle", 
    "isCreator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
  ]
}

### gui.prb_control.entities.training.legacy.entity.TrainingPermissions.canChangeSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/permissions.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/permissions.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/permissions.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingPermissions.canStartBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingPermissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/permissions.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingPermissions.isCreator

- Kind: method
- Signature: (cls, roles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingPermissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "roles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/permissions.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_TrainingSettingsCtx__arenaTypeID", 
    "_TrainingSettingsCtx__isDevBattle", 
    "_TrainingSettingsCtx__roundLen", 
    "areSettingsChanged", 
    "fetch", 
    "getArenaTypeID", 
    "getRoundLen", 
    "isArenaTypeIDChanged", 
    "isDevBattle", 
    "isRoundLenChanged", 
    "setArenaTypeID", 
    "setRoundLen"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
  ]
}

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.areSettingsChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.fetch

- Kind: method
- Signature: (cls, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "settings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.getArenaTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.getRoundLen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.isArenaTypeIDChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.isDevBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx"
}

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.isRoundLenChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.setArenaTypeID

- Kind: method
- Signature: (self, arenaTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaTypeID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.setRoundLen

- Kind: method
- Signature: (self, roundLen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roundLen"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/training/legacy/ctx.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValidationResult(isValid, restriction, ctx)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.prb_control.entities.training.legacy.entity.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.ValidationResult", 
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

### gui.prb_control.entities.training.legacy.entity.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.ValidationResult", 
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

### gui.prb_control.entities.training.legacy.entity.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.entity.ValidationResult", 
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

### gui.prb_control.entities.training.legacy.entity.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.entity.ValidationResult"
}

### gui.prb_control.entities.training.legacy.entity.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.entity.ValidationResult"
}

### gui.prb_control.entities.training.legacy.entity.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.entity.ValidationResult"
}

### gui.prb_control.entities.training.legacy.entity.decodeRoster

- Kind: function
- Signature: (roster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "roster"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/prebattle_shared.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.g_currentVehicle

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

### gui.prb_control.entities.training.legacy.entity.g_eventDispatcher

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

### gui.prb_control.entities.training.legacy.entity.getTrainingRoomHandler

- Kind: function
- Signature: (guiType=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "guiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/training_room_external_handlers.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.training.legacy.entity.legacy_storage_getter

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

### gui.prb_control.entities.training.legacy.entity.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._clearCustomsStates (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._getUnsuitableVehiclesBase (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._getVehiclesCustomStates (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher._update (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher.start (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.BaseVehiclesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity._getPlayersStateStats (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity._getRoleByDatabaseID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity._processValidationResult (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity._setPlayerNotReady (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity._setPlayerReady (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity._setTeamNotReady (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity._setTeamReady (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.assign (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.getBonusType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.getLimits (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.getPlayerInfoByDbID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.getPlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.getProps (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.getRoles (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.getRosterKey (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.getSettings (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.getTeamState (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.init (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.isCommander (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.kickPlayer (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPlayerRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onPropertyUpdated (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onRosterReceived (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onSettingUpdated (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.prb_onTeamStatesReceived (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.sendInvites (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.setLimits (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.setPlayerState (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.setTeamState (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntity.swapTeams (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntity — INHERITS → gui.prb_control.entities.base.legacy.entity._LegacyEntity (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity._onListReceived (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.init (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntity — INHERITS → gui.prb_control.entities.base.legacy.entity._LegacyEntity (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.LegacyIntroEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.PREBATTLE_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.PREBATTLE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.PREBATTLE_ROSTER — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.PREBATTLE_ROSTER.getRange (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.PREBATTLE_ROSTER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.PREBATTLE_SETTING_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SelectResult — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SelectResult — DECLARES_PROPERTY → gui.prb_control.entities.training.legacy.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.entity.SelectResult — DECLARES_PROPERTY → gui.prb_control.entities.training.legacy.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.entity.SelectResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx.isObserver (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerObserverStateCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.getLastErrorString (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.isInitial (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.isReadyState (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.onResponseReceived (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx.setErrorString (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.SetPlayerStateCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingActionsValidator — INHERITS → gui.prb_control.entities.training.legacy.actions_validator.TrainingIntroActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__enterTrainingRoom (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__onPlayerReady (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__onSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__updateTrainingLimits (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__updateVehiclesWatcher (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity._TrainingEntity__validateStatus (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity._setPlayerReady (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity._validateStatusIfModeChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity.assign (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity.changeArenaGui (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity.changeArenaVoip (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity.changeSettings (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity.changeUserObserverStatus (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity.getRosters (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity.getTeamLimits (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity.hasGUIPage (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity.init (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity.prb_onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity.prb_onPropertyUpdated (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntity — INHERITS → gui.prb_control.entities.base.legacy.entity.LegacyEntity (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint.canCreate (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingEntryPoint — INHERITS → gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity.init (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroEntity — INHERITS → gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroEntryPoint — INHERITS → gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroPermissions — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingIntroPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingIntroPermissions — INHERITS → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingLimits — INHERITS → gui.prb_control.entities.base.limits.LimitsCollection (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingListRequester — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingListRequester._TrainingListRequester__pe_onPrebattlesListReceived (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingListRequester — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingListRequester._TrainingListRequester__request (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingListRequester — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingListRequester._TrainingListRequester__setTimeout (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingListRequester — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingListRequester.request (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingListRequester — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingListRequester.start (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingListRequester — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingListRequester.stop (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingListRequester — INHERITS → gui.prb_control.entities.base.requester.IPrbListRequester (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingPermissions — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingPermissions.canChangeSetting (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingPermissions — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingPermissions — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingPermissions — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingPermissions.canStartBattle (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingPermissions — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingPermissions.isCreator (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingPermissions — INHERITS → gui.prb_control.entities.base.legacy.permissions.LegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.areSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.fetch (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.getArenaTypeID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.getRoundLen (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.isArenaTypeIDChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.isRoundLenChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.setArenaTypeID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.setRoundLen (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx — DECLARES_PROPERTY → gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx.isDevBattle (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.entity.TrainingSettingsCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.ValidationResult — DECLARES_METHOD → gui.prb_control.entities.training.legacy.entity.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.entity.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.training.legacy.entity.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.entity.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.training.legacy.entity.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.entity.ValidationResult — DECLARES_PROPERTY → gui.prb_control.entities.training.legacy.entity.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.entity.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.legacy_storage_getter — INHERITS → gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.entity — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.training.legacy.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.training.legacy.entity — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.entity — IMPORTS → account_helpers (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.entity — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.entity — IMPORTS → gui.prb_control.entities.base.cooldown (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.entity — IMPORTS → gui.prb_control.formatters.messages (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.entity — IMPORTS → gui.prb_control.items.prb_items (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.entity — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.entity — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:48Z | runtime_introspection | Read-only REPL inventory: 187 symbols and 190 relationships.

# gui.prb_control.entities.base.pre_queue.ctx runtime API

- Module: gui.prb_control.entities.base.pre_queue.ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:54Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.pre_queue.ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CTRL_ENTITY_TYPE", 
    "DequeueCtx", 
    "FUNCTIONAL_FLAG", 
    "JoinPreQueueModeCtx", 
    "LeavePreQueueCtx", 
    "PrbCtrlRequestCtx", 
    "QueueCtx", 
    "REQUEST_TYPE", 
    "ReprInjector", 
    "_PreQueueRequestCtx"
  ]
}

### gui.prb_control.entities.base.pre_queue.ctx.CTRL_ENTITY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.pre_queue.ctx.DequeueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx"
  ]
}

### gui.prb_control.entities.base.pre_queue.ctx.DequeueCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.DequeueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/ctx.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.ctx.FUNCTIONAL_FLAG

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

### gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx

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

### gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx", 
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

### gui.prb_control.entities.base.pre_queue.ctx.LeavePreQueueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx"
  ]
}

### gui.prb_control.entities.base.pre_queue.ctx.LeavePreQueueCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.LeavePreQueueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/ctx.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_PrbCtrlRequestCtx__ctrlType", 
    "_PrbCtrlRequestCtx__entityID", 
    "_PrbCtrlRequestCtx__entityType", 
    "_PrbCtrlRequestCtx__flags", 
    "_PrbCtrlRequestCtx__isForced", 
    "addFlags", 
    "clearFlags", 
    "getCtrlType", 
    "getCtrlTypeName", 
    "getEnityID", 
    "getEntityType", 
    "getFlags", 
    "getFlagsToStrings", 
    "hasFlags", 
    "isForced", 
    "removeFlags", 
    "setForced"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.addFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.clearFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getCtrlType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getCtrlTypeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getEnityID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getFlagsToStrings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.hasFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.isForced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.removeFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.setForced

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.ctx.QueueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx"
  ]
}

### gui.prb_control.entities.base.pre_queue.ctx.QueueCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/ctx.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.ctx.REQUEST_TYPE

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

### gui.prb_control.entities.base.pre_queue.ctx.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.pre_queue.ctx.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.ctx.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.pre_queue.ctx.CTRL_ENTITY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx.DequeueCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.ctx.DequeueCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.DequeueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx.LeavePreQueueCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.ctx.LeavePreQueueCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.LeavePreQueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.addFlags (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.clearFlags (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getCtrlTypeName (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getEnityID (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getFlags (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getFlagsToStrings (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.hasFlags (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.isForced (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.removeFlags (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.setForced (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx — INHERITS → gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx.QueueCtx — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.ctx.QueueCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.QueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.ctx.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.ctx.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx — INHERITS → gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:54Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 28 relationships.

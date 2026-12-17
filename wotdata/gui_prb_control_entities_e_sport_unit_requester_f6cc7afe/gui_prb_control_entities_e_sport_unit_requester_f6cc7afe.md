# gui.prb_control.entities.e_sport.unit.requester runtime API

- Module: gui.prb_control.entities.e_sport.unit.requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:16Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.e_sport.unit.requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "UNIT_ERROR", 
    "UnitAutoSearchHandler", 
    "_logDeprecationError", 
    "_logger", 
    "g_eventDispatcher", 
    "logging", 
    "time", 
    "time_utils"
  ]
}

### gui.prb_control.entities.e_sport.unit.requester.UNIT_ERROR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 114, 
  "attribute_names": [
    "ACCOUNT_BANNED", 
    "ACCOUNT_RESTORED", 
    "ADD_MEMBER_FAIL", 
    "ADD_PLAYER_FAIL", 
    "ALREADY_INVITED", 
    "ALREADY_IN_SLOT", 
    "ALREADY_JOINED_UNIT", 
    "ASSIGN_MEMBER_FAIL", 
    "ASYNC_CALL_FAILED", 
    "BAD_ACCOUNT_TYPE", 
    "BAD_ARENA_BONUS_TYPE", 
    "BAD_CLAN", 
    "BAD_DIVISION", 
    "BAD_FALLOUT_TYPE", 
    "BAD_JOINING_ACC", 
    "BAD_PARAMS", 
    "BAD_POINTS_SUM", 
    "BAD_ROSTER_PACK", 
    "BAD_SLOT_IDX", 
    "BAD_VEHICLES_SET", 
    "BAD_VEHICLE_LEVEL", 
    "BAD_VEHICLE_TYPE", 
    "BAD_WGSH_CMD", 
    "CANNOT_LEAD", 
    "CANT_CHANGE_DIVISION", 
    "CANT_FIND_UNIT_MGR", 
    "CANT_INVITE", 
    "CANT_PICK_LEADER", 
    "CLAN_CHANGED", 
    "COMP7_QUALIFICATION", 
    "COOLDOWN", 
    "EXPIRED_PLAY_LIMITS", 
    "EXPIRED_PLAY_LIMITS_TO_COMMANDER", 
    "EXTERNAL_UNIT_NOT_ENABLED", 
    "FAIL_EXT_ACCOUNT_CALL", 
    "FAIL_EXT_BATTLE_MGR_CALL", 
    "FAIL_EXT_UNIT_MGR_CALL", 
    "FAIL_EXT_UNIT_QUEUE_CALL", 
    "FAIL_EXT_UNIT_QUEUE_START", 
    "FAIL_UNIT_METHOD", 
    "FORT_BATTLE_END", 
    "GET_READY_VEHICLE_FAIL", 
    "GET_VEHICLE_FAIL", 
    "HAS_IN_ARENA_MEMBERS", 
    "INSUFFICIENT_ROLE", 
    "INVALID_ACCOUNT", 
    "INVITE_REMOVED", 
    "JOIN_CTX_LOCK", 
    "KICKED_CANDIDATE", 
    "KICKED_PLAYER", 
    "KICKED_PLAYER_TO_JOIN_ASSEMBLED_UNIT", 
    "KICKED_SEARCH_ONLY_PLAYER", 
    "LEGIONARIES_FORBIDDEN", 
    "MODE_OFFLINE", 
    "NOT_IDLE", 
    "NOT_INVITED", 
    "NOT_IN_QUEUE", 
    "NOT_IN_SEARCH", 
    "NOT_READY", 
    "NO_ACCOUNT", 
    "NO_ARENA_VEHICLES", 
    "NO_AVAILABLE_SLOTS", 
    "NO_CLAN_MEMBERS", 
    "NO_PLAYER", 
    "NO_UNIT", 
    "NO_UNIT_ASSEMBLER", 
    "NO_UNIT_MGR", 
    "NO_VEHICLES", 
    "OFFLINE_PLAYER", 
    "OFF_SEASON", 
    "OK", 
    "PLAYER_IGNORED", 
    "PLAYER_READY", 
    "PREV_RATED_BATTLE_IN_PROGRESS", 
    "REMOVED_PLAYER", 
    "REMOVE_PLAYER_FAIL", 
    "RESTRICT_INVITED", 
    "RESTRICT_LEGIONARIES", 
    "SET_MEMBER_READY_FAIL", 
    "SLOT_NOT_CLOSED", 
    "SLOT_OCCUPIED", 
    "SLOT_RESERVED", 
    "SORTIES_FORBIDDEN", 
    "SPEC_BATTLE_END", 
    "TIMEOUT", 
    "TOO_FEW_POINTS", 
    "TOO_FEW_VEHICLES", 
    "TOO_FEW_VEHICLE_TYPE", 
    "TOO_MANY_CLOSED_SLOTS", 
    "TOO_MANY_LEGIONARIES", 
    "TOO_MANY_ROSTERS", 
    "TOO_MANY_VEHICLES", 
    "TOO_MANY_VEHICLE_TYPE", 
    "UNIT_ADD_FAIL", 
    "UNIT_ASSEMBLER_DISABLED", 
    "UNIT_ASSEMBLER_NO_DATE_RECEIVED", 
    "UNIT_ASSEMBLER_NO_MATCH_POSSIBLE", 
    "UNIT_ASSEMBLER_TIMEOUT", 
    "UNIT_ASSEMBLER_UNIT_NOT_SUPPORTED", 
    "UNIT_BACK_TO_QUEUE", 
    "UNIT_CHANGED_LEADER", 
    "UNIT_DESTROYED", 
    "UNIT_KICKED_FROM_QUEUE", 
    "UNIT_LOCKED_IN_QUEUE", 
    "UNIT_MGR_ENTITY_CREATION_FAIL", 
    "UNIT_NOT_IN_QUEUE", 
    "UNIT_RESTORED", 
    "VEHICLE_MISMATCH", 
    "VEHICLE_NOT_CHOSEN", 
    "WAITING_FOR_JOIN", 
    "WRONG_UNITMGR", 
    "WRONG_UNIT_API", 
    "WRONG_UNIT_REQUISITES", 
    "WRONG_VEHICLE"
  ], 
  "bases": []
}

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "accept", 
    "decline", 
    "fini", 
    "getAcceptDelta", 
    "getTimeLeftInSearch", 
    "init", 
    "initEvents", 
    "isInSearch", 
    "start", 
    "stop", 
    "unitBrowser_onErrorReceived"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.accept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.decline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.getAcceptDelta

- Kind: method
- Signature: (self, acceptDeadlineUTC)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "acceptDeadlineUTC"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.getTimeLeftInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.initEvents

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vTypeDescrs"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.unitBrowser_onErrorReceived

- Kind: method
- Signature: (self, errorCode, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "errorCode", 
      "errorStr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.requester._logDeprecationError

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/requester.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.e_sport.unit.requester._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.prb_control.entities.e_sport.unit.requester.g_eventDispatcher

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.accept (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.decline (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.fini (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.getAcceptDelta (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.getTimeLeftInSearch (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.init (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.initEvents (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.isInSearch (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.start (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.stop (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler — DECLARES_METHOD → gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.unitBrowser_onErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.requester — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.entities.e_sport.unit.requester — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.e_sport.unit.requester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.prb_control.entities.e_sport.unit.requester — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.prb_control.entities.e_sport.unit.requester — IMPORTS → logging (Runtime module namespace reference)
- gui.prb_control.entities.e_sport.unit.requester — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:16Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 18 relationships.

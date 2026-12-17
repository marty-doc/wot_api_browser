# gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager runtime API

- Module: gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:47Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BaseExternalUnitWaitingManager", 
    "REQUEST_HANDLER", 
    "REQUEST_TYPE", 
    "Waiting", 
    "_logger", 
    "logging"
  ]
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BaseExternalUnitWaitingManager__processResponse", 
    "onResponseError", 
    "onResponseWebReqID", 
    "processRequest", 
    "stopRequest"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager._BaseExternalUnitWaitingManager__processResponse

- Kind: method
- Signature: (self, requestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_waiting_manager.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager.onResponseError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_waiting_manager.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager.onResponseWebReqID

- Kind: method
- Signature: (self, webReqID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "webReqID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_waiting_manager.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager.processRequest

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_waiting_manager.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager.stopRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_waiting_manager.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.REQUEST_TYPE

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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager._BaseExternalUnitWaitingManager__processResponse (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager.onResponseError (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager.onResponseWebReqID (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager.processRequest (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager.stopRequest (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.cancelCallback (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.close (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.getWaiting (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.getWaitingView (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.hide (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.isOpened (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.isResumeLocked (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.isSuspended (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.isVisible (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.resume (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.rollback (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.show (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.snapshort (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.suspend (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:47Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 26 relationships.

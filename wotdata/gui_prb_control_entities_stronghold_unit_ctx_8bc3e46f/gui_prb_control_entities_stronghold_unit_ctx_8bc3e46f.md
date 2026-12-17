# gui.prb_control.entities.stronghold.unit.ctx runtime API

- Module: gui.prb_control.entities.stronghold.unit.ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:43Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.stronghold.unit.ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CreateUnitCtx", 
    "GiveEquipmentCommanderCtx", 
    "ReprInjector", 
    "SetReserveUnitCtx", 
    "TimeoutCtx", 
    "UnitRequestCtx", 
    "UnsetReserveUnitCtx", 
    "_REQUEST_TYPE", 
    "_UNDEFINED", 
    "settings"
  ]
}

### gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_CreateUnitCtx__rosterID", 
    "getRequestType", 
    "getRosterID"
  ], 
  "bases": [
    "gui.prb_control.entities.stronghold.unit.ctx.TimeoutCtx"
  ]
}

### gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/ctx.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx.getRosterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/ctx.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_GiveEquipmentCommanderCtx__databaseID", 
    "_GiveEquipmentCommanderCtx__role", 
    "getPlayerID", 
    "getRequestType", 
    "getRole"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/ctx.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/ctx.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx.getRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/ctx.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.ctx.ReprInjector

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

### gui.prb_control.entities.stronghold.unit.ctx.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.ReprInjector", 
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

### gui.prb_control.entities.stronghold.unit.ctx.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.ReprInjector", 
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

### gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SetReserveUnitCtx__isRemove", 
    "_SetReserveUnitCtx__reserveID", 
    "getIsRemove", 
    "getRequestType", 
    "getReserveID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx.getIsRemove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/ctx.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/ctx.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx.getReserveID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/ctx.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.ctx.TimeoutCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TimeoutCtx__onTimeoutCallback", 
    "callTimeoutCallback"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.stronghold.unit.ctx.TimeoutCtx.callTimeoutCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.TimeoutCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/ctx.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getCooldown", 
    "getID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
  ]
}

### gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_UnsetReserveUnitCtx__isRemove", 
    "_UnsetReserveUnitCtx__reserveID", 
    "getIsRemove", 
    "getRequestType", 
    "getReserveID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx.getIsRemove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/ctx.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/ctx.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx.getReserveID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/ctx.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.ctx._REQUEST_TYPE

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

### gui.prb_control.entities.stronghold.unit.ctx._UNDEFINED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx.getRosterID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx — INHERITS → gui.prb_control.entities.stronghold.unit.ctx.TimeoutCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx.getRole (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.ctx.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.ctx.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.ctx.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx.getIsRemove (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx.getReserveID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.ctx.TimeoutCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.ctx.TimeoutCtx.callTimeoutCallback (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.TimeoutCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx.getCooldown (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx — INHERITS → gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx.getIsRemove (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx.getReserveID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.ctx._REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.ctx — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:43Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 25 relationships.

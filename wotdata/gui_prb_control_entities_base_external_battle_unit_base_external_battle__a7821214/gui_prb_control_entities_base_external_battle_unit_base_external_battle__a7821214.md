# gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx runtime API

- Module: gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:46Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ChangeVehTypesInSlotFilterCtx", 
    "ChangeVehiclesInSlotFilterCtx", 
    "CreateBaseExternalUnitCtx", 
    "INVITE_COMMENT_MAX_LENGTH", 
    "JoinBaseExternalUnitCtx", 
    "PrbCtrlRequestCtx", 
    "REQUEST_TYPE", 
    "ReprInjector", 
    "SendInvitesExternalBattleUnitCtx", 
    "StopPlayersMatchingBaseExternalUnitCtx", 
    "TimeoutCtx", 
    "UnitRequestCtx", 
    "_REQUEST_TYPE", 
    "_UNDEFINED", 
    "settings", 
    "truncate_utf8"
  ]
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehTypesInSlotFilterCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ChangeVehTypesInSlotFilterCtx__slotIdx", 
    "_ChangeVehTypesInSlotFilterCtx__vehTypes", 
    "getCooldown", 
    "getRequestType", 
    "getSlotIdx", 
    "getVehTypes"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehTypesInSlotFilterCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehTypesInSlotFilterCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehTypesInSlotFilterCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehTypesInSlotFilterCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehTypesInSlotFilterCtx.getSlotIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehTypesInSlotFilterCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehTypesInSlotFilterCtx.getVehTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehTypesInSlotFilterCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehiclesInSlotFilterCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ChangeVehiclesInSlotFilterCtx__slotIdx", 
    "_ChangeVehiclesInSlotFilterCtx__vehicles", 
    "getCooldown", 
    "getRequestType", 
    "getSlotIdx", 
    "getVehicles"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehiclesInSlotFilterCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehiclesInSlotFilterCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehiclesInSlotFilterCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehiclesInSlotFilterCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehiclesInSlotFilterCtx.getSlotIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehiclesInSlotFilterCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehiclesInSlotFilterCtx.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehiclesInSlotFilterCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.CreateBaseExternalUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_CreateBaseExternalUnitCtx__rosterID", 
    "getRequestType", 
    "getRosterID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.TimeoutCtx"
  ]
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.CreateBaseExternalUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.CreateBaseExternalUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.CreateBaseExternalUnitCtx.getRosterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.CreateBaseExternalUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.INVITE_COMMENT_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.JoinBaseExternalUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_JoinBaseExternalUnitCtx__onErrorCallback", 
    "_JoinBaseExternalUnitCtx__unitMgrID", 
    "callErrorCallback", 
    "getID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.TimeoutCtx"
  ]
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.JoinBaseExternalUnitCtx.callErrorCallback

- Kind: method
- Signature: (self, errorData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.JoinBaseExternalUnitCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.JoinBaseExternalUnitCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.JoinBaseExternalUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.JoinBaseExternalUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.JoinBaseExternalUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx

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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.addFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx", 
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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.clearFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx", 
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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.getCtrlType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx", 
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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.getCtrlTypeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx", 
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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.getEnityID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx", 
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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx", 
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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx", 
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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.getFlagsToStrings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx", 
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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.hasFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx", 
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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.isForced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx", 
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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.removeFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx", 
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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.setForced

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx", 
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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.REQUEST_TYPE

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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ReprInjector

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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ReprInjector", 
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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ReprInjector", 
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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.SendInvitesExternalBattleUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getComment", 
    "getDatabaseIDs", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
  ]
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.SendInvitesExternalBattleUnitCtx.getComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.SendInvitesExternalBattleUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.SendInvitesExternalBattleUnitCtx.getDatabaseIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.SendInvitesExternalBattleUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.SendInvitesExternalBattleUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.SendInvitesExternalBattleUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.StopPlayersMatchingBaseExternalUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.StopPlayersMatchingBaseExternalUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.StopPlayersMatchingBaseExternalUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.TimeoutCtx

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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.TimeoutCtx.callTimeoutCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.TimeoutCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.UnitRequestCtx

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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.UnitRequestCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.UnitRequestCtx", 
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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.UnitRequestCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.UnitRequestCtx", 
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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx._REQUEST_TYPE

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

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx._UNDEFINED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.truncate_utf8

- Kind: function
- Signature: (utf8str, maxbytes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "utf8str", 
      "maxbytes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/external_strings_utils.py", 
    "first_line": 395, 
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

- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehTypesInSlotFilterCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehTypesInSlotFilterCtx.getCooldown (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehTypesInSlotFilterCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehTypesInSlotFilterCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehTypesInSlotFilterCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehTypesInSlotFilterCtx.getSlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehTypesInSlotFilterCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehTypesInSlotFilterCtx.getVehTypes (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehTypesInSlotFilterCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehiclesInSlotFilterCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehiclesInSlotFilterCtx.getCooldown (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehiclesInSlotFilterCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehiclesInSlotFilterCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehiclesInSlotFilterCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehiclesInSlotFilterCtx.getSlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehiclesInSlotFilterCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehiclesInSlotFilterCtx.getVehicles (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ChangeVehiclesInSlotFilterCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.CreateBaseExternalUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.CreateBaseExternalUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.CreateBaseExternalUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.CreateBaseExternalUnitCtx.getRosterID (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.CreateBaseExternalUnitCtx — INHERITS → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.TimeoutCtx (Runtime class __bases__)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.JoinBaseExternalUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.JoinBaseExternalUnitCtx.callErrorCallback (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.JoinBaseExternalUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.JoinBaseExternalUnitCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.JoinBaseExternalUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.JoinBaseExternalUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.JoinBaseExternalUnitCtx — INHERITS → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.TimeoutCtx (Runtime class __bases__)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.addFlags (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.clearFlags (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.getCtrlTypeName (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.getEnityID (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.getFlags (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.getFlagsToStrings (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.hasFlags (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.isForced (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.removeFlags (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx.setForced (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.PrbCtrlRequestCtx — INHERITS → gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.SendInvitesExternalBattleUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.SendInvitesExternalBattleUnitCtx.getComment (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.SendInvitesExternalBattleUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.SendInvitesExternalBattleUnitCtx.getDatabaseIDs (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.SendInvitesExternalBattleUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.SendInvitesExternalBattleUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.SendInvitesExternalBattleUnitCtx — INHERITS → gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.StopPlayersMatchingBaseExternalUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.StopPlayersMatchingBaseExternalUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.StopPlayersMatchingBaseExternalUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.TimeoutCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.TimeoutCtx.callTimeoutCallback (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.TimeoutCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.UnitRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.UnitRequestCtx.getCooldown (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.UnitRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.UnitRequestCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.UnitRequestCtx — INHERITS → gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx._REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:46Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 47 relationships.

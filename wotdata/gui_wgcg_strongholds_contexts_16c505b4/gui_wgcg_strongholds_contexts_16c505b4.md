# gui.wgcg.strongholds.contexts runtime API

- Module: gui.wgcg.strongholds.contexts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:24Z
- Symbols: 132
- Resources: 0

## Runtime symbols

### gui.wgcg.strongholds.contexts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ClanRequestBaseCtx", 
    "CommonWebRequestCtx", 
    "DEFAULT_COOLDOWN", 
    "ReprInjector", 
    "SlotVehicleFiltersUpdateCtx", 
    "SoftException", 
    "StrongholdAssignCtx", 
    "StrongholdBattleQueueCtx", 
    "StrongholdChangeOpenedCtx", 
    "StrongholdEventGetFrozenVehiclesCtx", 
    "StrongholdEventUnfreezeVehicleCtx", 
    "StrongholdGiveLeadershipCtx", 
    "StrongholdInfoCtx", 
    "StrongholdJoinBattleCtx", 
    "StrongholdKickPlayerCtx", 
    "StrongholdLeaveCtx", 
    "StrongholdLeaveModeCtx", 
    "StrongholdMatchmakingInfoCtx", 
    "StrongholdRequestCtx", 
    "StrongholdSendInvitesCtx", 
    "StrongholdSetEquipmentCommanderCtx", 
    "StrongholdSetReadyCtx", 
    "StrongholdSetReserveCtx", 
    "StrongholdSetSlotVehicleTypeFilter", 
    "StrongholdSetSlotVehiclesFilter", 
    "StrongholdSetVehicleCtx", 
    "StrongholdStatisticsCtx", 
    "StrongholdStopPlayersMatchingCtx", 
    "StrongholdUnassignCtx", 
    "StrongholdUnsetReserveCtx", 
    "StrongholdUpdateCtx", 
    "WebRequestDataType", 
    "getAccountDatabaseID", 
    "items", 
    "makeTupleByDict", 
    "typing"
  ]
}

### gui.wgcg.strongholds.contexts.ClanRequestBaseCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getClanID", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.ClanRequestBaseCtx.getClanID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.ClanRequestBaseCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.ClanRequestBaseCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.ClanRequestBaseCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.ClanRequestBaseCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.ClanRequestBaseCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.ClanRequestBaseCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.ClanRequestBaseCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/contexts.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.CommonWebRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getOwnClanDbID", 
    "getCooldown", 
    "getDataObj", 
    "getDefDataObj", 
    "getFields", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.CommonWebRequestCtx._getOwnClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.CommonWebRequestCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.CommonWebRequestCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.CommonWebRequestCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.CommonWebRequestCtx.getFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.CommonWebRequestCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.CommonWebRequestCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.CommonWebRequestCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.CommonWebRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/contexts.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.DEFAULT_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.wgcg.strongholds.contexts.ReprInjector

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

### gui.wgcg.strongholds.contexts.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.ReprInjector", 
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

### gui.wgcg.strongholds.contexts.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.ReprInjector", 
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

### gui.wgcg.strongholds.contexts.SlotVehicleFiltersUpdateCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "fromPrbCtx", 
    "getCooldown", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.SlotVehicleFiltersUpdateCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.SlotVehicleFiltersUpdateCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "prbCtx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.SlotVehicleFiltersUpdateCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.SlotVehicleFiltersUpdateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.SlotVehicleFiltersUpdateCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.SlotVehicleFiltersUpdateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdAssignCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_StrongholdAssignCtx__isRemove", 
    "_StrongholdAssignCtx__pID", 
    "_StrongholdAssignCtx__slotIdx", 
    "fromPrbCtx", 
    "getPlayerID", 
    "getRequestType", 
    "getSlotIdx"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdAssignCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdAssignCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbCtx", 
      "unitMgrId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdAssignCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdAssignCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdAssignCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdAssignCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdAssignCtx.getSlotIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdAssignCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdBattleQueueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_StrongholdBattleQueueCtx__action", 
    "fromPrbCtx", 
    "getRequestType", 
    "isRequestToStart"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdBattleQueueCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdBattleQueueCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbCtx", 
      "unitMgrId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdBattleQueueCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdBattleQueueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdBattleQueueCtx.isRequestToStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdBattleQueueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdChangeOpenedCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_StrongholdChangeOpenedCtx__isOpened", 
    "fromPrbCtx", 
    "getRequestType", 
    "isOpened"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdChangeOpenedCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdChangeOpenedCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbCtx", 
      "unitMgrId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdChangeOpenedCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdChangeOpenedCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdChangeOpenedCtx.isOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdChangeOpenedCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdEventGetFrozenVehiclesCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdEventGetFrozenVehiclesCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdEventGetFrozenVehiclesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdEventGetFrozenVehiclesCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdEventGetFrozenVehiclesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdEventUnfreezeVehicleCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getRequestArgs", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdEventUnfreezeVehicleCtx.getRequestArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdEventUnfreezeVehicleCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdEventUnfreezeVehicleCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdEventUnfreezeVehicleCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdEventUnfreezeVehicleCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdEventUnfreezeVehicleCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdGiveLeadershipCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_StrongholdGiveLeadershipCtx__databaseID", 
    "_StrongholdGiveLeadershipCtx__pID", 
    "fromPrbCtx", 
    "getPlayerID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdGiveLeadershipCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdGiveLeadershipCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbCtx", 
      "unitMgrId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdGiveLeadershipCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdGiveLeadershipCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdGiveLeadershipCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdGiveLeadershipCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdInfoCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdInfoCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdInfoCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdInfoCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdInfoCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdJoinBattleCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fromPrbCtx", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdJoinBattleCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdJoinBattleCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "prbCtx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdJoinBattleCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdJoinBattleCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdKickPlayerCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_StrongholdKickPlayerCtx__pID", 
    "fromPrbCtx", 
    "getPlayerID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdKickPlayerCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdKickPlayerCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbCtx", 
      "unitMgrId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdKickPlayerCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdKickPlayerCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdKickPlayerCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdKickPlayerCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdLeaveCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fromPrbCtx", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdLeaveCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdLeaveCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbCtx", 
      "unitMgrId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdLeaveCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdLeaveCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdLeaveModeCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fromPrbCtx", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdLeaveModeCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdLeaveModeCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "prbCtx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdLeaveModeCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdLeaveModeCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdMatchmakingInfoCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fromPrbCtx", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdMatchmakingInfoCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdMatchmakingInfoCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "prbCtx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdMatchmakingInfoCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdMatchmakingInfoCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_StrongholdRequestCtx__unitMgrId", 
    "fromPrbCtx", 
    "getUnitMgrID", 
    "isAuthorizationRequired", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdRequestCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdRequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "prbCtx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdRequestCtx.getUnitMgrID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdRequestCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdRequestCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSendInvitesCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_StrongholdSendInvitesCtx__comment", 
    "_StrongholdSendInvitesCtx__databaseIDs", 
    "fromPrbCtx", 
    "getComment", 
    "getDatabaseIDs", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdSendInvitesCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSendInvitesCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbCtx", 
      "unitMgrId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSendInvitesCtx.getComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSendInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSendInvitesCtx.getDatabaseIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSendInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSendInvitesCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSendInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetEquipmentCommanderCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_StrongholdSetEquipmentCommanderCtx__pID", 
    "_StrongholdSetEquipmentCommanderCtx__role", 
    "fromPrbCtx", 
    "getPlayerID", 
    "getRequestType", 
    "getRole"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdSetEquipmentCommanderCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetEquipmentCommanderCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbCtx", 
      "unitMgrId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetEquipmentCommanderCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetEquipmentCommanderCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetEquipmentCommanderCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetEquipmentCommanderCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetEquipmentCommanderCtx.getRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetEquipmentCommanderCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetReadyCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_StrongholdSetReadyCtx__isReady", 
    "fromPrbCtx", 
    "getRequestType", 
    "isReady"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdSetReadyCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetReadyCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbCtx", 
      "unitMgrId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetReadyCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetReadyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetReadyCtx.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetReadyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetReserveCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_StrongholdSetReserveCtx__isRemove", 
    "_StrongholdSetReserveCtx__reserveID", 
    "fromPrbCtx", 
    "getIsRemove", 
    "getRequestType", 
    "getReserveID"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdSetReserveCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetReserveCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbCtx", 
      "unitMgrId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetReserveCtx.getIsRemove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetReserveCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetReserveCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetReserveCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetReserveCtx.getReserveID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetReserveCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetSlotVehicleTypeFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_StrongholdSetSlotVehicleTypeFilter__slotIdx", 
    "_StrongholdSetSlotVehicleTypeFilter__vehicleTypes", 
    "fromPrbCtx", 
    "getRequestType", 
    "getSlotIdx", 
    "getVehicleTypes"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdSetSlotVehicleTypeFilter.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetSlotVehicleTypeFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbCtx", 
      "unitMgrId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetSlotVehicleTypeFilter.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetSlotVehicleTypeFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetSlotVehicleTypeFilter.getSlotIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetSlotVehicleTypeFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetSlotVehicleTypeFilter.getVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetSlotVehicleTypeFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetSlotVehiclesFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_StrongholdSetSlotVehiclesFilter__slotIdx", 
    "_StrongholdSetSlotVehiclesFilter__vehicles", 
    "fromPrbCtx", 
    "getRequestType", 
    "getSlotIdx", 
    "getVehicles"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdSetSlotVehiclesFilter.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetSlotVehiclesFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbCtx", 
      "unitMgrId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetSlotVehiclesFilter.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetSlotVehiclesFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetSlotVehiclesFilter.getSlotIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetSlotVehiclesFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetSlotVehiclesFilter.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetSlotVehiclesFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetVehicleCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_StrongholdSetVehicleCtx__vehTypeCD", 
    "fromPrbCtx", 
    "getRequestType", 
    "getVehTypeCD"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdSetVehicleCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetVehicleCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbCtx", 
      "unitMgrId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetVehicleCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetVehicleCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdSetVehicleCtx.getVehTypeCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdSetVehicleCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.clan.contexts.ClanRequestBaseCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx.getDataObj

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx.getDefDataObj

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdStopPlayersMatchingCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fromPrbCtx", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdStopPlayersMatchingCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdStopPlayersMatchingCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbCtx", 
      "unitMgrId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdStopPlayersMatchingCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdStopPlayersMatchingCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdUnassignCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_StrongholdUnassignCtx__isRemove", 
    "_StrongholdUnassignCtx__pID", 
    "fromPrbCtx", 
    "getPlayerID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdUnassignCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdUnassignCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbCtx", 
      "unitMgrId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdUnassignCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdUnassignCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdUnassignCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdUnassignCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdUnsetReserveCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_StrongholdUnsetReserveCtx__isRemove", 
    "_StrongholdUnsetReserveCtx__reserveID", 
    "fromPrbCtx", 
    "getIsRemove", 
    "getRequestType", 
    "getReserveID"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdUnsetReserveCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdUnsetReserveCtx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbCtx", 
      "unitMgrId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdUnsetReserveCtx.getIsRemove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdUnsetReserveCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdUnsetReserveCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdUnsetReserveCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdUnsetReserveCtx.getReserveID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdUnsetReserveCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdUpdateCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_StrongholdUpdateCtx__rev", 
    "fromPrbCtx", 
    "getCooldown", 
    "getRequestType", 
    "getRev"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.wgcg.strongholds.contexts.StrongholdUpdateCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdUpdateCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "prbCtx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdUpdateCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdUpdateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdUpdateCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdUpdateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.StrongholdUpdateCtx.getRev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.strongholds.contexts.StrongholdUpdateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/strongholds/contexts.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.WebRequestDataType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 121, 
  "attribute_names": [
    "ACCEPT_APPLICATION", 
    "ACCEPT_INVITE", 
    "ACCOUNT_APPLICATIONS_COUNT", 
    "ACCOUNT_INVITES", 
    "AGATE_GET_INVENTORY_ENTITLEMENTS_V5", 
    "AGATE_INVENTORY_ENTITLEMENTS", 
    "CLANS_INFO", 
    "CLAN_ACCOUNTS", 
    "CLAN_APPLICATIONS", 
    "CLAN_FAVOURITE_ATTRS", 
    "CLAN_GLOBAL_MAP_STATS", 
    "CLAN_GM_FRONTS", 
    "CLAN_INFO", 
    "CLAN_INVITATIONS_COUNT", 
    "CLAN_INVITES", 
    "CLAN_MEMBERS", 
    "CLAN_MEMBERS_RATING", 
    "CLAN_PROVINCES", 
    "CLAN_RATINGS", 
    "CLAN_SUPPLY_CLAIM_QUESTS_REWARDS", 
    "CLAN_SUPPLY_GET_PROGRESSION_PROGRESS", 
    "CLAN_SUPPLY_GET_PROGRESSION_SETTINGS", 
    "CLAN_SUPPLY_GET_QUESTS", 
    "CLAN_SUPPLY_GET_SETTINGS", 
    "CLAN_SUPPLY_POST_QUESTS", 
    "CLAN_SUPPLY_PURCHASE_PROGRESSION_STAGE", 
    "CRAFTMACHINE_MODULES_INFO", 
    "CREATE_APPLICATIONS", 
    "CREATE_INVITES", 
    "DECLINE_APPLICATION", 
    "DECLINE_INVITE", 
    "DECLINE_INVITES", 
    "DELETE_BEST_FRIEND", 
    "EVENT_BOARDS_GET_EVENTS_DATA", 
    "EVENT_BOARDS_GET_HANGAR_FLAG", 
    "EVENT_BOARDS_GET_LEADERBOARD", 
    "EVENT_BOARDS_GET_MY_EVENT_TOP", 
    "EVENT_BOARDS_GET_MY_LEADERBOARD_POSITION", 
    "EVENT_BOARDS_GET_PLAYER_DATA", 
    "EVENT_BOARDS_GET_PLAYER_PROGRESSION", 
    "EVENT_BOARDS_JOIN_EVENT", 
    "EVENT_BOARDS_LEAVE_EVENT", 
    "FRIEND_LIST", 
    "FRIEND_STATE", 
    "GET_ACCOUNT_APPLICATIONS", 
    "GET_RECOMMENDED_CLANS", 
    "GIFT_SYSTEM_POST_GIFT", 
    "GIFT_SYSTEM_STATE", 
    "HOF_USER_EXCLUDE", 
    "HOF_USER_INFO", 
    "HOF_USER_RESTORE", 
    "INGAME_TOURNAMENT_GET_DATA", 
    "LOGIN", 
    "LOGOUT", 
    "MAPBOX_PROGRESSION", 
    "MAPBOX_SURVEY_COMPLETE", 
    "MAPBOX_SURVEY_URL", 
    "PING", 
    "PLATFORM_FETCH_PRODUCT_LIST", 
    "PLATFORM_GET_USER_SUBSCRIPTIONS", 
    "POST_GATHER_FRIEND_NY_RESOURCES", 
    "PROMO_GET_TEASER", 
    "PROMO_GET_UNREAD", 
    "PROMO_SEND_LOG", 
    "PROMO_TEASER_SHOWN", 
    "PUT_BEST_FRIEND", 
    "RANKED_LEAGUE_POSITION", 
    "RANKED_YEAR_POSITION", 
    "SEARCH_CLANS", 
    "SPA_GET_ACCOUNT_ATTRIBUTE", 
    "STRONGHOLD_ASSIGN", 
    "STRONGHOLD_BATTLE_QUEUE", 
    "STRONGHOLD_CHANGE_OPENED", 
    "STRONGHOLD_EVENT_CLAN_INFO", 
    "STRONGHOLD_EVENT_GET_FROZEN_VEHICLES", 
    "STRONGHOLD_EVENT_SETTINGS", 
    "STRONGHOLD_EVENT_UNFREEZE_VEHICLE", 
    "STRONGHOLD_GIVE_LEADERSHIP", 
    "STRONGHOLD_INFO", 
    "STRONGHOLD_JOIN_BATTLE", 
    "STRONGHOLD_KICK", 
    "STRONGHOLD_LEAVE", 
    "STRONGHOLD_LEAVE_MODE", 
    "STRONGHOLD_MATCHMAKING_INFO", 
    "STRONGHOLD_SEND_INVITE", 
    "STRONGHOLD_SET_EQUIPMENT_COMMANDER", 
    "STRONGHOLD_SET_PLAYER_STATE", 
    "STRONGHOLD_SET_RESERVE", 
    "STRONGHOLD_SET_SLOT_VEHICLES_FILTER", 
    "STRONGHOLD_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "STRONGHOLD_SET_VEHICLE", 
    "STRONGHOLD_SLOT_VEHICLE_FILTERS_UPDATE", 
    "STRONGHOLD_STATISTICS", 
    "STRONGHOLD_STOP_PLAYERS_MATCHING", 
    "STRONGHOLD_TAKE_LEADERSHIP", 
    "STRONGHOLD_UNASSIGN", 
    "STRONGHOLD_UNSET_RESERVE", 
    "STRONGHOLD_UPDATE", 
    "TOURNAMENT_ASSIGN", 
    "TOURNAMENT_BATTLE_QUEUE", 
    "TOURNAMENT_CHANGE_OPENED", 
    "TOURNAMENT_GIVE_LEADERSHIP", 
    "TOURNAMENT_JOIN_BATTLE", 
    "TOURNAMENT_KICK", 
    "TOURNAMENT_LEAVE", 
    "TOURNAMENT_LEAVE_MODE", 
    "TOURNAMENT_MATCHMAKING_INFO", 
    "TOURNAMENT_SEND_INVITE", 
    "TOURNAMENT_SET_PLAYER_STATE", 
    "TOURNAMENT_SET_SLOT_VEHICLES_FILTER", 
    "TOURNAMENT_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "TOURNAMENT_SET_VEHICLE", 
    "TOURNAMENT_SLOT_VEHICLE_FILTERS_UPDATE", 
    "TOURNAMENT_STOP_PLAYERS_MATCHING", 
    "TOURNAMENT_TAKE_LEADERSHIP", 
    "TOURNAMENT_UPDATE", 
    "UI_LOGGING_SESSION", 
    "W2GT_DATA", 
    "WOTLDA_GET_LOADOUTS", 
    "WOT_SHOP_BUY_STOREFRONT_PRODUCT", 
    "WOT_SHOP_GET_STOREFRONT_PRODUCTS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.wgcg.strongholds.contexts.getAccountDatabaseID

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
    "filename": "scripts/client/account_helpers/__init__.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.strongholds.contexts.makeTupleByDict

- Kind: function
- Signature: (ntClass, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ntClass", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 33, 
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

- gui.wgcg.strongholds.contexts.ClanRequestBaseCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.ClanRequestBaseCtx.getClanID (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.ClanRequestBaseCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.ClanRequestBaseCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.ClanRequestBaseCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.ClanRequestBaseCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.ClanRequestBaseCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.ClanRequestBaseCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.ClanRequestBaseCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.CommonWebRequestCtx._getOwnClanDbID (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.CommonWebRequestCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.CommonWebRequestCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.CommonWebRequestCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.CommonWebRequestCtx.getFields (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.CommonWebRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.CommonWebRequestCtx.isCaching (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.CommonWebRequestCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.CommonWebRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.CommonWebRequestCtx — INHERITS → gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.ReprInjector — DECLARES_METHOD → gui.wgcg.strongholds.contexts.ReprInjector.simple (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.ReprInjector — DECLARES_METHOD → gui.wgcg.strongholds.contexts.ReprInjector.withParent (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.SlotVehicleFiltersUpdateCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.SlotVehicleFiltersUpdateCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.SlotVehicleFiltersUpdateCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.SlotVehicleFiltersUpdateCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.SlotVehicleFiltersUpdateCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.SlotVehicleFiltersUpdateCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.SlotVehicleFiltersUpdateCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdAssignCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdAssignCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdAssignCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdAssignCtx.getPlayerID (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdAssignCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdAssignCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdAssignCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdAssignCtx.getSlotIdx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdAssignCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdBattleQueueCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdBattleQueueCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdBattleQueueCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdBattleQueueCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdBattleQueueCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdBattleQueueCtx.isRequestToStart (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdBattleQueueCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdChangeOpenedCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdChangeOpenedCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdChangeOpenedCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdChangeOpenedCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdChangeOpenedCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdChangeOpenedCtx.isOpened (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdChangeOpenedCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdEventGetFrozenVehiclesCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdEventGetFrozenVehiclesCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdEventGetFrozenVehiclesCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdEventGetFrozenVehiclesCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdEventGetFrozenVehiclesCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdEventUnfreezeVehicleCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdEventUnfreezeVehicleCtx.getRequestArgs (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdEventUnfreezeVehicleCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdEventUnfreezeVehicleCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdEventUnfreezeVehicleCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdEventUnfreezeVehicleCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdEventUnfreezeVehicleCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdGiveLeadershipCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdGiveLeadershipCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdGiveLeadershipCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdGiveLeadershipCtx.getPlayerID (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdGiveLeadershipCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdGiveLeadershipCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdGiveLeadershipCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdInfoCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdInfoCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdInfoCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdInfoCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdInfoCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdInfoCtx — INHERITS → gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdJoinBattleCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdJoinBattleCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdJoinBattleCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdJoinBattleCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdJoinBattleCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdKickPlayerCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdKickPlayerCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdKickPlayerCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdKickPlayerCtx.getPlayerID (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdKickPlayerCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdKickPlayerCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdKickPlayerCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdLeaveCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdLeaveCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdLeaveCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdLeaveCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdLeaveCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdLeaveModeCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdLeaveModeCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdLeaveModeCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdLeaveModeCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdLeaveModeCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdMatchmakingInfoCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdMatchmakingInfoCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdMatchmakingInfoCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdMatchmakingInfoCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdMatchmakingInfoCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdRequestCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdRequestCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdRequestCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdRequestCtx.getUnitMgrID (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdRequestCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdRequestCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdRequestCtx — INHERITS → gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdSendInvitesCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSendInvitesCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSendInvitesCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSendInvitesCtx.getComment (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSendInvitesCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSendInvitesCtx.getDatabaseIDs (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSendInvitesCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSendInvitesCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSendInvitesCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdSetEquipmentCommanderCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetEquipmentCommanderCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetEquipmentCommanderCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetEquipmentCommanderCtx.getPlayerID (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetEquipmentCommanderCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetEquipmentCommanderCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetEquipmentCommanderCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetEquipmentCommanderCtx.getRole (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetEquipmentCommanderCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdSetReadyCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetReadyCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetReadyCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetReadyCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetReadyCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetReadyCtx.isReady (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetReadyCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdSetReserveCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetReserveCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetReserveCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetReserveCtx.getIsRemove (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetReserveCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetReserveCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetReserveCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetReserveCtx.getReserveID (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetReserveCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdSetSlotVehicleTypeFilter — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetSlotVehicleTypeFilter.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetSlotVehicleTypeFilter — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetSlotVehicleTypeFilter.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetSlotVehicleTypeFilter — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetSlotVehicleTypeFilter.getSlotIdx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetSlotVehicleTypeFilter — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetSlotVehicleTypeFilter.getVehicleTypes (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetSlotVehicleTypeFilter — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdSetSlotVehiclesFilter — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetSlotVehiclesFilter.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetSlotVehiclesFilter — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetSlotVehiclesFilter.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetSlotVehiclesFilter — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetSlotVehiclesFilter.getSlotIdx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetSlotVehiclesFilter — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetSlotVehiclesFilter.getVehicles (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetSlotVehiclesFilter — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdSetVehicleCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetVehicleCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetVehicleCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetVehicleCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetVehicleCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdSetVehicleCtx.getVehTypeCD (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdSetVehicleCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx.getDataObj (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx.getDefDataObj (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx.isCaching (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdStatisticsCtx — INHERITS → gui.wgcg.clan.contexts.ClanRequestBaseCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdStopPlayersMatchingCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdStopPlayersMatchingCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdStopPlayersMatchingCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdStopPlayersMatchingCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdStopPlayersMatchingCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdUnassignCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdUnassignCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdUnassignCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdUnassignCtx.getPlayerID (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdUnassignCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdUnassignCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdUnassignCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdUnsetReserveCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdUnsetReserveCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdUnsetReserveCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdUnsetReserveCtx.getIsRemove (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdUnsetReserveCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdUnsetReserveCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdUnsetReserveCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdUnsetReserveCtx.getReserveID (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdUnsetReserveCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.StrongholdUpdateCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdUpdateCtx.fromPrbCtx (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdUpdateCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdUpdateCtx.getCooldown (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdUpdateCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdUpdateCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdUpdateCtx — DECLARES_METHOD → gui.wgcg.strongholds.contexts.StrongholdUpdateCtx.getRev (Runtime class dictionary)
- gui.wgcg.strongholds.contexts.StrongholdUpdateCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.wgcg.strongholds.contexts.WebRequestDataType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.strongholds.contexts — IMPORTS → gui.clans.items (Runtime module namespace reference)
- gui.wgcg.strongholds.contexts — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:24Z | runtime_introspection | Read-only REPL inventory: 132 symbols and 130 relationships.

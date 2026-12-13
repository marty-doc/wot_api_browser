# gui.prb_control.entities.stronghold.unit.requester runtime API

- Module: gui.prb_control.entities.stronghold.unit.requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:58Z
- Symbols: 134
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.stronghold.unit.requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "IUnitRequestProcessor", 
    "IWebController", 
    "LOG_ERROR", 
    "PrbCtrlRequestCtx", 
    "SoftException", 
    "StrongholdAssignCtx", 
    "StrongholdBattleQueueCtx", 
    "StrongholdChangeOpenedCtx", 
    "StrongholdGiveLeadershipCtx", 
    "StrongholdJoinBattleCtx", 
    "StrongholdKickPlayerCtx", 
    "StrongholdLeaveCtx", 
    "StrongholdMatchmakingInfoCtx", 
    "StrongholdSendInvitesCtx", 
    "StrongholdSetEquipmentCommanderCtx", 
    "StrongholdSetReadyCtx", 
    "StrongholdSetReserveCtx", 
    "StrongholdSetSlotVehicleTypeFilter", 
    "StrongholdSetSlotVehiclesFilter", 
    "StrongholdSetVehicleCtx", 
    "StrongholdStopPlayersMatchingCtx", 
    "StrongholdUnassignCtx", 
    "StrongholdUnitRequestProcessor", 
    "StrongholdUnsetReserveCtx", 
    "adisp_process", 
    "dependency", 
    "prb_getters", 
    "settings", 
    "typing"
  ]
}

### gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "doRawRequest", 
    "doRequest", 
    "doRequestChain", 
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.doRawRequest

- Kind: method
- Signature: (self, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor"
}

### gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.doRequest

- Kind: method
- Signature: (self, ctx, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor"
}

### gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.doRequestChain

- Kind: method
- Signature: (self, ctx, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor"
}

### gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor"
}

### gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

### gui.prb_control.entities.stronghold.unit.requester.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.addFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.clearFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getCtrlType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getCtrlTypeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getEnityID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getFlagsToStrings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.hasFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.isForced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.removeFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.setForced

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx.getSlotIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx.isRequestToStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx.isOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fromPrbCtx", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fromPrbCtx", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fromPrbCtx", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx.getComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx.getDatabaseIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx.getRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx.getIsRemove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx.getReserveID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter.getSlotIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter.getVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter.getSlotIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx.getVehTypeCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fromPrbCtx", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_sendNextRequest", 
    "_sendRequest", 
    "clansCtrl", 
    "doRawRequest", 
    "doRequest", 
    "doRequestChain", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.requester.IUnitRequestProcessor"
  ]
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor._sendNextRequest

- Kind: method
- Signature: (self, ctx, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor._sendRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.doRawRequest

- Kind: method
- Signature: (self, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.doRequest

- Kind: method
- Signature: (self, ctx, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.doRequestChain

- Kind: method
- Signature: (self, ctx, chain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx.fromPrbCtx

- Kind: method
- Signature: (cls, prbCtx, unitMgrId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx.getIsRemove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx.getReserveID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx"
}

### gui.prb_control.entities.stronghold.unit.requester.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.doRawRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.doRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.doRequestChain (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.fini (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.init (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.addListener (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.changeState (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.fini (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.getAccountProfile (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.getClanCommonData (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.getClanDbID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.getClanDossier (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.getLimits (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.getStateID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.getWebRequester (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.init (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.invalidate (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.isAvailable (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.isLoggedOn (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.login (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.onStateUpdated (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.removeListener (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.requestUsers (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.resyncLogin (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.sendRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.start (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.stop (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — DECLARES_PROPERTY → gui.prb_control.entities.stronghold.unit.requester.IWebController.isStarted (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.requester.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.addFlags (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.clearFlags (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getCtrlTypeName (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getEnityID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getFlags (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getFlagsToStrings (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.hasFlags (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.isForced (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.removeFlags (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.setForced (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx — INHERITS → gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx.getSlotIdx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx.isRequestToStart (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx.isOpened (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx.getComment (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx.getDatabaseIDs (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx.getRole (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx.isReady (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx.getIsRemove (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx.getReserveID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter.getSlotIdx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter.getVehicleTypes (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter.getSlotIdx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter.getVehicles (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx.getVehTypeCD (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor._sendNextRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor._sendRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.doRawRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.doRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.doRequestChain (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.fini (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.init (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor — INHERITS → gui.prb_control.entities.base.requester.IUnitRequestProcessor (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx.getIsRemove (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx.getReserveID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx — INHERITS → gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.requester — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.requester — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.requester — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:58Z | runtime_introspection | Read-only REPL inventory: 134 symbols and 135 relationships.

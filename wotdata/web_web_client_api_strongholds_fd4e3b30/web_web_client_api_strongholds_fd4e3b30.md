# web.web_client_api.strongholds runtime API

- Module: web.web_client_api.strongholds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:43Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### web.web_client_api.strongholds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "CreateBaseExternalUnitCtx", 
    "DialogsInterface", 
    "Field", 
    "IConnectionManager", 
    "IItemsCache", 
    "IReloginController", 
    "JOIN_FAILURE", 
    "JoinBaseExternalUnitCtx", 
    "LOG_CURRENT_EXCEPTION", 
    "LeavePrbAction", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PrbAction", 
    "SM_TYPE", 
    "StrongholdsWebApi", 
    "W2CSchema", 
    "_GetReserveParamsSchema", 
    "_StrongholdsJoinBattleSchema", 
    "_logger", 
    "absolute_import", 
    "actions", 
    "adisp_process", 
    "dependency", 
    "formatters", 
    "g_prbLoader", 
    "logging", 
    "long", 
    "messages", 
    "params_helper", 
    "partial", 
    "pushMessage", 
    "w2c", 
    "w2capi"
  ]
}

### web.web_client_api.strongholds.CreateBaseExternalUnitCtx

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

### web.web_client_api.strongholds.CreateBaseExternalUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.CreateBaseExternalUnitCtx", 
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

### web.web_client_api.strongholds.CreateBaseExternalUnitCtx.getRosterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.CreateBaseExternalUnitCtx", 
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

### web.web_client_api.strongholds.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.strongholds.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.strongholds.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

### web.web_client_api.strongholds.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

### web.web_client_api.strongholds.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

### web.web_client_api.strongholds.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

### web.web_client_api.strongholds.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

### web.web_client_api.strongholds.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

### web.web_client_api.strongholds.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

### web.web_client_api.strongholds.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

### web.web_client_api.strongholds.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

### web.web_client_api.strongholds.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

### web.web_client_api.strongholds.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

### web.web_client_api.strongholds.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### web.web_client_api.strongholds.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IItemsCache"
}

### web.web_client_api.strongholds.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IItemsCache"
}

### web.web_client_api.strongholds.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IItemsCache"
}

### web.web_client_api.strongholds.IReloginController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "doRelogin", 
    "isActive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### web.web_client_api.strongholds.IReloginController.doRelogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.IReloginController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "onStoppedHandler", 
      "extraChainSteps"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.IReloginController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IReloginController"
}

### web.web_client_api.strongholds.JOIN_FAILURE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ACCOUNT_LOCK", 
    "CANNOT_CREATE", 
    "COOLDOWN", 
    "EVENT_DISABLED", 
    "FORBIDDEN_IN_THIS_REGION", 
    "NOT_ENOUGH_VEHICLES", 
    "NOT_FOUND", 
    "PRIVACY", 
    "QUEUE_FAILURE", 
    "QUEUE_FORBIDDEN", 
    "QUEUE_FULL", 
    "TEAM_IS_FULL", 
    "TIME_OUT", 
    "WRONG_ACCOUNT_TYPE", 
    "WRONG_ARENA_STATE", 
    "WRONG_ARGS", 
    "WRONG_PERIPHERY_ID", 
    "WRONG_VEHICLE", 
    "WRONG_VEHICLE_LVL"
  ], 
  "bases": []
}

### web.web_client_api.strongholds.JoinBaseExternalUnitCtx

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

### web.web_client_api.strongholds.JoinBaseExternalUnitCtx.callErrorCallback

- Kind: method
- Signature: (self, errorData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.JoinBaseExternalUnitCtx", 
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

### web.web_client_api.strongholds.JoinBaseExternalUnitCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.JoinBaseExternalUnitCtx", 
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

### web.web_client_api.strongholds.JoinBaseExternalUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.JoinBaseExternalUnitCtx", 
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

### web.web_client_api.strongholds.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.LeavePrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ignoreConfirmation", 
    "isExit", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.strongholds.PREBATTLE_ACTION_NAME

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

### web.web_client_api.strongholds.PREBATTLE_TYPE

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

### web.web_client_api.strongholds.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.strongholds.StrongholdsWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_StrongholdsWebApi__connectionMgr", 
    "_StrongholdsWebApi__itemsCache", 
    "getAvailablePeripheries", 
    "getHandlers", 
    "getReserveParams", 
    "handleBattleChosen", 
    "handleJoinBattle", 
    "handleLeaveMode", 
    "handleOpenList", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.strongholds.StrongholdsWebApi.getAvailablePeripheries

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.StrongholdsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.strongholds.StrongholdsWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.StrongholdsWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.StrongholdsWebApi.getReserveParams

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.StrongholdsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.strongholds.StrongholdsWebApi.handleBattleChosen

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.StrongholdsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.strongholds.StrongholdsWebApi.handleJoinBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.StrongholdsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.strongholds.StrongholdsWebApi.handleLeaveMode

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.StrongholdsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.strongholds.StrongholdsWebApi.handleOpenList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.strongholds.StrongholdsWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.strongholds.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.strongholds._GetReserveParamsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "reserve_intCDs"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.strongholds._StrongholdsJoinBattleSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "periphery_id", 
    "unit_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.strongholds._logger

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

### web.web_client_api.strongholds.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.strongholds.partial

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

### web.web_client_api.strongholds.pushMessage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "text", 
      "type", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:enumerations.EnumItem>", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/SystemMessages.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "schema", 
      "name", 
      "finiHandlerName"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.strongholds.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "key", 
      "finiHandlerName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 383, 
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

- web.web_client_api.strongholds.CreateBaseExternalUnitCtx — DECLARES_METHOD → web.web_client_api.strongholds.CreateBaseExternalUnitCtx.getRequestType (Runtime class dictionary)
- web.web_client_api.strongholds.CreateBaseExternalUnitCtx — DECLARES_METHOD → web.web_client_api.strongholds.CreateBaseExternalUnitCtx.getRosterID (Runtime class dictionary)
- web.web_client_api.strongholds.CreateBaseExternalUnitCtx — INHERITS → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.TimeoutCtx (Runtime class __bases__)
- web.web_client_api.strongholds.Field — DECLARES_METHOD → web.web_client_api.strongholds.Field.hasType (Runtime class dictionary)
- web.web_client_api.strongholds.Field — DECLARES_METHOD → web.web_client_api.strongholds.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.strongholds.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_METHOD → web.web_client_api.strongholds.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_METHOD → web.web_client_api.strongholds.IConnectionManager.disconnect (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_METHOD → web.web_client_api.strongholds.IConnectionManager.initiateConnection (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_METHOD → web.web_client_api.strongholds.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_METHOD → web.web_client_api.strongholds.IConnectionManager.isConnected (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_METHOD → web.web_client_api.strongholds.IConnectionManager.isDisconnected (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_METHOD → web.web_client_api.strongholds.IConnectionManager.isStandalone (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_METHOD → web.web_client_api.strongholds.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_METHOD → web.web_client_api.strongholds.IConnectionManager.setLastLogin (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_METHOD → web.web_client_api.strongholds.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_METHOD → web.web_client_api.strongholds.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.strongholds.IConnectionManager.areaID (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.strongholds.IConnectionManager.availableHosts (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.strongholds.IConnectionManager.connectionMethod (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.strongholds.IConnectionManager.databaseID (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.strongholds.IConnectionManager.lastLoginName (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.strongholds.IConnectionManager.loginName (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.strongholds.IConnectionManager.peripheryID (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.strongholds.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.strongholds.IConnectionManager.serverUserName (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.strongholds.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager — DECLARES_PROPERTY → web.web_client_api.strongholds.IConnectionManager.url (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.strongholds.IItemsCache — DECLARES_METHOD → web.web_client_api.strongholds.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.strongholds.IItemsCache — DECLARES_METHOD → web.web_client_api.strongholds.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.strongholds.IItemsCache — DECLARES_METHOD → web.web_client_api.strongholds.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.strongholds.IItemsCache — DECLARES_METHOD → web.web_client_api.strongholds.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.strongholds.IItemsCache — DECLARES_PROPERTY → web.web_client_api.strongholds.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.strongholds.IItemsCache — DECLARES_PROPERTY → web.web_client_api.strongholds.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.strongholds.IItemsCache — DECLARES_PROPERTY → web.web_client_api.strongholds.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.strongholds.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.strongholds.IReloginController — DECLARES_METHOD → web.web_client_api.strongholds.IReloginController.doRelogin (Runtime class dictionary)
- web.web_client_api.strongholds.IReloginController — DECLARES_PROPERTY → web.web_client_api.strongholds.IReloginController.isActive (Runtime property descriptor)
- web.web_client_api.strongholds.IReloginController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.strongholds.JoinBaseExternalUnitCtx — DECLARES_METHOD → web.web_client_api.strongholds.JoinBaseExternalUnitCtx.callErrorCallback (Runtime class dictionary)
- web.web_client_api.strongholds.JoinBaseExternalUnitCtx — DECLARES_METHOD → web.web_client_api.strongholds.JoinBaseExternalUnitCtx.getID (Runtime class dictionary)
- web.web_client_api.strongholds.JoinBaseExternalUnitCtx — DECLARES_METHOD → web.web_client_api.strongholds.JoinBaseExternalUnitCtx.getRequestType (Runtime class dictionary)
- web.web_client_api.strongholds.JoinBaseExternalUnitCtx — INHERITS → gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.TimeoutCtx (Runtime class __bases__)
- web.web_client_api.strongholds.LeavePrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.strongholds.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.strongholds.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.strongholds.StrongholdsWebApi — DECLARES_METHOD → web.web_client_api.strongholds.StrongholdsWebApi.getAvailablePeripheries (Runtime class dictionary)
- web.web_client_api.strongholds.StrongholdsWebApi — DECLARES_METHOD → web.web_client_api.strongholds.StrongholdsWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.strongholds.StrongholdsWebApi — DECLARES_METHOD → web.web_client_api.strongholds.StrongholdsWebApi.getReserveParams (Runtime class dictionary)
- web.web_client_api.strongholds.StrongholdsWebApi — DECLARES_METHOD → web.web_client_api.strongholds.StrongholdsWebApi.handleBattleChosen (Runtime class dictionary)
- web.web_client_api.strongholds.StrongholdsWebApi — DECLARES_METHOD → web.web_client_api.strongholds.StrongholdsWebApi.handleJoinBattle (Runtime class dictionary)
- web.web_client_api.strongholds.StrongholdsWebApi — DECLARES_METHOD → web.web_client_api.strongholds.StrongholdsWebApi.handleLeaveMode (Runtime class dictionary)
- web.web_client_api.strongholds.StrongholdsWebApi — DECLARES_METHOD → web.web_client_api.strongholds.StrongholdsWebApi.handleOpenList (Runtime class dictionary)
- web.web_client_api.strongholds.StrongholdsWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.strongholds.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.strongholds._GetReserveParamsSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.strongholds._StrongholdsJoinBattleSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.strongholds.long — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.strongholds.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.strongholds — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- web.web_client_api.strongholds — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- web.web_client_api.strongholds — IMPORTS → gui.prb_control.formatters.messages (Runtime module namespace reference)
- web.web_client_api.strongholds — IMPORTS → gui.shared.actions (Runtime module namespace reference)
- web.web_client_api.strongholds — IMPORTS → gui.shared.items_parameters.formatters (Runtime module namespace reference)
- web.web_client_api.strongholds — IMPORTS → gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- web.web_client_api.strongholds — IMPORTS → helpers.dependency (Runtime module namespace reference)
- web.web_client_api.strongholds — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:43Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 68 relationships.

# gui.wgcg.external_battle_handlers runtime API

- Module: gui.wgcg.external_battle_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:00Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### gui.wgcg.external_battle_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BaseExternalBattleUnitRequestHandlers", 
    "ExternalBattleStorageName", 
    "IConnectionManager", 
    "RequestHandlers", 
    "WebRequestDataType", 
    "dependency", 
    "partial"
  ]
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_BaseExternalBattleUnitRequestHandlers__assign", 
    "_BaseExternalBattleUnitRequestHandlers__battleQueue", 
    "_BaseExternalBattleUnitRequestHandlers__changeOpened", 
    "_BaseExternalBattleUnitRequestHandlers__getExternalBattleUnitStatistics", 
    "_BaseExternalBattleUnitRequestHandlers__getFrozenVehicles", 
    "_BaseExternalBattleUnitRequestHandlers__getPeripheryIDStr", 
    "_BaseExternalBattleUnitRequestHandlers__getSlotVehicleFilters", 
    "_BaseExternalBattleUnitRequestHandlers__giveLeadership", 
    "_BaseExternalBattleUnitRequestHandlers__joinBattle", 
    "_BaseExternalBattleUnitRequestHandlers__kick", 
    "_BaseExternalBattleUnitRequestHandlers__leave", 
    "_BaseExternalBattleUnitRequestHandlers__leaveMode", 
    "_BaseExternalBattleUnitRequestHandlers__matchmakingInfo", 
    "_BaseExternalBattleUnitRequestHandlers__sendInvite", 
    "_BaseExternalBattleUnitRequestHandlers__setEquipmentCommander", 
    "_BaseExternalBattleUnitRequestHandlers__setPlayerState", 
    "_BaseExternalBattleUnitRequestHandlers__setReserve", 
    "_BaseExternalBattleUnitRequestHandlers__setSlotVehicleTypeFilter", 
    "_BaseExternalBattleUnitRequestHandlers__setSlotVehiclesFilter", 
    "_BaseExternalBattleUnitRequestHandlers__setVehicle", 
    "_BaseExternalBattleUnitRequestHandlers__stopPlayersMatching", 
    "_BaseExternalBattleUnitRequestHandlers__takeLeadership", 
    "_BaseExternalBattleUnitRequestHandlers__unassign", 
    "_BaseExternalBattleUnitRequestHandlers__unfreezeVehicle", 
    "_BaseExternalBattleUnitRequestHandlers__unsetReserve", 
    "_BaseExternalBattleUnitRequestHandlers__updateExternalBattleBase", 
    "connectionMgr", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__assign

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__battleQueue

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__changeOpened

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getExternalBattleUnitStatistics

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getFrozenVehicles

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getPeripheryIDStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getSlotVehicleFilters

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__giveLeadership

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__joinBattle

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__kick

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__leave

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__leaveMode

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__matchmakingInfo

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__sendInvite

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setEquipmentCommander

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setPlayerState

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setReserve

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setSlotVehicleTypeFilter

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setSlotVehiclesFilter

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setVehicle

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__stopPlayersMatching

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__takeLeadership

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unassign

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unfreezeVehicle

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unsetReserve

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__updateExternalBattleBase

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "api", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 15, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/external_battle_handlers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.external_battle_handlers.ExternalBattleStorageName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "STRONGHOLD", 
    "TOURNAMENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.wgcg.external_battle_handlers.IConnectionManager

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

### gui.wgcg.external_battle_handlers.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

### gui.wgcg.external_battle_handlers.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

### gui.wgcg.external_battle_handlers.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager", 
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

### gui.wgcg.external_battle_handlers.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

### gui.wgcg.external_battle_handlers.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

### gui.wgcg.external_battle_handlers.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager", 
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

### gui.wgcg.external_battle_handlers.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager", 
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

### gui.wgcg.external_battle_handlers.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager", 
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

### gui.wgcg.external_battle_handlers.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager", 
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

### gui.wgcg.external_battle_handlers.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager", 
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

### gui.wgcg.external_battle_handlers.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager", 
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

### gui.wgcg.external_battle_handlers.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

### gui.wgcg.external_battle_handlers.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

### gui.wgcg.external_battle_handlers.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

### gui.wgcg.external_battle_handlers.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

### gui.wgcg.external_battle_handlers.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

### gui.wgcg.external_battle_handlers.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

### gui.wgcg.external_battle_handlers.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager", 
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

### gui.wgcg.external_battle_handlers.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager", 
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

### gui.wgcg.external_battle_handlers.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager", 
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

### gui.wgcg.external_battle_handlers.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager", 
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

### gui.wgcg.external_battle_handlers.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

### gui.wgcg.external_battle_handlers.RequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.external_battle_handlers.WebRequestDataType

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

### gui.wgcg.external_battle_handlers.partial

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

- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__assign (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__battleQueue (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__changeOpened (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getExternalBattleUnitStatistics (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getFrozenVehicles (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getPeripheryIDStr (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getSlotVehicleFilters (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__giveLeadership (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__joinBattle (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__kick (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__leave (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__leaveMode (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__matchmakingInfo (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__sendInvite (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setEquipmentCommander (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setPlayerState (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setReserve (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setSlotVehicleTypeFilter (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setSlotVehiclesFilter (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setVehicle (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__stopPlayersMatching (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__takeLeadership (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unassign (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unfreezeVehicle (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unsetReserve (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__updateExternalBattleBase (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.external_battle_handlers.ExternalBattleStorageName — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_METHOD → gui.wgcg.external_battle_handlers.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_METHOD → gui.wgcg.external_battle_handlers.IConnectionManager.disconnect (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_METHOD → gui.wgcg.external_battle_handlers.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_METHOD → gui.wgcg.external_battle_handlers.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_METHOD → gui.wgcg.external_battle_handlers.IConnectionManager.isConnected (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_METHOD → gui.wgcg.external_battle_handlers.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_METHOD → gui.wgcg.external_battle_handlers.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_METHOD → gui.wgcg.external_battle_handlers.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_METHOD → gui.wgcg.external_battle_handlers.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_METHOD → gui.wgcg.external_battle_handlers.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_METHOD → gui.wgcg.external_battle_handlers.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.external_battle_handlers.IConnectionManager.areaID (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.external_battle_handlers.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.external_battle_handlers.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.external_battle_handlers.IConnectionManager.databaseID (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.external_battle_handlers.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.external_battle_handlers.IConnectionManager.loginName (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.external_battle_handlers.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.external_battle_handlers.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.external_battle_handlers.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.external_battle_handlers.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager — DECLARES_PROPERTY → gui.wgcg.external_battle_handlers.IConnectionManager.url (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.external_battle_handlers.RequestHandlers — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.external_battle_handlers.WebRequestDataType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.external_battle_handlers.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.external_battle_handlers — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:00Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 56 relationships.

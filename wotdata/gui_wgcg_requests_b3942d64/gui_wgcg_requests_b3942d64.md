# gui.wgcg.requests runtime API

- Module: gui.wgcg.requests
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:20Z
- Symbols: 215
- Resources: 0

## Runtime symbols

### gui.wgcg.requests

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "AgateRequestHandlers", 
    "BaseExternalBattleUnitRequestHandlers", 
    "BaseRequestHandlers", 
    "ClanRequestHandlers", 
    "ClanSupplyRequestHandlers", 
    "ClientRequestsByIDProcessor", 
    "CraftmachineRequestHandlers", 
    "DEFAULT_COOLDOWN", 
    "ElenRequestHandlers", 
    "FriendServiceRequestHandlers", 
    "GiftSystemRequestHandlers", 
    "HofRequestHandlers", 
    "IngameTournamentHandlers", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "LoadoutsAssistantRequestHandlers", 
    "MapboxRequestHandlers", 
    "PromoScreensRequestHandlers", 
    "REQUEST_SCOPE", 
    "REQUEST_TIMEOUT", 
    "RankRequestHandlers", 
    "RequestCooldownManager", 
    "RequestsController", 
    "Response", 
    "ResponseCodes", 
    "UILoggingRequestHandlers", 
    "UtilsRequestHandlers", 
    "W2gtRequestHandlers", 
    "WebRequestDataType", 
    "WgcgCooldownManager", 
    "WgcgRequestResponse", 
    "WgcgRequester", 
    "WgcgRequestsController", 
    "WotShopRequestHandlers", 
    "clan_fmts", 
    "weakref"
  ]
}

### gui.wgcg.requests.AgateRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_AgateRequestHandlers__getInventoryEntitlements", 
    "_AgateRequestHandlers__getInventoryEntitlementsV5", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.requests.AgateRequestHandlers._AgateRequestHandlers__getInventoryEntitlements

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.AgateRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/agate/handlers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.AgateRequestHandlers._AgateRequestHandlers__getInventoryEntitlementsV5

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.AgateRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/agate/handlers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.AgateRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.AgateRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/agate/handlers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers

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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__assign

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__battleQueue

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__changeOpened

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getExternalBattleUnitStatistics

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getFrozenVehicles

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getPeripheryIDStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getSlotVehicleFilters

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__giveLeadership

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__joinBattle

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__kick

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__leave

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__leaveMode

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__matchmakingInfo

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__sendInvite

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setEquipmentCommander

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setPlayerState

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setReserve

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setSlotVehicleTypeFilter

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setSlotVehiclesFilter

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setVehicle

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__stopPlayersMatching

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__takeLeadership

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unassign

- Kind: method
- Signature: (self, api, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unfreezeVehicle

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unsetReserve

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__updateExternalBattleBase

- Kind: method
- Signature: (self, api, ctx, callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers", 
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

### gui.wgcg.requests.BaseRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BaseRequestHandlers__login", 
    "_BaseRequestHandlers__logout", 
    "_BaseRequestHandlers__ping", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.requests.BaseRequestHandlers._BaseRequestHandlers__login

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseRequestHandlers", 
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
    "filename": "scripts/client/gui/wgcg/base/handlers.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.BaseRequestHandlers._BaseRequestHandlers__logout

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseRequestHandlers", 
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
    "filename": "scripts/client/gui/wgcg/base/handlers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.BaseRequestHandlers._BaseRequestHandlers__ping

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseRequestHandlers", 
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
    "filename": "scripts/client/gui/wgcg/base/handlers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.BaseRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.BaseRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/base/handlers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_ClanRequestHandlers__acceptApplication", 
    "_ClanRequestHandlers__acceptInvite", 
    "_ClanRequestHandlers__accountApplications", 
    "_ClanRequestHandlers__createApplications", 
    "_ClanRequestHandlers__createInvites", 
    "_ClanRequestHandlers__declineApplication", 
    "_ClanRequestHandlers__declineInvite", 
    "_ClanRequestHandlers__declineInvites", 
    "_ClanRequestHandlers__doClanRequest", 
    "_ClanRequestHandlers__doFail", 
    "_ClanRequestHandlers__doTotalRequest", 
    "_ClanRequestHandlers__getAccountApplications", 
    "_ClanRequestHandlers__getAccountInvites", 
    "_ClanRequestHandlers__getClanAccounts", 
    "_ClanRequestHandlers__getClanApplications", 
    "_ClanRequestHandlers__getClanFavoriteAttributes", 
    "_ClanRequestHandlers__getClanGlobalMapStats", 
    "_ClanRequestHandlers__getClanInfo", 
    "_ClanRequestHandlers__getClanInvitations", 
    "_ClanRequestHandlers__getClanInvites", 
    "_ClanRequestHandlers__getClanMembers", 
    "_ClanRequestHandlers__getClanMembersRating", 
    "_ClanRequestHandlers__getClanRatings", 
    "_ClanRequestHandlers__getClansInfo", 
    "_ClanRequestHandlers__getGMFronts", 
    "_ClanRequestHandlers__getProvinces", 
    "_ClanRequestHandlers__getRecommendedClans", 
    "_ClanRequestHandlers__getStrongholdEventClanInfo", 
    "_ClanRequestHandlers__getStrongholdEventSettings", 
    "_ClanRequestHandlers__getStrongholdInfo", 
    "_ClanRequestHandlers__searchClans", 
    "_onClansReceived", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__acceptApplication

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__acceptInvite

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__accountApplications

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__createApplications

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__createInvites

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__declineApplication

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__declineInvite

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__declineInvites

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__doClanRequest

- Kind: method
- Signature: (self, ctx, callback, methodName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "methodName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__doFail

- Kind: method
- Signature: (self, ctx, reason, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "reason", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__doTotalRequest

- Kind: method
- Signature: (self, ctx, callback, methodName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "methodName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getAccountApplications

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getAccountInvites

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanAccounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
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
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanApplications

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanFavoriteAttributes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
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
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanGlobalMapStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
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
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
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
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanInvitations

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanInvites

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanMembers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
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
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanMembersRating

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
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
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanRatings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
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
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClansInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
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
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getGMFronts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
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
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getProvinces

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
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
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getRecommendedClans

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getStrongholdEventClanInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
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
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getStrongholdEventSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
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
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getStrongholdInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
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
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__searchClans

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers._onClansReceived

- Kind: method
- Signature: (self, clansResponse, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clansResponse", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan/handlers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanSupplyRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ClanSupplyRequestHandlers__claimQuestRewards", 
    "_ClanSupplyRequestHandlers__getProgressionProgress", 
    "_ClanSupplyRequestHandlers__getProgressionSettings", 
    "_ClanSupplyRequestHandlers__getQuests", 
    "_ClanSupplyRequestHandlers__postQuests", 
    "_ClanSupplyRequestHandlers__purchaseProgressionStage", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__claimQuestRewards

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanSupplyRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan_supply/handlers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__getProgressionProgress

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanSupplyRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan_supply/handlers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__getProgressionSettings

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanSupplyRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan_supply/handlers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__getQuests

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanSupplyRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan_supply/handlers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__postQuests

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanSupplyRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan_supply/handlers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__purchaseProgressionStage

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanSupplyRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan_supply/handlers.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClanSupplyRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClanSupplyRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/clan_supply/handlers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClientRequestsByIDProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_doCall", 
    "_makeResponse", 
    "fini", 
    "getSender"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestsByIDProcessor"
  ]
}

### gui.wgcg.requests.ClientRequestsByIDProcessor._doCall

- Kind: method
- Signature: (self, method, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClientRequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16399, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.requests.ClientRequestsByIDProcessor._makeResponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClientRequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "code", 
      "txtMsg", 
      "data", 
      "ctx", 
      "extraCode", 
      "headers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "", 
      "", 
      "0", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClientRequestsByIDProcessor.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClientRequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ClientRequestsByIDProcessor.getSender

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ClientRequestsByIDProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.CraftmachineRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CraftmachineRequestHandlers__modulesInfo", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.requests.CraftmachineRequestHandlers._CraftmachineRequestHandlers__modulesInfo

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.CraftmachineRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/craftmachine/handlers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.CraftmachineRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.CraftmachineRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/craftmachine/handlers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.DEFAULT_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.wgcg.requests.ElenRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ElenRequestHandlers__getEventsData", 
    "_ElenRequestHandlers__getHangarFlag", 
    "_ElenRequestHandlers__getLeaderboard", 
    "_ElenRequestHandlers__getMyEventTop", 
    "_ElenRequestHandlers__getMyLeaderboardPosition", 
    "_ElenRequestHandlers__getPlayerData", 
    "_ElenRequestHandlers__getPlayerProgression", 
    "_ElenRequestHandlers__joinEvent", 
    "_ElenRequestHandlers__leaveEvent", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getEventsData

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/handlers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getHangarFlag

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/handlers.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getLeaderboard

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/handlers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getMyEventTop

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/handlers.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getMyLeaderboardPosition

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/handlers.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getPlayerData

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/handlers.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getPlayerProgression

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/handlers.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__joinEvent

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/handlers.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__leaveEvent

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/handlers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ElenRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.ElenRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/elen/handlers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.FriendServiceRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_FriendServiceRequestHandlers__deleteBestFriend", 
    "_FriendServiceRequestHandlers__gatherFriendResources", 
    "_FriendServiceRequestHandlers__getFriendBalance", 
    "_FriendServiceRequestHandlers__getFriendList", 
    "_FriendServiceRequestHandlers__putBestFriend", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__deleteBestFriend

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.FriendServiceRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/friends_service/handlers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__gatherFriendResources

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.FriendServiceRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/friends_service/handlers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__getFriendBalance

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.FriendServiceRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/friends_service/handlers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__getFriendList

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.FriendServiceRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/friends_service/handlers.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__putBestFriend

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.FriendServiceRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/friends_service/handlers.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.FriendServiceRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.FriendServiceRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/friends_service/handlers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.GiftSystemRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_GiftSystemRequestHandlers__getGiftSystemState", 
    "_GiftSystemRequestHandlers__postGiftSystemGift", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.requests.GiftSystemRequestHandlers._GiftSystemRequestHandlers__getGiftSystemState

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.GiftSystemRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/handlers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.GiftSystemRequestHandlers._GiftSystemRequestHandlers__postGiftSystemGift

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.GiftSystemRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/handlers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.GiftSystemRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.GiftSystemRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/gift_system/handlers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.HofRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HofRequestHandlers__hofUserExclude", 
    "_HofRequestHandlers__hofUserInfo", 
    "_HofRequestHandlers__hofUserRestore", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.requests.HofRequestHandlers._HofRequestHandlers__hofUserExclude

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.HofRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/hof/handlers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.HofRequestHandlers._HofRequestHandlers__hofUserInfo

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.HofRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/hof/handlers.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.HofRequestHandlers._HofRequestHandlers__hofUserRestore

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.HofRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/hof/handlers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.HofRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.HofRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/hof/handlers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.IngameTournamentHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_IngameTournamentHandlers__getTournamentData", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.requests.IngameTournamentHandlers._IngameTournamentHandlers__getTournamentData

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.IngameTournamentHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/ingame_tournaments/handlers.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.IngameTournamentHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.IngameTournamentHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/ingame_tournaments/handlers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.requests.LOG_WARNING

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
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.requests.LoadoutsAssistantRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_LoadoutsAssistantRequestHandlers__getLoadouts", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.requests.LoadoutsAssistantRequestHandlers._LoadoutsAssistantRequestHandlers__getLoadouts

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.LoadoutsAssistantRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/loadouts_assistant/handlers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.LoadoutsAssistantRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.LoadoutsAssistantRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/loadouts_assistant/handlers.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.MapboxRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_MapboxRequestHandlers__completeSurvey", 
    "_MapboxRequestHandlers__getMapboxProgression", 
    "_MapboxRequestHandlers__requestAuthorizedSurveyURL", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.requests.MapboxRequestHandlers._MapboxRequestHandlers__completeSurvey

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.MapboxRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/mapbox/handlers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.MapboxRequestHandlers._MapboxRequestHandlers__getMapboxProgression

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.MapboxRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/mapbox/handlers.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.MapboxRequestHandlers._MapboxRequestHandlers__requestAuthorizedSurveyURL

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.MapboxRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/mapbox/handlers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.MapboxRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.MapboxRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/mapbox/handlers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.PromoScreensRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_PromoScreensRequestHandlers__getTeaser", 
    "_PromoScreensRequestHandlers__getUnreadCount", 
    "_PromoScreensRequestHandlers__sendActionLog", 
    "_PromoScreensRequestHandlers__sendShownTeaser", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.requests.PromoScreensRequestHandlers._PromoScreensRequestHandlers__getTeaser

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.PromoScreensRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/handlers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.PromoScreensRequestHandlers._PromoScreensRequestHandlers__getUnreadCount

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.PromoScreensRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/handlers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.PromoScreensRequestHandlers._PromoScreensRequestHandlers__sendActionLog

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.PromoScreensRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.PromoScreensRequestHandlers._PromoScreensRequestHandlers__sendShownTeaser

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.PromoScreensRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/handlers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.PromoScreensRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.PromoScreensRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/promo_screens/handlers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.REQUEST_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE_ACTION", 
    "BATTLE_CONTROL", 
    "BW_CHAT2", 
    "FORTIFICATION", 
    "GLOBAL", 
    "PRB_CONTROL", 
    "STRONGHOLD", 
    "WGCG", 
    "WGNP", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.requests.REQUEST_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.wgcg.requests.RankRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_RankRequestHandlers__getRankedPosition", 
    "_RankRequestHandlers__getRankedYearPosition", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.requests.RankRequestHandlers._RankRequestHandlers__getRankedPosition

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RankRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/rank/handlers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RankRequestHandlers._RankRequestHandlers__getRankedYearPosition

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RankRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/rank/handlers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RankRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RankRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/rank/handlers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_RequestCooldownManager__getCommonCooldownTimeLeft", 
    "_showSysMessage", 
    "adjust", 
    "fireEvent", 
    "getCommonCooldown", 
    "getCoolDownMessage", 
    "getDefaultCoolDown", 
    "getTime", 
    "isInProcess", 
    "lookupName", 
    "process", 
    "reset", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.requests.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestCooldownManager._showSysMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestCooldownManager.adjust

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestCooldownManager.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestCooldownManager.getCommonCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestCooldownManager.getCoolDownMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestCooldownManager.getTime

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestCooldownManager.isInProcess

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestCooldownManager.process

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestCooldownManager.reset

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestCooldownManager.validate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_RequestsController__callbackWrapper", 
    "_RequestsController__clearDelayedRequest", 
    "_RequestsController__clearWaiters", 
    "_RequestsController__doNextRequest", 
    "_RequestsController__doRequestError", 
    "_RequestsController__loadDelayedRequest", 
    "_RequestsController__onTimeout", 
    "_getHandlerByRequestType", 
    "_getRequestTimeOut", 
    "fini", 
    "getCooldownTime", 
    "hasHandler", 
    "isInCooldown", 
    "isProcessing", 
    "request", 
    "stopProcessing"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.requests.RequestsController._RequestsController__callbackWrapper

- Kind: method
- Signature: (self, ctx, callback, cooldown, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "cooldown"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/RequestsController.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestsController._RequestsController__clearDelayedRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/RequestsController.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestsController._RequestsController__clearWaiters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/RequestsController.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestsController._RequestsController__doNextRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "adjustCooldown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/RequestsController.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestsController._RequestsController__doRequestError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "ctx", 
      "msg", 
      "callback", 
      "logFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/RequestsController.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestsController._RequestsController__loadDelayedRequest

- Kind: method
- Signature: (self, seconds, ctx, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "seconds", 
      "ctx", 
      "request"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/RequestsController.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestsController._RequestsController__onTimeout

- Kind: method
- Signature: (self, cb, requestType, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cb", 
      "requestType", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/RequestsController.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestsController._getHandlerByRequestType

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/RequestsController.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestsController._getRequestTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/RequestsController.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/RequestsController.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestsController.getCooldownTime

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/RequestsController.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestsController.hasHandler

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/RequestsController.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestsController.isInCooldown

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/RequestsController.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestsController.isProcessing

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/RequestsController.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestsController.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/RequestsController.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.RequestsController.stopProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.RequestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/RequestsController.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.Response

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getCode", 
    "getData", 
    "getExtraCode", 
    "getHeaders", 
    "getTxtString", 
    "isSuccess"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract._Response"
  ]
}

### gui.wgcg.requests.Response.getCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.Response.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.Response.getExtraCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.Response.getHeaders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.Response.getTxtString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.Response.isSuccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.Response", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.ResponseCodes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "ACCOUNT_ALREADY_APPLIED", 
    "ACCOUNT_ALREADY_INVITED", 
    "ACCOUNT_ALREADY_IN_CLAN", 
    "ACCOUNT_BANNED", 
    "ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "ACCOUNT_IN_COOLDOWN", 
    "ACCOUNT_IN_TRANSACTION", 
    "ACCOUNT_NOT_IN_CLAN", 
    "APPLICATION_DOES_NOT_EXIST", 
    "APPLICATION_IS_NOT_ACTIVE", 
    "AUTHENTIFICATION_ERROR", 
    "BAD_REQUEST", 
    "CLAN_ALREADY_DISBANDED", 
    "CLAN_DOES_NOT_EXIST", 
    "CLAN_IN_TRANSACTION", 
    "CLAN_IS_DISBANDED", 
    "CLAN_IS_FULL", 
    "CLAN_IS_NOT_ACTIVE", 
    "EXPORTER_DISABLED", 
    "EXPORTER_ERROR", 
    "GLOBAL_MAP_DISABLED", 
    "GLOBAL_MAP_ERROR", 
    "INVITE_DOES_NOT_EXIST", 
    "INVITE_IS_NOT_ACTIVE", 
    "NO_ERRORS", 
    "PERMISSION_DENIED", 
    "RATINGS_NOT_FOUND", 
    "RECRUITING_POLICY_MISMATCH", 
    "SPA_DISABLED", 
    "SPA_ERROR", 
    "STRONGHOLD_NOT_FOUND", 
    "TOO_MANY_APPLICATIONS", 
    "TOO_MANY_INVITES", 
    "UNKNOWN_ACCOUNT", 
    "UNKNOWN_ERROR", 
    "W2GT_ERROR", 
    "WGCCBE_DISABLED", 
    "WGCCBE_ERROR", 
    "WGCCFE_DISABLED", 
    "WGCCFE_ERROR", 
    "WGCG_ERROR", 
    "WGRS_DISABLED", 
    "WGRS_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.requests.UILoggingRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_UILoggingRequestHandlers__getSession", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.requests.UILoggingRequestHandlers._UILoggingRequestHandlers__getSession

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.UILoggingRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/uilogging/handlers.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.UILoggingRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.UILoggingRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/uilogging/handlers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.UtilsRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_UtilsRequestHandlers__fetchProductList", 
    "_UtilsRequestHandlers__getAccountAttributeByPrefix", 
    "_UtilsRequestHandlers__getUserSubscriptions", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.requests.UtilsRequestHandlers._UtilsRequestHandlers__fetchProductList

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.UtilsRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/utils/handlers.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.UtilsRequestHandlers._UtilsRequestHandlers__getAccountAttributeByPrefix

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.UtilsRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/utils/handlers.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.UtilsRequestHandlers._UtilsRequestHandlers__getUserSubscriptions

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.UtilsRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/utils/handlers.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.UtilsRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.UtilsRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/utils/handlers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.W2gtRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_W2gtRequestHandlers__getTips", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.requests.W2gtRequestHandlers._W2gtRequestHandlers__getTips

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.W2gtRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/w2gt/handlers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.W2gtRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.W2gtRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/w2gt/handlers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.WebRequestDataType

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

### gui.wgcg.requests.WgcgCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "adjust", 
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

### gui.wgcg.requests.WgcgCooldownManager.adjust

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.WgcgCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.WgcgCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.WgcgCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.WgcgCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.WgcgCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.WgcgRequestResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clone", 
    "getCode", 
    "getDataByKey", 
    "getHeaderByKey", 
    "isSuccess", 
    "mergeData"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.Response"
  ]
}

### gui.wgcg.requests.WgcgRequestResponse.clone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.WgcgRequestResponse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.WgcgRequestResponse.getCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.WgcgRequestResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.WgcgRequestResponse.getDataByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.WgcgRequestResponse", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.WgcgRequestResponse.getHeaderByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.WgcgRequestResponse", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.WgcgRequestResponse.isSuccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.WgcgRequestResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.WgcgRequestResponse.mergeData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.WgcgRequestResponse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.WgcgRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_doCall", 
    "_getSenderMethod", 
    "doRequestEx"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor"
  ]
}

### gui.wgcg.requests.WgcgRequester._doCall

- Kind: method
- Signature: (self, method, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.WgcgRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 15, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.requests.WgcgRequester._getSenderMethod

- Kind: method
- Signature: (self, sender, methodName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.WgcgRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sender", 
      "methodName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.WgcgRequester.doRequestEx

- Kind: method
- Signature: (self, ctx, callback, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.WgcgRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "methodName"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.requests.WgcgRequestsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getHandlerByRequestType", 
    "_getRequestTimeOut", 
    "fini"
  ], 
  "bases": [
    "gui.shared.utils.requesters.RequestsController.RequestsController"
  ]
}

### gui.wgcg.requests.WgcgRequestsController._getHandlerByRequestType

- Kind: method
- Signature: (self, requestTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.WgcgRequestsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestTypeID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.WgcgRequestsController._getRequestTimeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.WgcgRequestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.WgcgRequestsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.WgcgRequestsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/requests.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.WotShopRequestHandlers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_WotShopRequestHandlers__buyStorefrontProduct", 
    "_WotShopRequestHandlers__getStorefrontProducts", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

### gui.wgcg.requests.WotShopRequestHandlers._WotShopRequestHandlers__buyStorefrontProduct

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.WotShopRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/wot_shop/handlers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.WotShopRequestHandlers._WotShopRequestHandlers__getStorefrontProducts

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.WotShopRequestHandlers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/wot_shop/handlers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.requests.WotShopRequestHandlers.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.requests.WotShopRequestHandlers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/wot_shop/handlers.py", 
    "first_line": 6, 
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

- gui.wgcg.requests.AgateRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.AgateRequestHandlers._AgateRequestHandlers__getInventoryEntitlements (Runtime class dictionary)
- gui.wgcg.requests.AgateRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.AgateRequestHandlers._AgateRequestHandlers__getInventoryEntitlementsV5 (Runtime class dictionary)
- gui.wgcg.requests.AgateRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.AgateRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.AgateRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__assign (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__battleQueue (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__changeOpened (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getExternalBattleUnitStatistics (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getFrozenVehicles (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getPeripheryIDStr (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getSlotVehicleFilters (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__giveLeadership (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__joinBattle (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__kick (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__leave (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__leaveMode (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__matchmakingInfo (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__sendInvite (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setEquipmentCommander (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setPlayerState (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setReserve (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setSlotVehicleTypeFilter (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setSlotVehiclesFilter (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setVehicle (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__stopPlayersMatching (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__takeLeadership (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unassign (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unfreezeVehicle (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unsetReserve (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__updateExternalBattleBase (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.BaseExternalBattleUnitRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.BaseRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseRequestHandlers._BaseRequestHandlers__login (Runtime class dictionary)
- gui.wgcg.requests.BaseRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseRequestHandlers._BaseRequestHandlers__logout (Runtime class dictionary)
- gui.wgcg.requests.BaseRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseRequestHandlers._BaseRequestHandlers__ping (Runtime class dictionary)
- gui.wgcg.requests.BaseRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.BaseRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.BaseRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__acceptApplication (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__acceptInvite (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__accountApplications (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__createApplications (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__createInvites (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__declineApplication (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__declineInvite (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__declineInvites (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__doClanRequest (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__doFail (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__doTotalRequest (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getAccountApplications (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getAccountInvites (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanAccounts (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanApplications (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanFavoriteAttributes (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanGlobalMapStats (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanInfo (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanInvitations (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanInvites (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanMembers (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanMembersRating (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClanRatings (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getClansInfo (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getGMFronts (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getProvinces (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getRecommendedClans (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getStrongholdEventClanInfo (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getStrongholdEventSettings (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__getStrongholdInfo (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._ClanRequestHandlers__searchClans (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers._onClansReceived (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.ClanRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.ClanSupplyRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__claimQuestRewards (Runtime class dictionary)
- gui.wgcg.requests.ClanSupplyRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__getProgressionProgress (Runtime class dictionary)
- gui.wgcg.requests.ClanSupplyRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__getProgressionSettings (Runtime class dictionary)
- gui.wgcg.requests.ClanSupplyRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__getQuests (Runtime class dictionary)
- gui.wgcg.requests.ClanSupplyRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__postQuests (Runtime class dictionary)
- gui.wgcg.requests.ClanSupplyRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanSupplyRequestHandlers._ClanSupplyRequestHandlers__purchaseProgressionStage (Runtime class dictionary)
- gui.wgcg.requests.ClanSupplyRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ClanSupplyRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.ClanSupplyRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.ClientRequestsByIDProcessor — DECLARES_METHOD → gui.wgcg.requests.ClientRequestsByIDProcessor._doCall (Runtime class dictionary)
- gui.wgcg.requests.ClientRequestsByIDProcessor — DECLARES_METHOD → gui.wgcg.requests.ClientRequestsByIDProcessor._makeResponse (Runtime class dictionary)
- gui.wgcg.requests.ClientRequestsByIDProcessor — DECLARES_METHOD → gui.wgcg.requests.ClientRequestsByIDProcessor.fini (Runtime class dictionary)
- gui.wgcg.requests.ClientRequestsByIDProcessor — DECLARES_METHOD → gui.wgcg.requests.ClientRequestsByIDProcessor.getSender (Runtime class dictionary)
- gui.wgcg.requests.ClientRequestsByIDProcessor — INHERITS → gui.shared.utils.requesters.abstract.RequestsByIDProcessor (Runtime class __bases__)
- gui.wgcg.requests.CraftmachineRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.CraftmachineRequestHandlers._CraftmachineRequestHandlers__modulesInfo (Runtime class dictionary)
- gui.wgcg.requests.CraftmachineRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.CraftmachineRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.CraftmachineRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.ElenRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getEventsData (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getHangarFlag (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getLeaderboard (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getMyEventTop (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getMyLeaderboardPosition (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getPlayerData (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__getPlayerProgression (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__joinEvent (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ElenRequestHandlers._ElenRequestHandlers__leaveEvent (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.ElenRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.ElenRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.FriendServiceRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__deleteBestFriend (Runtime class dictionary)
- gui.wgcg.requests.FriendServiceRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__gatherFriendResources (Runtime class dictionary)
- gui.wgcg.requests.FriendServiceRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__getFriendBalance (Runtime class dictionary)
- gui.wgcg.requests.FriendServiceRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__getFriendList (Runtime class dictionary)
- gui.wgcg.requests.FriendServiceRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.FriendServiceRequestHandlers._FriendServiceRequestHandlers__putBestFriend (Runtime class dictionary)
- gui.wgcg.requests.FriendServiceRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.FriendServiceRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.FriendServiceRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.GiftSystemRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.GiftSystemRequestHandlers._GiftSystemRequestHandlers__getGiftSystemState (Runtime class dictionary)
- gui.wgcg.requests.GiftSystemRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.GiftSystemRequestHandlers._GiftSystemRequestHandlers__postGiftSystemGift (Runtime class dictionary)
- gui.wgcg.requests.GiftSystemRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.GiftSystemRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.GiftSystemRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.HofRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.HofRequestHandlers._HofRequestHandlers__hofUserExclude (Runtime class dictionary)
- gui.wgcg.requests.HofRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.HofRequestHandlers._HofRequestHandlers__hofUserInfo (Runtime class dictionary)
- gui.wgcg.requests.HofRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.HofRequestHandlers._HofRequestHandlers__hofUserRestore (Runtime class dictionary)
- gui.wgcg.requests.HofRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.HofRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.HofRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.IngameTournamentHandlers — DECLARES_METHOD → gui.wgcg.requests.IngameTournamentHandlers._IngameTournamentHandlers__getTournamentData (Runtime class dictionary)
- gui.wgcg.requests.IngameTournamentHandlers — DECLARES_METHOD → gui.wgcg.requests.IngameTournamentHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.IngameTournamentHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.LoadoutsAssistantRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.LoadoutsAssistantRequestHandlers._LoadoutsAssistantRequestHandlers__getLoadouts (Runtime class dictionary)
- gui.wgcg.requests.LoadoutsAssistantRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.LoadoutsAssistantRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.LoadoutsAssistantRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.MapboxRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.MapboxRequestHandlers._MapboxRequestHandlers__completeSurvey (Runtime class dictionary)
- gui.wgcg.requests.MapboxRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.MapboxRequestHandlers._MapboxRequestHandlers__getMapboxProgression (Runtime class dictionary)
- gui.wgcg.requests.MapboxRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.MapboxRequestHandlers._MapboxRequestHandlers__requestAuthorizedSurveyURL (Runtime class dictionary)
- gui.wgcg.requests.MapboxRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.MapboxRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.MapboxRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.PromoScreensRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.PromoScreensRequestHandlers._PromoScreensRequestHandlers__getTeaser (Runtime class dictionary)
- gui.wgcg.requests.PromoScreensRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.PromoScreensRequestHandlers._PromoScreensRequestHandlers__getUnreadCount (Runtime class dictionary)
- gui.wgcg.requests.PromoScreensRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.PromoScreensRequestHandlers._PromoScreensRequestHandlers__sendActionLog (Runtime class dictionary)
- gui.wgcg.requests.PromoScreensRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.PromoScreensRequestHandlers._PromoScreensRequestHandlers__sendShownTeaser (Runtime class dictionary)
- gui.wgcg.requests.PromoScreensRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.PromoScreensRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.PromoScreensRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.REQUEST_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.requests.RankRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.RankRequestHandlers._RankRequestHandlers__getRankedPosition (Runtime class dictionary)
- gui.wgcg.requests.RankRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.RankRequestHandlers._RankRequestHandlers__getRankedYearPosition (Runtime class dictionary)
- gui.wgcg.requests.RankRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.RankRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.RankRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.RequestCooldownManager — DECLARES_METHOD → gui.wgcg.requests.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager — DECLARES_METHOD → gui.wgcg.requests.RequestCooldownManager._showSysMessage (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager — DECLARES_METHOD → gui.wgcg.requests.RequestCooldownManager.adjust (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager — DECLARES_METHOD → gui.wgcg.requests.RequestCooldownManager.fireEvent (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager — DECLARES_METHOD → gui.wgcg.requests.RequestCooldownManager.getCommonCooldown (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager — DECLARES_METHOD → gui.wgcg.requests.RequestCooldownManager.getCoolDownMessage (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager — DECLARES_METHOD → gui.wgcg.requests.RequestCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager — DECLARES_METHOD → gui.wgcg.requests.RequestCooldownManager.getTime (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager — DECLARES_METHOD → gui.wgcg.requests.RequestCooldownManager.isInProcess (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager — DECLARES_METHOD → gui.wgcg.requests.RequestCooldownManager.lookupName (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager — DECLARES_METHOD → gui.wgcg.requests.RequestCooldownManager.process (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager — DECLARES_METHOD → gui.wgcg.requests.RequestCooldownManager.reset (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager — DECLARES_METHOD → gui.wgcg.requests.RequestCooldownManager.validate (Runtime class dictionary)
- gui.wgcg.requests.RequestCooldownManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.requests.RequestsController — DECLARES_METHOD → gui.wgcg.requests.RequestsController._RequestsController__callbackWrapper (Runtime class dictionary)
- gui.wgcg.requests.RequestsController — DECLARES_METHOD → gui.wgcg.requests.RequestsController._RequestsController__clearDelayedRequest (Runtime class dictionary)
- gui.wgcg.requests.RequestsController — DECLARES_METHOD → gui.wgcg.requests.RequestsController._RequestsController__clearWaiters (Runtime class dictionary)
- gui.wgcg.requests.RequestsController — DECLARES_METHOD → gui.wgcg.requests.RequestsController._RequestsController__doNextRequest (Runtime class dictionary)
- gui.wgcg.requests.RequestsController — DECLARES_METHOD → gui.wgcg.requests.RequestsController._RequestsController__doRequestError (Runtime class dictionary)
- gui.wgcg.requests.RequestsController — DECLARES_METHOD → gui.wgcg.requests.RequestsController._RequestsController__loadDelayedRequest (Runtime class dictionary)
- gui.wgcg.requests.RequestsController — DECLARES_METHOD → gui.wgcg.requests.RequestsController._RequestsController__onTimeout (Runtime class dictionary)
- gui.wgcg.requests.RequestsController — DECLARES_METHOD → gui.wgcg.requests.RequestsController._getHandlerByRequestType (Runtime class dictionary)
- gui.wgcg.requests.RequestsController — DECLARES_METHOD → gui.wgcg.requests.RequestsController._getRequestTimeOut (Runtime class dictionary)
- gui.wgcg.requests.RequestsController — DECLARES_METHOD → gui.wgcg.requests.RequestsController.fini (Runtime class dictionary)
- gui.wgcg.requests.RequestsController — DECLARES_METHOD → gui.wgcg.requests.RequestsController.getCooldownTime (Runtime class dictionary)
- gui.wgcg.requests.RequestsController — DECLARES_METHOD → gui.wgcg.requests.RequestsController.hasHandler (Runtime class dictionary)
- gui.wgcg.requests.RequestsController — DECLARES_METHOD → gui.wgcg.requests.RequestsController.isInCooldown (Runtime class dictionary)
- gui.wgcg.requests.RequestsController — DECLARES_METHOD → gui.wgcg.requests.RequestsController.isProcessing (Runtime class dictionary)
- gui.wgcg.requests.RequestsController — DECLARES_METHOD → gui.wgcg.requests.RequestsController.request (Runtime class dictionary)
- gui.wgcg.requests.RequestsController — DECLARES_METHOD → gui.wgcg.requests.RequestsController.stopProcessing (Runtime class dictionary)
- gui.wgcg.requests.RequestsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.requests.ResponseCodes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.requests.Response — DECLARES_METHOD → gui.wgcg.requests.Response.getCode (Runtime class dictionary)
- gui.wgcg.requests.Response — DECLARES_METHOD → gui.wgcg.requests.Response.getData (Runtime class dictionary)
- gui.wgcg.requests.Response — DECLARES_METHOD → gui.wgcg.requests.Response.getExtraCode (Runtime class dictionary)
- gui.wgcg.requests.Response — DECLARES_METHOD → gui.wgcg.requests.Response.getHeaders (Runtime class dictionary)
- gui.wgcg.requests.Response — DECLARES_METHOD → gui.wgcg.requests.Response.getTxtString (Runtime class dictionary)
- gui.wgcg.requests.Response — DECLARES_METHOD → gui.wgcg.requests.Response.isSuccess (Runtime class dictionary)
- gui.wgcg.requests.Response — INHERITS → gui.shared.utils.requesters.abstract._Response (Runtime class __bases__)
- gui.wgcg.requests.UILoggingRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.UILoggingRequestHandlers._UILoggingRequestHandlers__getSession (Runtime class dictionary)
- gui.wgcg.requests.UILoggingRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.UILoggingRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.UILoggingRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.UtilsRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.UtilsRequestHandlers._UtilsRequestHandlers__fetchProductList (Runtime class dictionary)
- gui.wgcg.requests.UtilsRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.UtilsRequestHandlers._UtilsRequestHandlers__getAccountAttributeByPrefix (Runtime class dictionary)
- gui.wgcg.requests.UtilsRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.UtilsRequestHandlers._UtilsRequestHandlers__getUserSubscriptions (Runtime class dictionary)
- gui.wgcg.requests.UtilsRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.UtilsRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.UtilsRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.W2gtRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.W2gtRequestHandlers._W2gtRequestHandlers__getTips (Runtime class dictionary)
- gui.wgcg.requests.W2gtRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.W2gtRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.W2gtRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests.WebRequestDataType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.requests.WgcgCooldownManager — DECLARES_METHOD → gui.wgcg.requests.WgcgCooldownManager.adjust (Runtime class dictionary)
- gui.wgcg.requests.WgcgCooldownManager — DECLARES_METHOD → gui.wgcg.requests.WgcgCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.wgcg.requests.WgcgCooldownManager — DECLARES_METHOD → gui.wgcg.requests.WgcgCooldownManager.lookupName (Runtime class dictionary)
- gui.wgcg.requests.WgcgCooldownManager — INHERITS → gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.wgcg.requests.WgcgRequestResponse — DECLARES_METHOD → gui.wgcg.requests.WgcgRequestResponse.clone (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequestResponse — DECLARES_METHOD → gui.wgcg.requests.WgcgRequestResponse.getCode (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequestResponse — DECLARES_METHOD → gui.wgcg.requests.WgcgRequestResponse.getDataByKey (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequestResponse — DECLARES_METHOD → gui.wgcg.requests.WgcgRequestResponse.getHeaderByKey (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequestResponse — DECLARES_METHOD → gui.wgcg.requests.WgcgRequestResponse.isSuccess (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequestResponse — DECLARES_METHOD → gui.wgcg.requests.WgcgRequestResponse.mergeData (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequestResponse — INHERITS → gui.shared.utils.requesters.abstract.Response (Runtime class __bases__)
- gui.wgcg.requests.WgcgRequester — DECLARES_METHOD → gui.wgcg.requests.WgcgRequester._doCall (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequester — DECLARES_METHOD → gui.wgcg.requests.WgcgRequester._getSenderMethod (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequester — DECLARES_METHOD → gui.wgcg.requests.WgcgRequester.doRequestEx (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequester — INHERITS → gui.shared.utils.requesters.abstract.ClientRequestsByIDProcessor (Runtime class __bases__)
- gui.wgcg.requests.WgcgRequestsController — DECLARES_METHOD → gui.wgcg.requests.WgcgRequestsController._getHandlerByRequestType (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequestsController — DECLARES_METHOD → gui.wgcg.requests.WgcgRequestsController._getRequestTimeOut (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequestsController — DECLARES_METHOD → gui.wgcg.requests.WgcgRequestsController.fini (Runtime class dictionary)
- gui.wgcg.requests.WgcgRequestsController — INHERITS → gui.shared.utils.requesters.RequestsController.RequestsController (Runtime class __bases__)
- gui.wgcg.requests.WotShopRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.WotShopRequestHandlers._WotShopRequestHandlers__buyStorefrontProduct (Runtime class dictionary)
- gui.wgcg.requests.WotShopRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.WotShopRequestHandlers._WotShopRequestHandlers__getStorefrontProducts (Runtime class dictionary)
- gui.wgcg.requests.WotShopRequestHandlers — DECLARES_METHOD → gui.wgcg.requests.WotShopRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.requests.WotShopRequestHandlers — INHERITS → gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.requests — IMPORTS → gui.clans.formatters (Runtime module namespace reference)
- gui.wgcg.requests — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:20Z | runtime_introspection | Read-only REPL inventory: 215 symbols and 212 relationships.

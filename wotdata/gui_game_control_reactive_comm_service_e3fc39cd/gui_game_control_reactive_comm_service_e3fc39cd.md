# gui.game_control.reactive_comm.service runtime API

- Module: gui.game_control.reactive_comm.service
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:47Z
- Symbols: 88
- Resources: 0

## Runtime symbols

### gui.game_control.reactive_comm.service

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ChannelsEventsSender", 
    "ChannelsManager", 
    "ILobbyContext", 
    "IReactiveCommunicationService", 
    "ReactiveCommunicationService", 
    "SubscriptionClientStatus", 
    "SubscriptionStatus", 
    "absolute_import", 
    "dependency", 
    "deque", 
    "typing", 
    "weakref", 
    "wg_async"
  ]
}

### gui.game_control.reactive_comm.service.ChannelsEventsSender

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.reactive_comm.service.ChannelsEventsSender.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsEventsSender", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/channel.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_ChannelsManager__callbackIDs", 
    "_ChannelsManager__cancelUnsubscribeCallback", 
    "_ChannelsManager__channels", 
    "_ChannelsManager__cids", 
    "_ChannelsManager__client", 
    "_ChannelsManager__eventsSender", 
    "_ChannelsManager__handleMessageReceived", 
    "_ChannelsManager__handleStatusReceived", 
    "_ChannelsManager__onWebsocketClosed", 
    "_ChannelsManager__onWebsocketMessage", 
    "_ChannelsManager__onWebsocketOpened", 
    "_ChannelsManager__pending", 
    "_ChannelsManager__setUnsubscribeCallback", 
    "_ChannelsManager__tryToCreateClient", 
    "_ChannelsManager__tryToDestroyClient", 
    "_ChannelsManager__tryToTriggerEvents", 
    "_ChannelsManager__tryToTriggerEventsByChannel", 
    "_ChannelsManager__url", 
    "client", 
    "destroy", 
    "flush", 
    "getChannelHistory", 
    "getChannelStatus", 
    "getLastMessage", 
    "migrate", 
    "subscribe", 
    "unsubscribe", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__cancelUnsubscribeCallback

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__handleMessageReceived

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__handleStatusReceived

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__onWebsocketClosed

- Kind: method
- Signature: (self, server, code, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "server", 
      "code", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__onWebsocketMessage

- Kind: method
- Signature: (self, code, payload)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "payload"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__onWebsocketOpened

- Kind: method
- Signature: (self, server)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "server"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__setUnsubscribeCallback

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__tryToCreateClient

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__tryToDestroyClient

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__tryToTriggerEvents

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__tryToTriggerEventsByChannel

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager.client

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

### gui.game_control.reactive_comm.service.ChannelsManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager.getChannelHistory

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager.getChannelStatus

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager.getLastMessage

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager.migrate

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager.subscribe

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager.unsubscribe

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscription"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/manager.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ChannelsManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.service.ChannelsManager"
}

### gui.game_control.reactive_comm.service.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.reactive_comm.service.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

### gui.game_control.reactive_comm.service.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext"
}

### gui.game_control.reactive_comm.service.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.IReactiveCommunicationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getChannelHistory", 
    "getChannelStatus", 
    "getLastMessageFromChannel", 
    "isChannelSubscriptionAvailable", 
    "onChannelClosed", 
    "onChannelMessage", 
    "onSubscriptionClosed", 
    "subscribeToChannel", 
    "unsubscribeFromChannel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.reactive_comm.service.IReactiveCommunicationService.getChannelHistory

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.IReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.IReactiveCommunicationService.getChannelStatus

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.IReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2835, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.IReactiveCommunicationService.getLastMessageFromChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.IReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.IReactiveCommunicationService.isChannelSubscriptionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.service.IReactiveCommunicationService"
}

### gui.game_control.reactive_comm.service.IReactiveCommunicationService.subscribeToChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.IReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.IReactiveCommunicationService.unsubscribeFromChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.IReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ReactiveCommunicationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ReactiveCommunicationService__addListeners", 
    "_ReactiveCommunicationService__clear", 
    "_ReactiveCommunicationService__lobbyContext", 
    "_ReactiveCommunicationService__onServerSettingsChanged", 
    "_ReactiveCommunicationService__removeListeners", 
    "_ReactiveCommunicationService__update", 
    "fini", 
    "getChannelHistory", 
    "getChannelStatus", 
    "getLastMessageFromChannel", 
    "isChannelSubscriptionAvailable", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyStarted", 
    "subscribeToChannel", 
    "unsubscribeFromChannel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IReactiveCommunicationService", 
    "gui.game_control.reactive_comm.channel.ChannelsEventsSender"
  ]
}

### gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/service.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/service.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__onServerSettingsChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/service.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/service.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/service.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/service.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.getChannelHistory

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/service.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.getChannelStatus

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/service.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.getLastMessageFromChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/service.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.isChannelSubscriptionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService"
}

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/service.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/service.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/service.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.subscribeToChannel

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.reactive_comm.service.ReactiveCommunicationService.unsubscribeFromChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.service.ReactiveCommunicationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/service.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.service.SubscriptionClientStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AlreadySubscribed", 
    "Disabled", 
    "InvalidObject", 
    "NameNotAllowed", 
    "NotExists", 
    "Subscribed", 
    "Subscribing", 
    "Unsubscribed", 
    "Unsubscribing", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.reactive_comm.service.SubscriptionStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SubscriptionStatus__clientStatus", 
    "_SubscriptionStatus__serverStatus", 
    "client", 
    "isSubscribed", 
    "server"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.reactive_comm.service.SubscriptionStatus.client

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.service.SubscriptionStatus"
}

### gui.game_control.reactive_comm.service.SubscriptionStatus.isSubscribed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.service.SubscriptionStatus"
}

### gui.game_control.reactive_comm.service.SubscriptionStatus.server

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.service.SubscriptionStatus"
}

### gui.game_control.reactive_comm.service.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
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

- gui.game_control.reactive_comm.service.ChannelsEventsSender — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsEventsSender.clear (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsEventsSender — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__cancelUnsubscribeCallback (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__handleMessageReceived (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__handleStatusReceived (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__onWebsocketClosed (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__onWebsocketMessage (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__onWebsocketOpened (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__setUnsubscribeCallback (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__tryToCreateClient (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__tryToDestroyClient (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__tryToTriggerEvents (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager._ChannelsManager__tryToTriggerEventsByChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager.destroy (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager.flush (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager.getChannelHistory (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager.getChannelStatus (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager.getLastMessage (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager.migrate (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager.subscribe (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.service.ChannelsManager.unsubscribe (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_PROPERTY → gui.game_control.reactive_comm.service.ChannelsManager.client (Runtime property descriptor)
- gui.game_control.reactive_comm.service.ChannelsManager — DECLARES_PROPERTY → gui.game_control.reactive_comm.service.ChannelsManager.url (Runtime property descriptor)
- gui.game_control.reactive_comm.service.ChannelsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_METHOD → gui.game_control.reactive_comm.service.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_PROPERTY → gui.game_control.reactive_comm.service.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.reactive_comm.service.ILobbyContext — DECLARES_PROPERTY → gui.game_control.reactive_comm.service.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.reactive_comm.service.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.service.IReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.IReactiveCommunicationService.getChannelHistory (Runtime class dictionary)
- gui.game_control.reactive_comm.service.IReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.IReactiveCommunicationService.getChannelStatus (Runtime class dictionary)
- gui.game_control.reactive_comm.service.IReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.IReactiveCommunicationService.getLastMessageFromChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.service.IReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.IReactiveCommunicationService.subscribeToChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.service.IReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.IReactiveCommunicationService.unsubscribeFromChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.service.IReactiveCommunicationService — DECLARES_PROPERTY → gui.game_control.reactive_comm.service.IReactiveCommunicationService.isChannelSubscriptionAvailable (Runtime property descriptor)
- gui.game_control.reactive_comm.service.IReactiveCommunicationService — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__addListeners (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__clear (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__removeListeners (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.ReactiveCommunicationService._ReactiveCommunicationService__update (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.ReactiveCommunicationService.fini (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.ReactiveCommunicationService.getChannelHistory (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.ReactiveCommunicationService.getChannelStatus (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.ReactiveCommunicationService.getLastMessageFromChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.ReactiveCommunicationService.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.ReactiveCommunicationService.onDisconnected (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.ReactiveCommunicationService.onLobbyStarted (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.ReactiveCommunicationService.subscribeToChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.service.ReactiveCommunicationService.unsubscribeFromChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService — DECLARES_PROPERTY → gui.game_control.reactive_comm.service.ReactiveCommunicationService.isChannelSubscriptionAvailable (Runtime property descriptor)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService — INHERITS → gui.game_control.reactive_comm.channel.ChannelsEventsSender (Runtime class __bases__)
- gui.game_control.reactive_comm.service.ReactiveCommunicationService — INHERITS → skeletons.gui.game_control.IReactiveCommunicationService (Runtime class __bases__)
- gui.game_control.reactive_comm.service.SubscriptionClientStatus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.reactive_comm.service.SubscriptionStatus — DECLARES_PROPERTY → gui.game_control.reactive_comm.service.SubscriptionStatus.client (Runtime property descriptor)
- gui.game_control.reactive_comm.service.SubscriptionStatus — DECLARES_PROPERTY → gui.game_control.reactive_comm.service.SubscriptionStatus.isSubscribed (Runtime property descriptor)
- gui.game_control.reactive_comm.service.SubscriptionStatus — DECLARES_PROPERTY → gui.game_control.reactive_comm.service.SubscriptionStatus.server (Runtime property descriptor)
- gui.game_control.reactive_comm.service.SubscriptionStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.service.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.service — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.reactive_comm.service — IMPORTS → typing (Runtime module namespace reference)
- gui.game_control.reactive_comm.service — IMPORTS → weakref (Runtime module namespace reference)
- gui.game_control.reactive_comm.service — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:47Z | runtime_introspection | Read-only REPL inventory: 88 symbols and 92 relationships.

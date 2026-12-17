# gui.game_control.reactive_comm runtime API

- Module: gui.game_control.reactive_comm
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:45Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### gui.game_control.reactive_comm

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ChannelsManager", 
    "ReactiveCommunicationService", 
    "Subscription", 
    "SubscriptionClientStatus", 
    "SubscriptionCloseReason", 
    "SubscriptionServerStatus", 
    "SubscriptionStatus", 
    "absolute_import", 
    "channel", 
    "constants", 
    "isChannelNameValid", 
    "manager", 
    "packer", 
    "service"
  ]
}

### gui.game_control.reactive_comm.ChannelsManager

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

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__cancelUnsubscribeCallback

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__handleMessageReceived

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__handleStatusReceived

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__onWebsocketClosed

- Kind: method
- Signature: (self, server, code, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__onWebsocketMessage

- Kind: method
- Signature: (self, code, payload)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__onWebsocketOpened

- Kind: method
- Signature: (self, server)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__setUnsubscribeCallback

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__tryToCreateClient

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__tryToDestroyClient

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__tryToTriggerEvents

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__tryToTriggerEventsByChannel

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager.client

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

### gui.game_control.reactive_comm.ChannelsManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager.getChannelHistory

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager.getChannelStatus

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager.getLastMessage

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager.migrate

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager.subscribe

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager.unsubscribe

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager", 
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

### gui.game_control.reactive_comm.ChannelsManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.ChannelsManager"
}

### gui.game_control.reactive_comm.ReactiveCommunicationService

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

### gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService", 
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

### gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService", 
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

### gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__onServerSettingsChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService", 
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

### gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService", 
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

### gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService", 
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

### gui.game_control.reactive_comm.ReactiveCommunicationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService", 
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

### gui.game_control.reactive_comm.ReactiveCommunicationService.getChannelHistory

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService", 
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

### gui.game_control.reactive_comm.ReactiveCommunicationService.getChannelStatus

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService", 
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

### gui.game_control.reactive_comm.ReactiveCommunicationService.getLastMessageFromChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService", 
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

### gui.game_control.reactive_comm.ReactiveCommunicationService.isChannelSubscriptionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService"
}

### gui.game_control.reactive_comm.ReactiveCommunicationService.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService", 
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

### gui.game_control.reactive_comm.ReactiveCommunicationService.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService", 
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

### gui.game_control.reactive_comm.ReactiveCommunicationService.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService", 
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

### gui.game_control.reactive_comm.ReactiveCommunicationService.subscribeToChannel

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService", 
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

### gui.game_control.reactive_comm.ReactiveCommunicationService.unsubscribeFromChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.ReactiveCommunicationService", 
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

### gui.game_control.reactive_comm.Subscription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Subscription__channel", 
    "_Subscription__em", 
    "channel", 
    "clear", 
    "onClosed", 
    "onMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.reactive_comm.Subscription.channel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.Subscription"
}

### gui.game_control.reactive_comm.Subscription.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.Subscription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/channel.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.SubscriptionClientStatus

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

### gui.game_control.reactive_comm.SubscriptionCloseReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Cancel", 
    "Deleted", 
    "Request", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.reactive_comm.SubscriptionServerStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CachedMessage", 
    "ChannelDeleted", 
    "ChannelsLimit", 
    "NameNotAllowed", 
    "NoCachedMessage", 
    "NotExists", 
    "NotSubscribed", 
    "Subscribed", 
    "UnknownCommand", 
    "Unsubscribed", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "fromString"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.reactive_comm.SubscriptionServerStatus.fromString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.SubscriptionServerStatus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/constants.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.SubscriptionStatus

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

### gui.game_control.reactive_comm.SubscriptionStatus.client

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.SubscriptionStatus"
}

### gui.game_control.reactive_comm.SubscriptionStatus.isSubscribed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.SubscriptionStatus"
}

### gui.game_control.reactive_comm.SubscriptionStatus.server

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.SubscriptionStatus"
}

### gui.game_control.reactive_comm.isChannelNameValid

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/channel.py", 
    "first_line": 20, 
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

- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__cancelUnsubscribeCallback (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__handleMessageReceived (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__handleStatusReceived (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__onWebsocketClosed (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__onWebsocketMessage (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__onWebsocketOpened (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__setUnsubscribeCallback (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__tryToCreateClient (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__tryToDestroyClient (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__tryToTriggerEvents (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager._ChannelsManager__tryToTriggerEventsByChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager.destroy (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager.flush (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager.getChannelHistory (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager.getChannelStatus (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager.getLastMessage (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager.migrate (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager.subscribe (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_METHOD → gui.game_control.reactive_comm.ChannelsManager.unsubscribe (Runtime class dictionary)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_PROPERTY → gui.game_control.reactive_comm.ChannelsManager.client (Runtime property descriptor)
- gui.game_control.reactive_comm.ChannelsManager — DECLARES_PROPERTY → gui.game_control.reactive_comm.ChannelsManager.url (Runtime property descriptor)
- gui.game_control.reactive_comm.ChannelsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__addListeners (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__clear (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__removeListeners (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.ReactiveCommunicationService._ReactiveCommunicationService__update (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.ReactiveCommunicationService.fini (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.ReactiveCommunicationService.getChannelHistory (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.ReactiveCommunicationService.getChannelStatus (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.ReactiveCommunicationService.getLastMessageFromChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.ReactiveCommunicationService.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.ReactiveCommunicationService.onDisconnected (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.ReactiveCommunicationService.onLobbyStarted (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.ReactiveCommunicationService.subscribeToChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService — DECLARES_METHOD → gui.game_control.reactive_comm.ReactiveCommunicationService.unsubscribeFromChannel (Runtime class dictionary)
- gui.game_control.reactive_comm.ReactiveCommunicationService — DECLARES_PROPERTY → gui.game_control.reactive_comm.ReactiveCommunicationService.isChannelSubscriptionAvailable (Runtime property descriptor)
- gui.game_control.reactive_comm.ReactiveCommunicationService — INHERITS → gui.game_control.reactive_comm.channel.ChannelsEventsSender (Runtime class __bases__)
- gui.game_control.reactive_comm.ReactiveCommunicationService — INHERITS → skeletons.gui.game_control.IReactiveCommunicationService (Runtime class __bases__)
- gui.game_control.reactive_comm.SubscriptionClientStatus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.reactive_comm.SubscriptionCloseReason — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.reactive_comm.SubscriptionServerStatus — DECLARES_METHOD → gui.game_control.reactive_comm.SubscriptionServerStatus.fromString (Runtime class dictionary)
- gui.game_control.reactive_comm.SubscriptionServerStatus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.reactive_comm.SubscriptionStatus — DECLARES_PROPERTY → gui.game_control.reactive_comm.SubscriptionStatus.client (Runtime property descriptor)
- gui.game_control.reactive_comm.SubscriptionStatus — DECLARES_PROPERTY → gui.game_control.reactive_comm.SubscriptionStatus.isSubscribed (Runtime property descriptor)
- gui.game_control.reactive_comm.SubscriptionStatus — DECLARES_PROPERTY → gui.game_control.reactive_comm.SubscriptionStatus.server (Runtime property descriptor)
- gui.game_control.reactive_comm.SubscriptionStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.Subscription — DECLARES_METHOD → gui.game_control.reactive_comm.Subscription.clear (Runtime class dictionary)
- gui.game_control.reactive_comm.Subscription — DECLARES_PROPERTY → gui.game_control.reactive_comm.Subscription.channel (Runtime property descriptor)
- gui.game_control.reactive_comm.Subscription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm — IMPORTS → gui.game_control.reactive_comm.channel (Runtime module namespace reference)
- gui.game_control.reactive_comm — IMPORTS → gui.game_control.reactive_comm.constants (Runtime module namespace reference)
- gui.game_control.reactive_comm — IMPORTS → gui.game_control.reactive_comm.manager (Runtime module namespace reference)
- gui.game_control.reactive_comm — IMPORTS → gui.game_control.reactive_comm.packer (Runtime module namespace reference)
- gui.game_control.reactive_comm — IMPORTS → gui.game_control.reactive_comm.service (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:45Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 55 relationships.

# gui.game_control.reactive_comm.channel runtime API

- Module: gui.game_control.reactive_comm.channel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:46Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.game_control.reactive_comm.channel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "Channel", 
    "ChannelsEventsSender", 
    "Event", 
    "Subscription", 
    "SubscriptionStatus", 
    "_channelRegExp", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "deque", 
    "isChannelNameValid", 
    "logging", 
    "packer", 
    "re", 
    "typing", 
    "websocket", 
    "zlib"
  ]
}

### gui.game_control.reactive_comm.channel.Channel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_Channel__clearSubscriptions", 
    "_Channel__clientStatus", 
    "_Channel__eventsSender", 
    "_Channel__messages", 
    "_Channel__name", 
    "_Channel__serverStatus", 
    "_Channel__subscriptions", 
    "_Channel__tryDecompressZip", 
    "addMessage", 
    "addSubscription", 
    "clear", 
    "close", 
    "getLastMessage", 
    "hasSubscription", 
    "isSubscribed", 
    "lastMessage", 
    "messages", 
    "name", 
    "removeSubscription", 
    "setStatus", 
    "status", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.reactive_comm.channel.Channel._Channel__clearSubscriptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:gui.game_control.reactive_comm.constants.SubscriptionCloseReason>"
    ], 
    "filename": "scripts/client/gui/game_control/reactive_comm/channel.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.channel.Channel._Channel__tryDecompressZip

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/channel.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.channel.Channel.addMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/channel.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.channel.Channel.addSubscription

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/channel.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.channel.Channel.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/channel.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.channel.Channel.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/channel.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.channel.Channel.getLastMessage

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "client"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/channel.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.channel.Channel.hasSubscription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

### gui.game_control.reactive_comm.channel.Channel.isSubscribed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

### gui.game_control.reactive_comm.channel.Channel.lastMessage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

### gui.game_control.reactive_comm.channel.Channel.messages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

### gui.game_control.reactive_comm.channel.Channel.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

### gui.game_control.reactive_comm.channel.Channel.removeSubscription

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subscription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/channel.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.channel.Channel.setStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/channel.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.channel.Channel.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.Channel"
}

### gui.game_control.reactive_comm.channel.Channel.subscribe

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "client"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/channel.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.channel.Channel.unsubscribe

- Kind: method
- Signature: (self, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.channel.Channel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "client"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/reactive_comm/channel.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.reactive_comm.channel.ChannelsEventsSender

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

### gui.game_control.reactive_comm.channel.ChannelsEventsSender.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.channel.ChannelsEventsSender", 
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

### gui.game_control.reactive_comm.channel.Subscription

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

### gui.game_control.reactive_comm.channel.Subscription.channel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.Subscription"
}

### gui.game_control.reactive_comm.channel.Subscription.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.reactive_comm.channel.Subscription", 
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

### gui.game_control.reactive_comm.channel.SubscriptionStatus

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

### gui.game_control.reactive_comm.channel.SubscriptionStatus.client

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.SubscriptionStatus"
}

### gui.game_control.reactive_comm.channel.SubscriptionStatus.isSubscribed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.SubscriptionStatus"
}

### gui.game_control.reactive_comm.channel.SubscriptionStatus.server

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.reactive_comm.channel.SubscriptionStatus"
}

### gui.game_control.reactive_comm.channel._logger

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

### gui.game_control.reactive_comm.channel.deque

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

### gui.game_control.reactive_comm.channel.isChannelNameValid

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

- gui.game_control.reactive_comm.channel.ChannelsEventsSender — DECLARES_METHOD → gui.game_control.reactive_comm.channel.ChannelsEventsSender.clear (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.ChannelsEventsSender — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.channel.Channel — DECLARES_METHOD → gui.game_control.reactive_comm.channel.Channel._Channel__clearSubscriptions (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel — DECLARES_METHOD → gui.game_control.reactive_comm.channel.Channel._Channel__tryDecompressZip (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel — DECLARES_METHOD → gui.game_control.reactive_comm.channel.Channel.addMessage (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel — DECLARES_METHOD → gui.game_control.reactive_comm.channel.Channel.addSubscription (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel — DECLARES_METHOD → gui.game_control.reactive_comm.channel.Channel.clear (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel — DECLARES_METHOD → gui.game_control.reactive_comm.channel.Channel.close (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel — DECLARES_METHOD → gui.game_control.reactive_comm.channel.Channel.getLastMessage (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel — DECLARES_METHOD → gui.game_control.reactive_comm.channel.Channel.removeSubscription (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel — DECLARES_METHOD → gui.game_control.reactive_comm.channel.Channel.setStatus (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel — DECLARES_METHOD → gui.game_control.reactive_comm.channel.Channel.subscribe (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel — DECLARES_METHOD → gui.game_control.reactive_comm.channel.Channel.unsubscribe (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Channel — DECLARES_PROPERTY → gui.game_control.reactive_comm.channel.Channel.hasSubscription (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.Channel — DECLARES_PROPERTY → gui.game_control.reactive_comm.channel.Channel.isSubscribed (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.Channel — DECLARES_PROPERTY → gui.game_control.reactive_comm.channel.Channel.lastMessage (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.Channel — DECLARES_PROPERTY → gui.game_control.reactive_comm.channel.Channel.messages (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.Channel — DECLARES_PROPERTY → gui.game_control.reactive_comm.channel.Channel.name (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.Channel — DECLARES_PROPERTY → gui.game_control.reactive_comm.channel.Channel.status (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.Channel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.channel.SubscriptionStatus — DECLARES_PROPERTY → gui.game_control.reactive_comm.channel.SubscriptionStatus.client (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.SubscriptionStatus — DECLARES_PROPERTY → gui.game_control.reactive_comm.channel.SubscriptionStatus.isSubscribed (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.SubscriptionStatus — DECLARES_PROPERTY → gui.game_control.reactive_comm.channel.SubscriptionStatus.server (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.SubscriptionStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.channel.Subscription — DECLARES_METHOD → gui.game_control.reactive_comm.channel.Subscription.clear (Runtime class dictionary)
- gui.game_control.reactive_comm.channel.Subscription — DECLARES_PROPERTY → gui.game_control.reactive_comm.channel.Subscription.channel (Runtime property descriptor)
- gui.game_control.reactive_comm.channel.Subscription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.channel.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.reactive_comm.channel — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.reactive_comm.channel — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.reactive_comm.channel — IMPORTS → gui.game_control.reactive_comm.constants (Runtime module namespace reference)
- gui.game_control.reactive_comm.channel — IMPORTS → gui.game_control.reactive_comm.packer (Runtime module namespace reference)
- gui.game_control.reactive_comm.channel — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.reactive_comm.channel — IMPORTS → re (Runtime module namespace reference)
- gui.game_control.reactive_comm.channel — IMPORTS → typing (Runtime module namespace reference)
- gui.game_control.reactive_comm.channel — IMPORTS → websocket (Runtime module namespace reference)
- gui.game_control.reactive_comm.channel — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:46Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 37 relationships.

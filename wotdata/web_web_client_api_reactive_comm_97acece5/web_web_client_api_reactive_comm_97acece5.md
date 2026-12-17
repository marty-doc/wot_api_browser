# web.web_client_api.reactive_comm runtime API

- Module: web.web_client_api.reactive_comm
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:35Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### web.web_client_api.reactive_comm

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Field", 
    "IReactiveCommunicationService", 
    "ReactiveCommunicationWebApi", 
    "Subscription", 
    "SubscriptionClientStatus", 
    "SubscriptionServerStatus", 
    "W2CSchema", 
    "_SubscriptionSchema", 
    "absolute_import", 
    "adisp", 
    "basestring", 
    "dependency", 
    "listvalues", 
    "w2c", 
    "w2capi", 
    "wg_async"
  ]
}

### web.web_client_api.reactive_comm.Field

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

### web.web_client_api.reactive_comm.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.reactive_comm.Field", 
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

### web.web_client_api.reactive_comm.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.reactive_comm.Field", 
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

### web.web_client_api.reactive_comm.IReactiveCommunicationService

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

### web.web_client_api.reactive_comm.IReactiveCommunicationService.getChannelHistory

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.reactive_comm.IReactiveCommunicationService", 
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

### web.web_client_api.reactive_comm.IReactiveCommunicationService.getChannelStatus

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.reactive_comm.IReactiveCommunicationService", 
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

### web.web_client_api.reactive_comm.IReactiveCommunicationService.getLastMessageFromChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.reactive_comm.IReactiveCommunicationService", 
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

### web.web_client_api.reactive_comm.IReactiveCommunicationService.isChannelSubscriptionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.reactive_comm.IReactiveCommunicationService"
}

### web.web_client_api.reactive_comm.IReactiveCommunicationService.subscribeToChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.reactive_comm.IReactiveCommunicationService", 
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

### web.web_client_api.reactive_comm.IReactiveCommunicationService.unsubscribeFromChannel

- Kind: method
- Signature: (self, subscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.reactive_comm.IReactiveCommunicationService", 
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

### web.web_client_api.reactive_comm.ReactiveCommunicationWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ReactiveCommunicationWebApi__doSubscribe", 
    "_ReactiveCommunicationWebApi__onSubscriptionClosed", 
    "_ReactiveCommunicationWebApi__service", 
    "_finiSubscriptionsHandler", 
    "getHandlers", 
    "isSubscriptionAvailable", 
    "subscribe", 
    "unsubscribe", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.reactive_comm.ReactiveCommunicationWebApi._ReactiveCommunicationWebApi__doSubscribe

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.reactive_comm.ReactiveCommunicationWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.reactive_comm.ReactiveCommunicationWebApi._ReactiveCommunicationWebApi__onSubscriptionClosed

- Kind: method
- Signature: (self, subscription, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.reactive_comm.ReactiveCommunicationWebApi", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subscription", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/reactive_comm/__init__.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.reactive_comm.ReactiveCommunicationWebApi._finiSubscriptionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.reactive_comm.ReactiveCommunicationWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/reactive_comm/__init__.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.reactive_comm.ReactiveCommunicationWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.reactive_comm.ReactiveCommunicationWebApi", 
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

### web.web_client_api.reactive_comm.ReactiveCommunicationWebApi.isSubscriptionAvailable

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.reactive_comm.ReactiveCommunicationWebApi", 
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

### web.web_client_api.reactive_comm.ReactiveCommunicationWebApi.subscribe

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.reactive_comm.ReactiveCommunicationWebApi", 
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

### web.web_client_api.reactive_comm.ReactiveCommunicationWebApi.unsubscribe

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.reactive_comm.ReactiveCommunicationWebApi", 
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

### web.web_client_api.reactive_comm.Subscription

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

### web.web_client_api.reactive_comm.Subscription.channel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.reactive_comm.Subscription"
}

### web.web_client_api.reactive_comm.Subscription.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.reactive_comm.Subscription", 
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

### web.web_client_api.reactive_comm.SubscriptionClientStatus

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

### web.web_client_api.reactive_comm.SubscriptionServerStatus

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

### web.web_client_api.reactive_comm.SubscriptionServerStatus.fromString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.reactive_comm.SubscriptionServerStatus", 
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

### web.web_client_api.reactive_comm.W2CSchema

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

### web.web_client_api.reactive_comm._SubscriptionSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "channel_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.reactive_comm.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.reactive_comm.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.reactive_comm.w2c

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

### web.web_client_api.reactive_comm.w2capi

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

- web.web_client_api.reactive_comm.Field — DECLARES_METHOD → web.web_client_api.reactive_comm.Field.hasType (Runtime class dictionary)
- web.web_client_api.reactive_comm.Field — DECLARES_METHOD → web.web_client_api.reactive_comm.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.reactive_comm.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.reactive_comm.IReactiveCommunicationService — DECLARES_METHOD → web.web_client_api.reactive_comm.IReactiveCommunicationService.getChannelHistory (Runtime class dictionary)
- web.web_client_api.reactive_comm.IReactiveCommunicationService — DECLARES_METHOD → web.web_client_api.reactive_comm.IReactiveCommunicationService.getChannelStatus (Runtime class dictionary)
- web.web_client_api.reactive_comm.IReactiveCommunicationService — DECLARES_METHOD → web.web_client_api.reactive_comm.IReactiveCommunicationService.getLastMessageFromChannel (Runtime class dictionary)
- web.web_client_api.reactive_comm.IReactiveCommunicationService — DECLARES_METHOD → web.web_client_api.reactive_comm.IReactiveCommunicationService.subscribeToChannel (Runtime class dictionary)
- web.web_client_api.reactive_comm.IReactiveCommunicationService — DECLARES_METHOD → web.web_client_api.reactive_comm.IReactiveCommunicationService.unsubscribeFromChannel (Runtime class dictionary)
- web.web_client_api.reactive_comm.IReactiveCommunicationService — DECLARES_PROPERTY → web.web_client_api.reactive_comm.IReactiveCommunicationService.isChannelSubscriptionAvailable (Runtime property descriptor)
- web.web_client_api.reactive_comm.IReactiveCommunicationService — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.reactive_comm.ReactiveCommunicationWebApi — DECLARES_METHOD → web.web_client_api.reactive_comm.ReactiveCommunicationWebApi._ReactiveCommunicationWebApi__doSubscribe (Runtime class dictionary)
- web.web_client_api.reactive_comm.ReactiveCommunicationWebApi — DECLARES_METHOD → web.web_client_api.reactive_comm.ReactiveCommunicationWebApi._ReactiveCommunicationWebApi__onSubscriptionClosed (Runtime class dictionary)
- web.web_client_api.reactive_comm.ReactiveCommunicationWebApi — DECLARES_METHOD → web.web_client_api.reactive_comm.ReactiveCommunicationWebApi._finiSubscriptionsHandler (Runtime class dictionary)
- web.web_client_api.reactive_comm.ReactiveCommunicationWebApi — DECLARES_METHOD → web.web_client_api.reactive_comm.ReactiveCommunicationWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.reactive_comm.ReactiveCommunicationWebApi — DECLARES_METHOD → web.web_client_api.reactive_comm.ReactiveCommunicationWebApi.isSubscriptionAvailable (Runtime class dictionary)
- web.web_client_api.reactive_comm.ReactiveCommunicationWebApi — DECLARES_METHOD → web.web_client_api.reactive_comm.ReactiveCommunicationWebApi.subscribe (Runtime class dictionary)
- web.web_client_api.reactive_comm.ReactiveCommunicationWebApi — DECLARES_METHOD → web.web_client_api.reactive_comm.ReactiveCommunicationWebApi.unsubscribe (Runtime class dictionary)
- web.web_client_api.reactive_comm.ReactiveCommunicationWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.reactive_comm.SubscriptionClientStatus — INHERITS → enum.Enum (Runtime class __bases__)
- web.web_client_api.reactive_comm.SubscriptionServerStatus — DECLARES_METHOD → web.web_client_api.reactive_comm.SubscriptionServerStatus.fromString (Runtime class dictionary)
- web.web_client_api.reactive_comm.SubscriptionServerStatus — INHERITS → enum.Enum (Runtime class __bases__)
- web.web_client_api.reactive_comm.Subscription — DECLARES_METHOD → web.web_client_api.reactive_comm.Subscription.clear (Runtime class dictionary)
- web.web_client_api.reactive_comm.Subscription — DECLARES_PROPERTY → web.web_client_api.reactive_comm.Subscription.channel (Runtime property descriptor)
- web.web_client_api.reactive_comm.Subscription — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.reactive_comm.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.reactive_comm._SubscriptionSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.reactive_comm.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.reactive_comm — IMPORTS → adisp (Runtime module namespace reference)
- web.web_client_api.reactive_comm — IMPORTS → helpers.dependency (Runtime module namespace reference)
- web.web_client_api.reactive_comm — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:35Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 30 relationships.

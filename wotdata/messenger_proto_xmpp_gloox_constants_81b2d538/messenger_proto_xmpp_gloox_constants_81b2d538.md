# messenger.proto.xmpp.gloox_constants runtime API

- Module: messenger.proto.xmpp.gloox_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:30Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.gloox_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "CHAT_STATE", 
    "CONNECTION_IMPL_TYPE", 
    "CONNECTION_STATE", 
    "DISCONNECT_REASON", 
    "ERROR_TYPE", 
    "GLOOX_EVENT", 
    "GLOOX_EVENTS_NAMES", 
    "INBOUND_SUB_BATCH_SIZE", 
    "INBOUND_SUB_INTERVAL", 
    "IQ_TYPE", 
    "LOG_LEVEL", 
    "LOG_SOURCE", 
    "MESSAGE_TYPE", 
    "MESSAGE_TYPE_ATTR", 
    "MESSAGE_TYPE_TO_ATTR", 
    "PRESENCE", 
    "PRESENCES_NAMES", 
    "PRESENCES_ORDER", 
    "ROSTER_CONTEXT", 
    "SUBSCRIPTION", 
    "SUBSCRIPTION_NAMES", 
    "_XmppClient", 
    "absolute_import", 
    "viewitems"
  ]
}

### messenger.proto.xmpp.gloox_constants.CHAT_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "COMPOSING", 
    "GONE", 
    "INACTIVE", 
    "PAUSED", 
    "RANGE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.gloox_constants.CONNECTION_IMPL_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BOSH", 
    "TCP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.gloox_constants.CONNECTION_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AUTHENTICATING", 
    "CONNECTED", 
    "CONNECTING", 
    "DISCONNECTED", 
    "INITIALIZING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.gloox_constants.DISCONNECT_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AUTHENTICATION", 
    "BY_REQUEST", 
    "OTHER_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.gloox_constants.ERROR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AUTH", 
    "CANCEL", 
    "MODIFY", 
    "WAIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.gloox_constants.GLOOX_EVENT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "CONNECTED", 
    "DISCONNECTED", 
    "IQ", 
    "LOG", 
    "LOGIN", 
    "MESSAGE", 
    "MESSAGE_ERROR", 
    "PRESENCE", 
    "PRESENCE_ERROR", 
    "ROSTER_ITEM_REMOVED", 
    "ROSTER_ITEM_SET", 
    "ROSTER_QUERY", 
    "ROSTER_RESULT", 
    "SUBSCRIPTION_REQUEST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.gloox_constants.INBOUND_SUB_BATCH_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.gloox_constants.INBOUND_SUB_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.gloox_constants.IQ_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ERROR", 
    "GET", 
    "INVALID", 
    "RESULT", 
    "SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.gloox_constants.LOG_LEVEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DEBUG", 
    "ERROR", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.gloox_constants.LOG_SOURCE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CLIENT", 
    "CLIENT_BASE", 
    "COMPONENT", 
    "CONNECTION_BOSH", 
    "CONNECTION_HTTP_PROXY", 
    "CONNECTION_S5_PROXY", 
    "CONNECTION_TCP_BASE", 
    "CONNECTION_TCP_CLIENT", 
    "CONNECTION_TCP_SERVER", 
    "CONNECTION_TLS", 
    "DND", 
    "PARSER", 
    "S5B_MANAGER", 
    "S5_BYTES_STREAM", 
    "UNKNOWN", 
    "USER", 
    "XML_INCOMING", 
    "XML_OUTGOING", 
    "XML_STREAM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.gloox_constants.MESSAGE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CHAT", 
    "ERROR", 
    "GROUPCHAT", 
    "HEADLINE", 
    "INVALID", 
    "NORMAL", 
    "RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.gloox_constants.MESSAGE_TYPE_ATTR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CHAT", 
    "ERROR", 
    "GROUPCHAT", 
    "NORMAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.gloox_constants.PRESENCE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AVAILABLE", 
    "AWAY", 
    "CHAT", 
    "DND", 
    "OFFLINE", 
    "RANGE", 
    "UNAVAILABLE", 
    "UNKNOWN", 
    "XA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.gloox_constants.ROSTER_CONTEXT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "PUSH_ROSTER_ITEM", 
    "REMOVE_ROSTER_ITEM", 
    "REQUEST_ROSTER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.gloox_constants.SUBSCRIPTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "OFF", 
    "ON", 
    "PENDING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.gloox_constants._XmppClient

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "ConnectionState", 
    "DISCONNECT_AUTHENTICATION", 
    "DISCONNECT_BY_REQUEST", 
    "DISCONNECT_OTHER_ERROR", 
    "DisconnectReason", 
    "IQ", 
    "IQ_TYPE_ERROR", 
    "IQ_TYPE_GET", 
    "IQ_TYPE_INVALID", 
    "IQ_TYPE_RESULT", 
    "IQ_TYPE_SET", 
    "LOG_LEVEL_DEBUG", 
    "LOG_LEVEL_ERROR", 
    "LOG_LEVEL_WARNING", 
    "LogLevel", 
    "PRESENCE_AVAILABLE", 
    "PRESENCE_AWAY", 
    "PRESENCE_CHAT", 
    "PRESENCE_DND", 
    "PRESENCE_UNAVAILABLE", 
    "PRESENCE_UNKNOWN", 
    "PRESENCE_XA", 
    "Presence", 
    "STATE_AUTHENTICATING", 
    "STATE_CONNECTED", 
    "STATE_CONNECTING", 
    "STATE_DISCONNECTED", 
    "STATE_INITIALIZING", 
    "SUBSCRIPTION_OFF", 
    "SUBSCRIPTION_ON", 
    "SUBSCRIPTION_PENDING", 
    "Subscription", 
    "add", 
    "addStanzaFilter", 
    "connect", 
    "connectBosh", 
    "connectionState", 
    "fullJid", 
    "login", 
    "onConnect", 
    "onDisconnect", 
    "onHandleIq", 
    "onHandleMsg", 
    "onHandleMsgError", 
    "onHandlePresence", 
    "onHandlePresenceError", 
    "onLog", 
    "onNewRosterItem", 
    "onReady", 
    "onRosterItemRemove", 
    "onRosterQuerySend", 
    "onRosterResultReceived", 
    "onSubscribe", 
    "presence", 
    "remove", 
    "removeStanzaFilter", 
    "sendCustomMessage", 
    "sendCustomPresence", 
    "sendCustomQuery", 
    "sendMUCPresence", 
    "setSubscribed", 
    "setUnsubscribed", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### messenger.proto.xmpp.gloox_constants._XmppClient.add

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

add(self: BigWorld.XmppClient, bareJid: unicode, name: Optional[unicode] = None, groups: Optional[BW::ScriptObject] = None) -> None


Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "add(self: BigWorld.XmppClient, bareJid: unicode, name: Optional[unicode] = None, groups: Optional[BW::ScriptObject] = None) -> None\n", 
    "kind": "native_callable"
  }
}

### messenger.proto.xmpp.gloox_constants._XmppClient.addStanzaFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStanzaFilter(self: BigWorld.XmppClient, arg0: unicode, arg1: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addStanzaFilter(self: BigWorld.XmppClient, arg0: unicode, arg1: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### messenger.proto.xmpp.gloox_constants._XmppClient.connect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

connect(self: BigWorld.XmppClient, fullJid: unicode, host: Optional[unicode] = None, port: Optional[int] = None) -> None


Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "connect(self: BigWorld.XmppClient, fullJid: unicode, host: Optional[unicode] = None, port: Optional[int] = None) -> None\n", 
    "kind": "native_callable"
  }
}

### messenger.proto.xmpp.gloox_constants._XmppClient.connectBosh

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

connectBosh(self: BigWorld.XmppClient, fullJid: unicode, host: unicode, port: int, path: unicode, xmppHost: Optional[unicode] = None, xmppPort: Optional[int] = None) -> None


Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "connectBosh(self: BigWorld.XmppClient, fullJid: unicode, host: unicode, port: int, path: unicode, xmppHost: Optional[unicode] = None, xmppPort: Optional[int] = None) -> None\n", 
    "kind": "native_callable"
  }
}

### messenger.proto.xmpp.gloox_constants._XmppClient.connectionState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

### messenger.proto.xmpp.gloox_constants._XmppClient.fullJid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

### messenger.proto.xmpp.gloox_constants._XmppClient.login

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

login(self: BigWorld.XmppClient, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "login(self: BigWorld.XmppClient, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### messenger.proto.xmpp.gloox_constants._XmppClient.onConnect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

### messenger.proto.xmpp.gloox_constants._XmppClient.onDisconnect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

### messenger.proto.xmpp.gloox_constants._XmppClient.onHandleIq

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

### messenger.proto.xmpp.gloox_constants._XmppClient.onHandleMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

### messenger.proto.xmpp.gloox_constants._XmppClient.onHandleMsgError

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

### messenger.proto.xmpp.gloox_constants._XmppClient.onHandlePresence

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

### messenger.proto.xmpp.gloox_constants._XmppClient.onHandlePresenceError

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

### messenger.proto.xmpp.gloox_constants._XmppClient.onLog

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

### messenger.proto.xmpp.gloox_constants._XmppClient.onNewRosterItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

### messenger.proto.xmpp.gloox_constants._XmppClient.onReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

### messenger.proto.xmpp.gloox_constants._XmppClient.onRosterItemRemove

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

### messenger.proto.xmpp.gloox_constants._XmppClient.onRosterQuerySend

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

### messenger.proto.xmpp.gloox_constants._XmppClient.onRosterResultReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

### messenger.proto.xmpp.gloox_constants._XmppClient.onSubscribe

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

### messenger.proto.xmpp.gloox_constants._XmppClient.presence

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient"
}

### messenger.proto.xmpp.gloox_constants._XmppClient.remove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

remove(self: BigWorld.XmppClient, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "remove(self: BigWorld.XmppClient, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### messenger.proto.xmpp.gloox_constants._XmppClient.removeStanzaFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeStanzaFilter(self: BigWorld.XmppClient, arg0: int) -> bool


Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeStanzaFilter(self: BigWorld.XmppClient, arg0: int) -> bool\n", 
    "kind": "native_callable"
  }
}

### messenger.proto.xmpp.gloox_constants._XmppClient.sendCustomMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

sendCustomMessage(self: BigWorld.XmppClient, arg0: int, arg1: unicode, arg2: unicode, arg3: unicode) -> None


Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "sendCustomMessage(self: BigWorld.XmppClient, arg0: int, arg1: unicode, arg2: unicode, arg3: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### messenger.proto.xmpp.gloox_constants._XmppClient.sendCustomPresence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

sendCustomPresence(self: BigWorld.XmppClient, presence: int, to: unicode = u'', extsClient: unicode = u'', status: BW::ScriptTuple = ()) -> None


Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "sendCustomPresence(self: BigWorld.XmppClient, presence: int, to: unicode = u'', extsClient: unicode = u'', status: BW::ScriptTuple = ()) -> None\n", 
    "kind": "native_callable"
  }
}

### messenger.proto.xmpp.gloox_constants._XmppClient.sendCustomQuery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

sendCustomQuery(self: BigWorld.XmppClient, arg0: int, arg1: unicode, arg2: unicode) -> unicode


Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "sendCustomQuery(self: BigWorld.XmppClient, arg0: int, arg1: unicode, arg2: unicode) -> unicode\n", 
    "kind": "native_callable"
  }
}

### messenger.proto.xmpp.gloox_constants._XmppClient.sendMUCPresence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

sendMUCPresence(self: BigWorld.XmppClient, presence: int, to: unicode = u'', password: unicode = u'') -> None


Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "sendMUCPresence(self: BigWorld.XmppClient, presence: int, to: unicode = u'', password: unicode = u'') -> None\n", 
    "kind": "native_callable"
  }
}

### messenger.proto.xmpp.gloox_constants._XmppClient.setSubscribed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setSubscribed(self: BigWorld.XmppClient, bareJid: unicode, message: Optional[unicode] = None) -> None


Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setSubscribed(self: BigWorld.XmppClient, bareJid: unicode, message: Optional[unicode] = None) -> None\n", 
    "kind": "native_callable"
  }
}

### messenger.proto.xmpp.gloox_constants._XmppClient.setUnsubscribed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setUnsubscribed(self: BigWorld.XmppClient, bareJid: unicode, message: Optional[unicode] = None) -> None


Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setUnsubscribed(self: BigWorld.XmppClient, bareJid: unicode, message: Optional[unicode] = None) -> None\n", 
    "kind": "native_callable"
  }
}

### messenger.proto.xmpp.gloox_constants._XmppClient.subscribe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

subscribe(self: BigWorld.XmppClient, bareJid: unicode, message: Optional[unicode] = None) -> None


Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "subscribe(self: BigWorld.XmppClient, bareJid: unicode, message: Optional[unicode] = None) -> None\n", 
    "kind": "native_callable"
  }
}

### messenger.proto.xmpp.gloox_constants._XmppClient.unsubscribe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

unsubscribe(self: BigWorld.XmppClient, bareJid: unicode, message: Optional[unicode] = None) -> None


Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_constants._XmppClient", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "unsubscribe(self: BigWorld.XmppClient, bareJid: unicode, message: Optional[unicode] = None) -> None\n", 
    "kind": "native_callable"
  }
}

### messenger.proto.xmpp.gloox_constants.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.xmpp.gloox_constants.CHAT_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.CONNECTION_IMPL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.CONNECTION_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.DISCONNECT_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.ERROR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.GLOOX_EVENT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.IQ_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.LOG_LEVEL — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.LOG_SOURCE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.MESSAGE_TYPE_ATTR — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.MESSAGE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.PRESENCE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.ROSTER_CONTEXT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants.SUBSCRIPTION — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_METHOD → messenger.proto.xmpp.gloox_constants._XmppClient.add (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_METHOD → messenger.proto.xmpp.gloox_constants._XmppClient.addStanzaFilter (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_METHOD → messenger.proto.xmpp.gloox_constants._XmppClient.connect (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_METHOD → messenger.proto.xmpp.gloox_constants._XmppClient.connectBosh (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_METHOD → messenger.proto.xmpp.gloox_constants._XmppClient.login (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_METHOD → messenger.proto.xmpp.gloox_constants._XmppClient.remove (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_METHOD → messenger.proto.xmpp.gloox_constants._XmppClient.removeStanzaFilter (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_METHOD → messenger.proto.xmpp.gloox_constants._XmppClient.sendCustomMessage (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_METHOD → messenger.proto.xmpp.gloox_constants._XmppClient.sendCustomPresence (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_METHOD → messenger.proto.xmpp.gloox_constants._XmppClient.sendCustomQuery (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_METHOD → messenger.proto.xmpp.gloox_constants._XmppClient.sendMUCPresence (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_METHOD → messenger.proto.xmpp.gloox_constants._XmppClient.setSubscribed (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_METHOD → messenger.proto.xmpp.gloox_constants._XmppClient.setUnsubscribed (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_METHOD → messenger.proto.xmpp.gloox_constants._XmppClient.subscribe (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_METHOD → messenger.proto.xmpp.gloox_constants._XmppClient.unsubscribe (Runtime class dictionary)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_PROPERTY → messenger.proto.xmpp.gloox_constants._XmppClient.connectionState (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_PROPERTY → messenger.proto.xmpp.gloox_constants._XmppClient.fullJid (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_PROPERTY → messenger.proto.xmpp.gloox_constants._XmppClient.onConnect (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_PROPERTY → messenger.proto.xmpp.gloox_constants._XmppClient.onDisconnect (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_PROPERTY → messenger.proto.xmpp.gloox_constants._XmppClient.onHandleIq (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_PROPERTY → messenger.proto.xmpp.gloox_constants._XmppClient.onHandleMsg (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_PROPERTY → messenger.proto.xmpp.gloox_constants._XmppClient.onHandleMsgError (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_PROPERTY → messenger.proto.xmpp.gloox_constants._XmppClient.onHandlePresence (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_PROPERTY → messenger.proto.xmpp.gloox_constants._XmppClient.onHandlePresenceError (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_PROPERTY → messenger.proto.xmpp.gloox_constants._XmppClient.onLog (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_PROPERTY → messenger.proto.xmpp.gloox_constants._XmppClient.onNewRosterItem (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_PROPERTY → messenger.proto.xmpp.gloox_constants._XmppClient.onReady (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_PROPERTY → messenger.proto.xmpp.gloox_constants._XmppClient.onRosterItemRemove (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_PROPERTY → messenger.proto.xmpp.gloox_constants._XmppClient.onRosterQuerySend (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_PROPERTY → messenger.proto.xmpp.gloox_constants._XmppClient.onRosterResultReceived (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_PROPERTY → messenger.proto.xmpp.gloox_constants._XmppClient.onSubscribe (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient — DECLARES_PROPERTY → messenger.proto.xmpp.gloox_constants._XmppClient.presence (Runtime property descriptor)
- messenger.proto.xmpp.gloox_constants._XmppClient — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_constants — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:30Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 48 relationships.

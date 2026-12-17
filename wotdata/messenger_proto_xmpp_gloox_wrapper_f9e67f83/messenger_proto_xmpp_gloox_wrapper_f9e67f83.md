# messenger.proto.xmpp.gloox_wrapper runtime API

- Module: messenger.proto.xmpp.gloox_wrapper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:31Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.gloox_wrapper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "CLIENT_LOG_AREA", 
    "CONNECTION_STATE", 
    "ClientDecorator", 
    "ClientEventsHandler", 
    "ClientHolder", 
    "ContactBareJID", 
    "DISCONNECT_REASON", 
    "GLOOX_EVENT", 
    "INBOUND_SUB_BATCH_SIZE", 
    "INBOUND_SUB_INTERVAL", 
    "JID", 
    "LOG_CURRENT_EXCEPTION", 
    "PRESENCE", 
    "Resource", 
    "_GLOOX_EVENTS_LISTENERS", 
    "absolute_import", 
    "defaultdict", 
    "g_logOutput", 
    "makeClanInfo", 
    "makeMucInfo", 
    "makeWGInfoFromPresence", 
    "unicode_from_utf8", 
    "weakref"
  ]
}

### messenger.proto.xmpp.gloox_wrapper.CLIENT_LOG_AREA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BLOCK_LIST", 
    "CONNECTION", 
    "GENERIC", 
    "GLOOX_SOURCE", 
    "GLOOX_XML", 
    "GROUP", 
    "LOGIN", 
    "MESSAGE", 
    "OBSOLETE", 
    "PY_WRAPPER", 
    "RESOURCE", 
    "ROSTER", 
    "SETTINGS", 
    "SUBSCRIPTION", 
    "SYNC", 
    "TOKEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.gloox_wrapper.CONNECTION_STATE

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

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_ClientDecorator__cancelInboundSubsCallback", 
    "_ClientDecorator__fireInboundSubsEvent", 
    "_ClientDecorator__handleEvent", 
    "_ClientDecorator__invokeInboundSubsCallback", 
    "approveSubscription", 
    "askSubscription", 
    "cancelSubscription", 
    "connect", 
    "connectBosh", 
    "disconnect", 
    "fini", 
    "getClientPresence", 
    "getConnectionAddress", 
    "getConnectionState", 
    "init", 
    "isConnected", 
    "isConnecting", 
    "isDisconnected", 
    "login", 
    "onConnected", 
    "onDisconnected", 
    "onHandleIq", 
    "onHandleMsg", 
    "onHandleMsgError", 
    "onHandlePresence", 
    "onHandlePresenceError", 
    "onLog", 
    "onLogin", 
    "onRosterItemRemoved", 
    "onRosterItemSet", 
    "onRosterQuerySend", 
    "onRosterResultReceived", 
    "onSubscriptionRequest", 
    "registerHandler", 
    "removeContactFromRoster", 
    "removeSubscribeTo", 
    "sendIQ", 
    "sendMUCPresence", 
    "sendMessage", 
    "sendPresence", 
    "setClientPresence", 
    "setContactToRoster", 
    "unregisterHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator._ClientDecorator__cancelInboundSubsCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator._ClientDecorator__fireInboundSubsEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator._ClientDecorator__handleEvent

- Kind: method
- Signature: (self, eventName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator._ClientDecorator__invokeInboundSubsCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.approveSubscription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.askSubscription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.cancelSubscription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.connect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "jid", 
      "host", 
      "port"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "-1"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.connectBosh

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "jid", 
      "host", 
      "port", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "-1", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.getClientPresence

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.getConnectionAddress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.getConnectionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.isConnecting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.login

- Kind: method
- Signature: (self, password)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onDisconnected

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "description"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:BigWorld.DisconnectReason>", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandleIq

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "iqID", 
      "iqType", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandleMsg

- Kind: method
- Signature: (self, msgID, msgType, body, jidFrom, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "msgID", 
      "msgType", 
      "body", 
      "jidFrom", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandleMsgError

- Kind: method
- Signature: (self, msgID, msgType, jidFrom, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "msgID", 
      "msgType", 
      "jidFrom", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandlePresence

- Kind: method
- Signature: (self, jid, priority, status, presence, wgexts, mucInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "jid", 
      "priority", 
      "status", 
      "presence", 
      "wgexts", 
      "mucInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandlePresenceError

- Kind: method
- Signature: (self, jid, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onLog

- Kind: method
- Signature: (self, level, source, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "level", 
      "source", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onRosterItemRemoved

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onRosterItemSet

- Kind: method
- Signature: (self, jid, name, groups, to, from_, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "jid", 
      "name", 
      "groups", 
      "to", 
      "from_", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onRosterQuerySend

- Kind: method
- Signature: (self, iqID, jid, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "iqID", 
      "jid", 
      "context"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onRosterResultReceived

- Kind: method
- Signature: (self, roster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roster"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onSubscriptionRequest

- Kind: method
- Signature: (self, jid, message, nickname, wgexts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "jid", 
      "message", 
      "nickname", 
      "wgexts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.registerHandler

- Kind: method
- Signature: (self, event, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.removeContactFromRoster

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.removeSubscribeTo

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.sendIQ

- Kind: method
- Signature: (self, query)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "query"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.sendMUCPresence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "query", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.sendMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.sendPresence

- Kind: method
- Signature: (self, query)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "query"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.setClientPresence

- Kind: method
- Signature: (self, presence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presence"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.setContactToRoster

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "jid", 
      "name", 
      "groups"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientDecorator.unregisterHandler

- Kind: method
- Signature: (self, event, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_client", 
    "clear", 
    "registerHandlers", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

### messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 578, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_clearClient", 
    "_client", 
    "_setClient", 
    "client"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.gloox_wrapper.ClientHolder._clearClient

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientHolder._client

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientHolder", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16471, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientHolder._setClient

- Kind: method
- Signature: (cls, client)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "client"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ClientHolder.client

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.ClientHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/gloox_wrapper.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.ContactBareJID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.jid.BareJID", 
    "messenger.proto.xmpp.jid._DatabaseIDGetter"
  ]
}

### messenger.proto.xmpp.gloox_wrapper.DISCONNECT_REASON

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

### messenger.proto.xmpp.gloox_wrapper.GLOOX_EVENT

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

### messenger.proto.xmpp.gloox_wrapper.INBOUND_SUB_BATCH_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.gloox_wrapper.INBOUND_SUB_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.gloox_wrapper.JID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_resource", 
    "getBareJID", 
    "getResource", 
    "setJID", 
    "setResource"
  ], 
  "bases": [
    "messenger.proto.xmpp.jid.BareJID"
  ]
}

### messenger.proto.xmpp.gloox_wrapper.JID.getBareJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.JID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.JID.getResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.JID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.JID.setJID

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.JID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.JID.setResource

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.JID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.LOG_CURRENT_EXCEPTION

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

### messenger.proto.xmpp.gloox_wrapper.PRESENCE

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

### messenger.proto.xmpp.gloox_wrapper.Resource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_Resource__mucInfo", 
    "_Resource__order", 
    "_Resource__wgExts", 
    "getBanInfo", 
    "getClanInfo", 
    "getClientInfo", 
    "getMucInfo", 
    "getOrder", 
    "getTags", 
    "getWgDatabaseID", 
    "getWgNickname", 
    "message", 
    "presence", 
    "priority", 
    "replace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.gloox_wrapper.Resource.getBanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.Resource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.Resource.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.Resource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.Resource.getClientInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.Resource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.Resource.getMucInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.Resource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.Resource.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.Resource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.Resource.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.Resource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.Resource.getWgDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.Resource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.Resource.getWgNickname

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.Resource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.Resource.replace

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.gloox_wrapper.Resource", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/resources.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### messenger.proto.xmpp.gloox_wrapper.g_logOutput

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

### messenger.proto.xmpp.gloox_wrapper.makeClanInfo

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/wrappers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.makeMucInfo

- Kind: function
- Signature: (info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/wrappers.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.makeWGInfoFromPresence

- Kind: function
- Signature: (info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/extensions/wg_items.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.gloox_wrapper.unicode_from_utf8

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "utf8str", 
      "unicodeNormalForm"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "NFKC"
    ], 
    "filename": "scripts/common/external_strings_utils.py", 
    "first_line": 161, 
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

- messenger.proto.xmpp.gloox_wrapper.CLIENT_LOG_AREA — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.CONNECTION_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator._ClientDecorator__cancelInboundSubsCallback (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator._ClientDecorator__fireInboundSubsEvent (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator._ClientDecorator__handleEvent (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator._ClientDecorator__invokeInboundSubsCallback (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.approveSubscription (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.askSubscription (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.cancelSubscription (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.connect (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.connectBosh (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.disconnect (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.fini (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.getClientPresence (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.getConnectionAddress (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.getConnectionState (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.init (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.isConnected (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.isConnecting (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.isDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.login (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onConnected (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandleIq (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandleMsg (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandleMsgError (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandlePresence (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onHandlePresenceError (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onLog (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onLogin (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onRosterItemRemoved (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onRosterItemSet (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onRosterQuerySend (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onRosterResultReceived (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.onSubscriptionRequest (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.registerHandler (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.removeContactFromRoster (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.removeSubscribeTo (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.sendIQ (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.sendMUCPresence (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.sendMessage (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.sendPresence (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.setClientPresence (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.setContactToRoster (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientDecorator.unregisterHandler (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientDecorator — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientHolder._clearClient (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientHolder._client (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientHolder._setClient (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientHolder — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.ClientHolder.client (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.ClientHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.ContactBareJID — INHERITS → messenger.proto.xmpp.jid.BareJID (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.ContactBareJID — INHERITS → messenger.proto.xmpp.jid._DatabaseIDGetter (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.DISCONNECT_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.GLOOX_EVENT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.JID — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.JID.getBareJID (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.JID — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.JID.getResource (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.JID — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.JID.setJID (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.JID — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.JID.setResource (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.JID — INHERITS → messenger.proto.xmpp.jid.BareJID (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.PRESENCE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.Resource — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.Resource.getBanInfo (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.Resource — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.Resource.getClanInfo (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.Resource — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.Resource.getClientInfo (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.Resource — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.Resource.getMucInfo (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.Resource — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.Resource.getOrder (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.Resource — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.Resource.getTags (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.Resource — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.Resource.getWgDatabaseID (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.Resource — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.Resource.getWgNickname (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.Resource — DECLARES_METHOD → messenger.proto.xmpp.gloox_wrapper.Resource.replace (Runtime class dictionary)
- messenger.proto.xmpp.gloox_wrapper.Resource — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- messenger.proto.xmpp.gloox_wrapper — EXPOSES_RUNTIME_INSTANCE → messenger.proto.xmpp.log_output._LogOutputDecorator (Instance found in module global namespace)
- messenger.proto.xmpp.gloox_wrapper — IMPORTS → BigWorld (Runtime module namespace reference)
- messenger.proto.xmpp.gloox_wrapper — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:31Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 79 relationships.

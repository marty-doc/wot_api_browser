# messenger.proto.xmpp.plugin runtime API

- Module: messenger.proto.xmpp.plugin
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:42Z
- Symbols: 205
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.plugin

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ClientDecorator", 
    "ConnectionHandler", 
    "ContactsManager", 
    "IProtoPlugin", 
    "LogHandler", 
    "MessagesManager", 
    "NicknameResolver", 
    "XmppClanListener", 
    "XmppPlugin", 
    "absolute_import", 
    "g_settings"
  ]
}

### messenger.proto.xmpp.plugin.ClientDecorator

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

### messenger.proto.xmpp.plugin.ClientDecorator._ClientDecorator__cancelInboundSubsCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator._ClientDecorator__fireInboundSubsEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator._ClientDecorator__handleEvent

- Kind: method
- Signature: (self, eventName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator._ClientDecorator__invokeInboundSubsCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.approveSubscription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.askSubscription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.cancelSubscription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.connect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.connectBosh

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.getClientPresence

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.getConnectionAddress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.getConnectionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.isConnecting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.login

- Kind: method
- Signature: (self, password)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.onDisconnected

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.onHandleIq

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.onHandleMsg

- Kind: method
- Signature: (self, msgID, msgType, body, jidFrom, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.onHandleMsgError

- Kind: method
- Signature: (self, msgID, msgType, jidFrom, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.onHandlePresence

- Kind: method
- Signature: (self, jid, priority, status, presence, wgexts, mucInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.onHandlePresenceError

- Kind: method
- Signature: (self, jid, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.onLog

- Kind: method
- Signature: (self, level, source, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.onLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.onRosterItemRemoved

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.onRosterItemSet

- Kind: method
- Signature: (self, jid, name, groups, to, from_, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.onRosterQuerySend

- Kind: method
- Signature: (self, iqID, jid, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.onRosterResultReceived

- Kind: method
- Signature: (self, roster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.onSubscriptionRequest

- Kind: method
- Signature: (self, jid, message, nickname, wgexts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.registerHandler

- Kind: method
- Signature: (self, event, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.removeContactFromRoster

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.removeSubscribeTo

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.sendIQ

- Kind: method
- Signature: (self, query)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.sendMUCPresence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.sendMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.sendPresence

- Kind: method
- Signature: (self, query)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.setClientPresence

- Kind: method
- Signature: (self, presence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.setContactToRoster

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ClientDecorator.unregisterHandler

- Kind: method
- Signature: (self, event, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ClientDecorator", 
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

### messenger.proto.xmpp.plugin.ConnectionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_ConnectionHandler__cancelConnectingWatchdog", 
    "_ConnectionHandler__cancelReconnectCallback", 
    "_ConnectionHandler__cancelReqTokenCallback", 
    "_ConnectionHandler__doConnect", 
    "_ConnectionHandler__doLogin", 
    "_ConnectionHandler__doNextConnect", 
    "_ConnectionHandler__doNextLogin", 
    "_ConnectionHandler__handleConnect", 
    "_ConnectionHandler__handleDisconnect", 
    "_ConnectionHandler__handleIQ", 
    "_ConnectionHandler__handleLogin", 
    "_ConnectionHandler__handleTokenError", 
    "_ConnectionHandler__invokeConnectFailedEvent", 
    "_ConnectionHandler__loadConnectingWatchdog", 
    "_ConnectionHandler__onConnectingWatchdog", 
    "_ConnectionHandler__onPingTimeout", 
    "_ConnectionHandler__onPingTimeoutConfirmed", 
    "_ConnectionHandler__sendPing", 
    "_ConnectionHandler__startPing", 
    "_ConnectionHandler__stopPing", 
    "clear", 
    "connect", 
    "connectionMgr", 
    "disconnect", 
    "isInGameServer", 
    "registerHandlers", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
  ]
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__cancelConnectingWatchdog

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__cancelReconnectCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__cancelReqTokenCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__doConnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__doLogin

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__doNextConnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__doNextLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleConnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleDisconnect

- Kind: method
- Signature: (self, reason, description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "description"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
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
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleTokenError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__invokeConnectFailedEvent

- Kind: method
- Signature: (self, tries)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tries"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__loadConnectingWatchdog

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__onConnectingWatchdog

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__onPingTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__onPingTimeoutConfirmed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__sendPing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__startPing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__stopPing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler.connect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler.isInGameServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ConnectionHandler.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ConnectionHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "_ContactsManager__addTasks", 
    "_ContactsManager__cooldown", 
    "_ContactsManager__handleConnected", 
    "_ContactsManager__handleDisconnected", 
    "_ContactsManager__handleIQ", 
    "_ContactsManager__handlePresence", 
    "_ContactsManager__handleRosterItemRemoved", 
    "_ContactsManager__handleRosterItemSet", 
    "_ContactsManager__handleRosterQuery", 
    "_ContactsManager__handleRosterResult", 
    "_ContactsManager__handleSubscriptionRequest", 
    "_ContactsManager__makeChangeGroupsChain", 
    "_ContactsManager__makeRemoveItemsByGroupChain", 
    "_ContactsManager__me_onPluginConnectFailed", 
    "_ContactsManager__ms_onUserPreferencesUpdated", 
    "_ContactsManager__onSeqTaskRequested", 
    "_ContactsManager__onSeqsInited", 
    "_ContactsManager__presence", 
    "_ContactsManager__rqRestrictions", 
    "_ContactsManager__seq", 
    "_ContactsManager__subsBatch", 
    "_ContactsManager__subsRestrictions", 
    "_ContactsManager__tasks", 
    "_ContactsManager__us_onRestoredFromCache", 
    "_ContactsManager__voip", 
    "_checkCooldown", 
    "_processCooldown", 
    "addFriend", 
    "addGroup", 
    "addIgnored", 
    "approveFriendship", 
    "canApproveFriendship", 
    "canCancelFriendship", 
    "cancelFriendship", 
    "clear", 
    "getFriendshipRqs", 
    "getUserScope", 
    "isInited", 
    "moveFriendToGroup", 
    "playerCtx", 
    "registerHandlers", 
    "removeFriend", 
    "removeGroup", 
    "removeIgnored", 
    "removeNote", 
    "renameGroup", 
    "requestFriendship", 
    "setMuted", 
    "setNote", 
    "switch", 
    "unregisterHandlers", 
    "unsetMuted", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
  ]
}

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__addTasks

- Kind: method
- Signature: (self, actionID, jid, shadowMode, *tasks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "actionID", 
      "jid", 
      "shadowMode"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 919, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 936, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleDisconnected

- Kind: method
- Signature: (self, reason, description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "description"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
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
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handlePresence

- Kind: method
- Signature: (self, jid, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleRosterItemRemoved

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleRosterItemSet

- Kind: method
- Signature: (self, jid, name, groups, sub, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "jid", 
      "name", 
      "groups", 
      "sub", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleRosterQuery

- Kind: method
- Signature: (self, iqID, jid, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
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
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleRosterResult

- Kind: method
- Signature: (self, generator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "generator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleSubscriptionRequest

- Kind: method
- Signature: (self, subs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__makeChangeGroupsChain

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "exclude", 
      "include"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 892, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__makeRemoveItemsByGroupChain

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 908, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__me_onPluginConnectFailed

- Kind: method
- Signature: (self, protoType, _, tries)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "protoType", 
      "_", 
      "tries"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__ms_onUserPreferencesUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 1095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__onSeqTaskRequested

- Kind: method
- Signature: (self, task)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "task"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 1053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__onSeqsInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__us_onRestoredFromCache

- Kind: method
- Signature: (self, stateGenerator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateGenerator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager._checkCooldown

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager._processCooldown

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.addFriend

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.addGroup

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.addIgnored

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.approveFriendship

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.canApproveFriendship

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.canCancelFriendship

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.cancelFriendship

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.getFriendshipRqs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.getUserScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.moveFriendToGroup

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.registerHandlers

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/notations.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.removeFriend

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.removeGroup

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.removeIgnored

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.removeNote

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.renameGroup

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.requestFriendship

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.setMuted

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.setNote

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/contacts/__init__.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.unregisterHandlers

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/notations.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.ContactsManager.unsetMuted

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.ContactsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.IProtoPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "isConnected", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.plugin.IProtoPlugin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.IProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.IProtoPlugin.connect

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.IProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.IProtoPlugin.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.IProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.IProtoPlugin.goToReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.IProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.IProtoPlugin.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.IProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.IProtoPlugin.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.IProtoPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.IProtoPlugin.setFilters

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.IProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msgFilterChain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.IProtoPlugin.view

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.IProtoPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.LogHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_LogHandler__handleLog", 
    "_LogHandler__loggers", 
    "clear", 
    "getNames", 
    "logger", 
    "registerHandlers", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
  ]
}

### messenger.proto.xmpp.plugin.LogHandler._LogHandler__handleLog

- Kind: method
- Signature: (self, level, source, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.LogHandler", 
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
    "filename": "scripts/client/messenger/proto/xmpp/logger.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.LogHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.LogHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/logger.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.LogHandler.getNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.LogHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/logger.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.LogHandler.logger

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.LogHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/logger.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.LogHandler.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.LogHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/logger.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.LogHandler.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.LogHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/logger.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_MessagesManager__chatSessions", 
    "_MessagesManager__clearData", 
    "_MessagesManager__cooldown", 
    "_MessagesManager__cs_onChannelsRestoredFromCache", 
    "_MessagesManager__handleDisconnected", 
    "_MessagesManager__handleIQ", 
    "_MessagesManager__handleLogin", 
    "_MessagesManager__handleMessage", 
    "_MessagesManager__handleMessageError", 
    "_MessagesManager__handlePresence", 
    "_MessagesManager__handlePresenceError", 
    "_MessagesManager__limits", 
    "_MessagesManager__me_onUserActionReceived", 
    "_MessagesManager__me_onUserStatusUpdated", 
    "_MessagesManager__me_onUsersListReceived", 
    "_MessagesManager__msgFilters", 
    "_MessagesManager__muc", 
    "_MessagesManager__pending", 
    "_MessagesManager__receivedTags", 
    "_MessagesManager__setJoined", 
    "_addCommonChannelToStorage", 
    "_addSysChannelsToStorage", 
    "channelsStorage", 
    "clear", 
    "createUserRoom", 
    "isInCooldown", 
    "joinToMUC", 
    "leaveFromMUC", 
    "registerHandlers", 
    "requestChatSessionHistory", 
    "sendChatMessage", 
    "sendGroupChatMessage", 
    "sendNonFriendMessagesRestrictedNotification", 
    "sendPrivateMessagesRestrictedNotification", 
    "setFilters", 
    "startChatSession", 
    "stopChatSession", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
  ]
}

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__clearData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__cs_onChannelsRestoredFromCache

- Kind: method
- Signature: (self, stateGenerator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateGenerator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleDisconnected

- Kind: method
- Signature: (self, reason, description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "description"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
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
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleMessage

- Kind: method
- Signature: (self, _, msgType, body, jid, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "_", 
      "msgType", 
      "body", 
      "jid", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleMessageError

- Kind: method
- Signature: (self, _, __, ___, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "_", 
      "__", 
      "___", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handlePresence

- Kind: method
- Signature: (self, jid, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handlePresenceError

- Kind: method
- Signature: (self, jid, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "pyGlooxTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__me_onUserActionReceived

- Kind: method
- Signature: (self, actionID, contact, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "actionID", 
      "contact", 
      "shadowMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__me_onUserStatusUpdated

- Kind: method
- Signature: (self, contact)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contact"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__me_onUsersListReceived

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__setJoined

- Kind: method
- Signature: (self, isJoined)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isJoined"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager._addCommonChannelToStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager._addSysChannelsToStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager.createUserRoom

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.MessagesManager.isInCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager.joinToMUC

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.MessagesManager.leaveFromMUC

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager.requestChatSessionHistory

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager.sendChatMessage

- Kind: method
- Signature: (self, jid, body)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "body"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager.sendGroupChatMessage

- Kind: method
- Signature: (self, jid, body)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "jid", 
      "body"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager.sendNonFriendMessagesRestrictedNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager.sendPrivateMessagesRestrictedNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager.setFilters

- Kind: method
- Signature: (self, msgFilters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msgFilters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager.startChatSession

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/decorators.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.plugin.MessagesManager.stopChatSession

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.MessagesManager.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.MessagesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/messages/manager.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.NicknameResolver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_NicknameResolver__doCallback", 
    "_NicknameResolver__handleDisconnected", 
    "_NicknameResolver__handleIQ", 
    "clear", 
    "registerHandlers", 
    "resolve", 
    "unregisterHandlers", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
  ]
}

### messenger.proto.xmpp.plugin.NicknameResolver._NicknameResolver__doCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.NicknameResolver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "error"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/spa_requesters.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.NicknameResolver._NicknameResolver__handleDisconnected

- Kind: method
- Signature: (self, reason, description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.NicknameResolver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "description"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/spa_requesters.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.NicknameResolver._NicknameResolver__handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.NicknameResolver", 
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
    "filename": "scripts/client/messenger/proto/xmpp/spa_requesters.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.NicknameResolver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.NicknameResolver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/spa_requesters.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.NicknameResolver.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.NicknameResolver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/spa_requesters.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.NicknameResolver.resolve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.NicknameResolver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/spa_requesters.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.NicknameResolver.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.NicknameResolver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/spa_requesters.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppClanListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_XmppClanListener__addClanChannelToStorage", 
    "_XmppClanListener__ce_onChannelDestroyed", 
    "_XmppClanListener__ce_onChannelInited", 
    "_XmppClanListener__ce_onMembersListChanged", 
    "_XmppClanListener__channelCriteria", 
    "_XmppClanListener__checkForJoin", 
    "_XmppClanListener__checkForLeave", 
    "_XmppClanListener__clanAbbrev", 
    "_XmppClanListener__clanChannel", 
    "_XmppClanListener__clanDBID", 
    "_XmppClanListener__initClanChannel", 
    "_XmppClanListener__onPluginConnected", 
    "_XmppClanListener__pc_onClanInfoChanged", 
    "_XmppClanListener__pe_onClanMembersListChanged", 
    "_XmppClanListener__refreshClanMembers", 
    "_XmppClanListener__removeClanChannel", 
    "channelsStorage", 
    "clear", 
    "playerCtx", 
    "registerHandlers", 
    "unregisterHandlers", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__addClanChannelToStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_clan_listener.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__ce_onChannelDestroyed

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_clan_listener.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__ce_onChannelInited

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_clan_listener.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__ce_onMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_clan_listener.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__checkForJoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_clan_listener.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__checkForLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_clan_listener.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__initClanChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_clan_listener.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__onPluginConnected

- Kind: method
- Signature: (self, proto)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proto"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_clan_listener.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__pc_onClanInfoChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_clan_listener.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__pe_onClanMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_clan_listener.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__refreshClanMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_clan_listener.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__removeClanChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_clan_listener.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppClanListener.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_clan_listener.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppClanListener.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_clan_listener.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppClanListener.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppClanListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/xmpp_clan_listener.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_XmppPlugin__clanListener", 
    "_XmppPlugin__clearClanListener", 
    "_XmppPlugin__client", 
    "_XmppPlugin__connection", 
    "_XmppPlugin__contacts", 
    "_XmppPlugin__finiClientEnv", 
    "_XmppPlugin__getClanListener", 
    "_XmppPlugin__initClientEnv", 
    "_XmppPlugin__isClientInited", 
    "_XmppPlugin__logger", 
    "_XmppPlugin__messages", 
    "_XmppPlugin__nicknameResolver", 
    "clanListener", 
    "clear", 
    "client", 
    "connect", 
    "contacts", 
    "disconnect", 
    "init", 
    "isConnected", 
    "logger", 
    "messages", 
    "nicknames", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

### messenger.proto.xmpp.plugin.XmppPlugin._XmppPlugin__clearClanListener

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppPlugin._XmppPlugin__finiClientEnv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppPlugin._XmppPlugin__getClanListener

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppPlugin._XmppPlugin__initClientEnv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppPlugin.clanListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

### messenger.proto.xmpp.plugin.XmppPlugin.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppPlugin.client

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

### messenger.proto.xmpp.plugin.XmppPlugin.connect

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppPlugin.contacts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

### messenger.proto.xmpp.plugin.XmppPlugin.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppPlugin.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppPlugin.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppPlugin.logger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

### messenger.proto.xmpp.plugin.XmppPlugin.messages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

### messenger.proto.xmpp.plugin.XmppPlugin.nicknames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin"
}

### messenger.proto.xmpp.plugin.XmppPlugin.setFilters

- Kind: method
- Signature: (self, msgFilterChain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msgFilterChain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.plugin.XmppPlugin.view

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.plugin.XmppPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/plugin.py", 
    "first_line": 93, 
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

- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator._ClientDecorator__cancelInboundSubsCallback (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator._ClientDecorator__fireInboundSubsEvent (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator._ClientDecorator__handleEvent (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator._ClientDecorator__invokeInboundSubsCallback (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.approveSubscription (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.askSubscription (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.cancelSubscription (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.connect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.connectBosh (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.disconnect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.fini (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.getClientPresence (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.getConnectionAddress (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.getConnectionState (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.init (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.isConnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.isConnecting (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.isDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.login (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.onConnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.onDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.onHandleIq (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.onHandleMsg (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.onHandleMsgError (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.onHandlePresence (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.onHandlePresenceError (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.onLog (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.onLogin (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.onRosterItemRemoved (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.onRosterItemSet (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.onRosterQuerySend (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.onRosterResultReceived (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.onSubscriptionRequest (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.registerHandler (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.removeContactFromRoster (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.removeSubscribeTo (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.sendIQ (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.sendMUCPresence (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.sendMessage (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.sendPresence (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.setClientPresence (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.setContactToRoster (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — DECLARES_METHOD → messenger.proto.xmpp.plugin.ClientDecorator.unregisterHandler (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ClientDecorator — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__cancelConnectingWatchdog (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__cancelReconnectCallback (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__cancelReqTokenCallback (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__doConnect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__doLogin (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__doNextConnect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__doNextLogin (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleConnect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleDisconnect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleLogin (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__handleTokenError (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__invokeConnectFailedEvent (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__loadConnectingWatchdog (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__onConnectingWatchdog (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__onPingTimeout (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__onPingTimeoutConfirmed (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__sendPing (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__startPing (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler._ConnectionHandler__stopPing (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler.connect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler.disconnect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler.isInGameServer (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.ConnectionHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ConnectionHandler — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__addTasks (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleConnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleRosterItemRemoved (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleRosterItemSet (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleRosterQuery (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleRosterResult (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__handleSubscriptionRequest (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__makeChangeGroupsChain (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__makeRemoveItemsByGroupChain (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__me_onPluginConnectFailed (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__ms_onUserPreferencesUpdated (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__onSeqTaskRequested (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__onSeqsInited (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._ContactsManager__us_onRestoredFromCache (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._checkCooldown (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager._processCooldown (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.addFriend (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.addGroup (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.addIgnored (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.approveFriendship (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.canApproveFriendship (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.canCancelFriendship (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.cancelFriendship (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.clear (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.getFriendshipRqs (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.getUserScope (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.isInited (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.moveFriendToGroup (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.removeFriend (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.removeGroup (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.removeIgnored (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.removeNote (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.renameGroup (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.requestFriendship (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.setMuted (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.setNote (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.switch (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.ContactsManager.unsetMuted (Runtime class dictionary)
- messenger.proto.xmpp.plugin.ContactsManager — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.plugin.IProtoPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.IProtoPlugin.clear (Runtime class dictionary)
- messenger.proto.xmpp.plugin.IProtoPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.IProtoPlugin.connect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.IProtoPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.IProtoPlugin.disconnect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.IProtoPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.IProtoPlugin.goToReplay (Runtime class dictionary)
- messenger.proto.xmpp.plugin.IProtoPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.IProtoPlugin.init (Runtime class dictionary)
- messenger.proto.xmpp.plugin.IProtoPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.IProtoPlugin.isConnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.IProtoPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.IProtoPlugin.setFilters (Runtime class dictionary)
- messenger.proto.xmpp.plugin.IProtoPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.IProtoPlugin.view (Runtime class dictionary)
- messenger.proto.xmpp.plugin.IProtoPlugin — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.plugin.LogHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.LogHandler._LogHandler__handleLog (Runtime class dictionary)
- messenger.proto.xmpp.plugin.LogHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.LogHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.plugin.LogHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.LogHandler.getNames (Runtime class dictionary)
- messenger.proto.xmpp.plugin.LogHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.LogHandler.logger (Runtime class dictionary)
- messenger.proto.xmpp.plugin.LogHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.LogHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.LogHandler — DECLARES_METHOD → messenger.proto.xmpp.plugin.LogHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.LogHandler — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__clearData (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__cs_onChannelsRestoredFromCache (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleLogin (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleMessage (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handleMessageError (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__handlePresenceError (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__me_onUserActionReceived (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__me_onUserStatusUpdated (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__me_onUsersListReceived (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager._MessagesManager__setJoined (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager._addCommonChannelToStorage (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager._addSysChannelsToStorage (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager.clear (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager.createUserRoom (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager.isInCooldown (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager.joinToMUC (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager.leaveFromMUC (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager.requestChatSessionHistory (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager.sendChatMessage (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager.sendGroupChatMessage (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager.sendNonFriendMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager.sendPrivateMessagesRestrictedNotification (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager.setFilters (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager.startChatSession (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager.stopChatSession (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — DECLARES_METHOD → messenger.proto.xmpp.plugin.MessagesManager.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.MessagesManager — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.plugin.NicknameResolver — DECLARES_METHOD → messenger.proto.xmpp.plugin.NicknameResolver._NicknameResolver__doCallback (Runtime class dictionary)
- messenger.proto.xmpp.plugin.NicknameResolver — DECLARES_METHOD → messenger.proto.xmpp.plugin.NicknameResolver._NicknameResolver__handleDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.NicknameResolver — DECLARES_METHOD → messenger.proto.xmpp.plugin.NicknameResolver._NicknameResolver__handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.plugin.NicknameResolver — DECLARES_METHOD → messenger.proto.xmpp.plugin.NicknameResolver.clear (Runtime class dictionary)
- messenger.proto.xmpp.plugin.NicknameResolver — DECLARES_METHOD → messenger.proto.xmpp.plugin.NicknameResolver.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.NicknameResolver — DECLARES_METHOD → messenger.proto.xmpp.plugin.NicknameResolver.resolve (Runtime class dictionary)
- messenger.proto.xmpp.plugin.NicknameResolver — DECLARES_METHOD → messenger.proto.xmpp.plugin.NicknameResolver.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.NicknameResolver — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.plugin.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__addClanChannelToStorage (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__ce_onChannelDestroyed (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__ce_onChannelInited (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__ce_onMembersListChanged (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__checkForJoin (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__checkForLeave (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__initClanChannel (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__onPluginConnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__pc_onClanInfoChanged (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__pe_onClanMembersListChanged (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__refreshClanMembers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppClanListener._XmppClanListener__removeClanChannel (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppClanListener.clear (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppClanListener.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppClanListener.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppClanListener — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.plugin.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppPlugin._XmppPlugin__clearClanListener (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppPlugin._XmppPlugin__finiClientEnv (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppPlugin._XmppPlugin__getClanListener (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppPlugin._XmppPlugin__initClientEnv (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppPlugin.clear (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppPlugin.connect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppPlugin.disconnect (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppPlugin.init (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppPlugin.isConnected (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppPlugin.setFilters (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin — DECLARES_METHOD → messenger.proto.xmpp.plugin.XmppPlugin.view (Runtime class dictionary)
- messenger.proto.xmpp.plugin.XmppPlugin — DECLARES_PROPERTY → messenger.proto.xmpp.plugin.XmppPlugin.clanListener (Runtime property descriptor)
- messenger.proto.xmpp.plugin.XmppPlugin — DECLARES_PROPERTY → messenger.proto.xmpp.plugin.XmppPlugin.client (Runtime property descriptor)
- messenger.proto.xmpp.plugin.XmppPlugin — DECLARES_PROPERTY → messenger.proto.xmpp.plugin.XmppPlugin.contacts (Runtime property descriptor)
- messenger.proto.xmpp.plugin.XmppPlugin — DECLARES_PROPERTY → messenger.proto.xmpp.plugin.XmppPlugin.logger (Runtime property descriptor)
- messenger.proto.xmpp.plugin.XmppPlugin — DECLARES_PROPERTY → messenger.proto.xmpp.plugin.XmppPlugin.messages (Runtime property descriptor)
- messenger.proto.xmpp.plugin.XmppPlugin — DECLARES_PROPERTY → messenger.proto.xmpp.plugin.XmppPlugin.nicknames (Runtime property descriptor)
- messenger.proto.xmpp.plugin.XmppPlugin — INHERITS → messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:42Z | runtime_introspection | Read-only REPL inventory: 205 symbols and 204 relationships.

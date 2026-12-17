# messenger.proto.xmpp.jid runtime API

- Module: messenger.proto.xmpp.jid
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:32Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.jid

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BareJID", 
    "ContactBareJID", 
    "ContactJID", 
    "IConnectionManager", 
    "JID", 
    "STANDALONE_CLUSTER_ID", 
    "SequenceIDGenerator", 
    "SoftException", 
    "Template", 
    "XMPP_MUC_CHANNEL_TYPE", 
    "_DatabaseIDGetter", 
    "_counter", 
    "_getSystemChannelNameFormatter", 
    "absolute_import", 
    "basestring", 
    "dependency", 
    "g_settings", 
    "long", 
    "makeClanRoomJID", 
    "makeContactJID", 
    "makeSystemRoomJID", 
    "makeUserRoomJID", 
    "random", 
    "time"
  ]
}

### messenger.proto.xmpp.jid.BareJID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_domain", 
    "_node", 
    "getBareJID", 
    "getDomain", 
    "getNode", 
    "getResource", 
    "setDomain", 
    "setJID", 
    "setNode", 
    "setResource"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.jid.BareJID.getBareJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.BareJID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.jid.BareJID.getDomain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.BareJID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.jid.BareJID.getNode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.BareJID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.jid.BareJID.getResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.BareJID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.jid.BareJID.setDomain

- Kind: method
- Signature: (self, domain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.BareJID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "domain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.jid.BareJID.setJID

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.BareJID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.jid.BareJID.setNode

- Kind: method
- Signature: (self, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.BareJID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "node"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.jid.BareJID.setResource

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.BareJID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.jid.ContactBareJID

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

### messenger.proto.xmpp.jid.ContactJID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getBareJID"
  ], 
  "bases": [
    "messenger.proto.xmpp.jid.JID", 
    "messenger.proto.xmpp.jid._DatabaseIDGetter"
  ]
}

### messenger.proto.xmpp.jid.ContactJID.getBareJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.ContactJID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.jid.IConnectionManager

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

### messenger.proto.xmpp.jid.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

### messenger.proto.xmpp.jid.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

### messenger.proto.xmpp.jid.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager", 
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

### messenger.proto.xmpp.jid.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

### messenger.proto.xmpp.jid.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

### messenger.proto.xmpp.jid.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager", 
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

### messenger.proto.xmpp.jid.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager", 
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

### messenger.proto.xmpp.jid.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager", 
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

### messenger.proto.xmpp.jid.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager", 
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

### messenger.proto.xmpp.jid.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager", 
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

### messenger.proto.xmpp.jid.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager", 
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

### messenger.proto.xmpp.jid.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

### messenger.proto.xmpp.jid.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

### messenger.proto.xmpp.jid.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

### messenger.proto.xmpp.jid.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

### messenger.proto.xmpp.jid.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

### messenger.proto.xmpp.jid.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

### messenger.proto.xmpp.jid.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager", 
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

### messenger.proto.xmpp.jid.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager", 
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

### messenger.proto.xmpp.jid.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager", 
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

### messenger.proto.xmpp.jid.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager", 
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

### messenger.proto.xmpp.jid.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.IConnectionManager"
}

### messenger.proto.xmpp.jid.JID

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

### messenger.proto.xmpp.jid.JID.getBareJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.JID", 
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

### messenger.proto.xmpp.jid.JID.getResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.JID", 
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

### messenger.proto.xmpp.jid.JID.setJID

- Kind: method
- Signature: (self, jid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.JID", 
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

### messenger.proto.xmpp.jid.JID.setResource

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.JID", 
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

### messenger.proto.xmpp.jid.STANDALONE_CLUSTER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.jid.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.jid.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.jid.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.SequenceIDGenerator"
}

### messenger.proto.xmpp.jid.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.jid.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.jid.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.jid.SequenceIDGenerator"
}

### messenger.proto.xmpp.jid.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### messenger.proto.xmpp.jid.Template

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_invalid", 
    "delimiter", 
    "idpattern", 
    "pattern", 
    "safe_substitute", 
    "substitute"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.jid.Template._invalid

- Kind: method
- Signature: (self, mo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.Template", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.jid.Template.safe_substitute

- Kind: method
- Signature: (*args, **kws)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.Template", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 15, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.jid.Template.substitute

- Kind: method
- Signature: (*args, **kws)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid.Template", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 15, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.jid.XMPP_MUC_CHANNEL_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CLANS", 
    "STANDARD", 
    "UNKNOWN", 
    "USERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.jid._DatabaseIDGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getDatabaseID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.jid._DatabaseIDGetter.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.jid._DatabaseIDGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.jid._counter

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_SequenceIDGenerator__lowBound", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__sequenceID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__highBound", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ids_generators.SequenceIDGenerator"
}

### messenger.proto.xmpp.jid._getSystemChannelNameFormatter

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.jid.basestring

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

### messenger.proto.xmpp.jid.long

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

### messenger.proto.xmpp.jid.makeClanRoomJID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "clandDbId", 
      "channelType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "3"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.jid.makeContactJID

- Kind: function
- Signature: (dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.jid.makeSystemRoomJID

- Kind: function
- Signature: (room=, channelType=1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "room", 
      "channelType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.jid.makeUserRoomJID

- Kind: function
- Signature: (room=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "room"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/jid.py", 
    "first_line": 235, 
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

- messenger.proto.xmpp.jid.BareJID — DECLARES_METHOD → messenger.proto.xmpp.jid.BareJID.getBareJID (Runtime class dictionary)
- messenger.proto.xmpp.jid.BareJID — DECLARES_METHOD → messenger.proto.xmpp.jid.BareJID.getDomain (Runtime class dictionary)
- messenger.proto.xmpp.jid.BareJID — DECLARES_METHOD → messenger.proto.xmpp.jid.BareJID.getNode (Runtime class dictionary)
- messenger.proto.xmpp.jid.BareJID — DECLARES_METHOD → messenger.proto.xmpp.jid.BareJID.getResource (Runtime class dictionary)
- messenger.proto.xmpp.jid.BareJID — DECLARES_METHOD → messenger.proto.xmpp.jid.BareJID.setDomain (Runtime class dictionary)
- messenger.proto.xmpp.jid.BareJID — DECLARES_METHOD → messenger.proto.xmpp.jid.BareJID.setJID (Runtime class dictionary)
- messenger.proto.xmpp.jid.BareJID — DECLARES_METHOD → messenger.proto.xmpp.jid.BareJID.setNode (Runtime class dictionary)
- messenger.proto.xmpp.jid.BareJID — DECLARES_METHOD → messenger.proto.xmpp.jid.BareJID.setResource (Runtime class dictionary)
- messenger.proto.xmpp.jid.BareJID — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.jid.ContactBareJID — INHERITS → messenger.proto.xmpp.jid.BareJID (Runtime class __bases__)
- messenger.proto.xmpp.jid.ContactBareJID — INHERITS → messenger.proto.xmpp.jid._DatabaseIDGetter (Runtime class __bases__)
- messenger.proto.xmpp.jid.ContactJID — DECLARES_METHOD → messenger.proto.xmpp.jid.ContactJID.getBareJID (Runtime class dictionary)
- messenger.proto.xmpp.jid.ContactJID — INHERITS → messenger.proto.xmpp.jid.JID (Runtime class __bases__)
- messenger.proto.xmpp.jid.ContactJID — INHERITS → messenger.proto.xmpp.jid._DatabaseIDGetter (Runtime class __bases__)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.jid.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.jid.IConnectionManager.disconnect (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.jid.IConnectionManager.initiateConnection (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.jid.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.jid.IConnectionManager.isConnected (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.jid.IConnectionManager.isDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.jid.IConnectionManager.isStandalone (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.jid.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.jid.IConnectionManager.setLastLogin (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.jid.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.jid.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.jid.IConnectionManager.areaID (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.jid.IConnectionManager.availableHosts (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.jid.IConnectionManager.connectionMethod (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.jid.IConnectionManager.databaseID (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.jid.IConnectionManager.lastLoginName (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.jid.IConnectionManager.loginName (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.jid.IConnectionManager.peripheryID (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.jid.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.jid.IConnectionManager.serverUserName (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.jid.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.jid.IConnectionManager.url (Runtime property descriptor)
- messenger.proto.xmpp.jid.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.jid.JID — DECLARES_METHOD → messenger.proto.xmpp.jid.JID.getBareJID (Runtime class dictionary)
- messenger.proto.xmpp.jid.JID — DECLARES_METHOD → messenger.proto.xmpp.jid.JID.getResource (Runtime class dictionary)
- messenger.proto.xmpp.jid.JID — DECLARES_METHOD → messenger.proto.xmpp.jid.JID.setJID (Runtime class dictionary)
- messenger.proto.xmpp.jid.JID — DECLARES_METHOD → messenger.proto.xmpp.jid.JID.setResource (Runtime class dictionary)
- messenger.proto.xmpp.jid.JID — INHERITS → messenger.proto.xmpp.jid.BareJID (Runtime class __bases__)
- messenger.proto.xmpp.jid.SequenceIDGenerator — DECLARES_METHOD → messenger.proto.xmpp.jid.SequenceIDGenerator.clear (Runtime class dictionary)
- messenger.proto.xmpp.jid.SequenceIDGenerator — DECLARES_METHOD → messenger.proto.xmpp.jid.SequenceIDGenerator.max (Runtime class dictionary)
- messenger.proto.xmpp.jid.SequenceIDGenerator — DECLARES_METHOD → messenger.proto.xmpp.jid.SequenceIDGenerator.next (Runtime class dictionary)
- messenger.proto.xmpp.jid.SequenceIDGenerator — DECLARES_PROPERTY → messenger.proto.xmpp.jid.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- messenger.proto.xmpp.jid.SequenceIDGenerator — DECLARES_PROPERTY → messenger.proto.xmpp.jid.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- messenger.proto.xmpp.jid.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.jid.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- messenger.proto.xmpp.jid.Template — DECLARES_METHOD → messenger.proto.xmpp.jid.Template._invalid (Runtime class dictionary)
- messenger.proto.xmpp.jid.Template — DECLARES_METHOD → messenger.proto.xmpp.jid.Template.safe_substitute (Runtime class dictionary)
- messenger.proto.xmpp.jid.Template — DECLARES_METHOD → messenger.proto.xmpp.jid.Template.substitute (Runtime class dictionary)
- messenger.proto.xmpp.jid.Template — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.jid.XMPP_MUC_CHANNEL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.jid._DatabaseIDGetter — DECLARES_METHOD → messenger.proto.xmpp.jid._DatabaseIDGetter.getDatabaseID (Runtime class dictionary)
- messenger.proto.xmpp.jid._DatabaseIDGetter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.jid.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.jid.long — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.jid — EXPOSES_RUNTIME_INSTANCE → ids_generators.SequenceIDGenerator (Instance found in module global namespace)
- messenger.proto.xmpp.jid — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.proto.xmpp.jid — IMPORTS → random (Runtime module namespace reference)
- messenger.proto.xmpp.jid — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:32Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 62 relationships.

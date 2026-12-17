# messenger.proto.xmpp.connection runtime API

- Module: messenger.proto.xmpp.connection
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:04Z
- Symbols: 115
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.connection

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "AUTH_TOKEN_REQUEST_TIMEOUT", 
    "BigWorld", 
    "CLIENT_LOG_AREA", 
    "CONNECTION_IMPL_TYPE", 
    "ChatTokenResponse", 
    "ClientEventsHandler", 
    "ConnectionHandler", 
    "ConnectionsInfo", 
    "ConnectionsIterator", 
    "DISCONNECT_REASON", 
    "GLOOX_EVENT", 
    "IConnectionManager", 
    "PROTO_TYPE", 
    "PingQuery", 
    "TOKEN_TYPE", 
    "TokenRequester", 
    "TokenResponse", 
    "XMPP_EVENT_LOG", 
    "_BACK_OFF_EXP_RANDOM_FACTOR", 
    "_BACK_OFF_MAX_DELAY", 
    "_BACK_OFF_MAX_RANDOM", 
    "_BACK_OFF_MIN_DELAY", 
    "_BACK_OFF_MIN_RANDOM", 
    "_BACK_OFF_MODIFIER", 
    "_BACK_OFF_MOD_RANDOM_FACTOR", 
    "_CONNECTING_TIMEOUT", 
    "_MAX_REQ_TOKEN_TRIES", 
    "_NUMBER_OF_ITEMS_IN_SAMPLE", 
    "_PING_INTERVAL", 
    "_PING_TIMEOUT", 
    "_REQ_TOKEN_TIMEOUT", 
    "_makeSample", 
    "absolute_import", 
    "adisp_process", 
    "backoff", 
    "dependency", 
    "g_logOutput", 
    "g_messengerEvents", 
    "g_settings", 
    "getPlayerDatabaseID", 
    "random", 
    "sendEventToServer"
  ]
}

### messenger.proto.xmpp.connection.AUTH_TOKEN_REQUEST_TIMEOUT

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.float"
}

### messenger.proto.xmpp.connection.CLIENT_LOG_AREA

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

### messenger.proto.xmpp.connection.CONNECTION_IMPL_TYPE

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

### messenger.proto.xmpp.connection.ChatTokenResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getCredential"
  ], 
  "bases": [
    "gui.shared.utils.requesters.TokenResponse.TokenResponse"
  ]
}

### messenger.proto.xmpp.connection.ChatTokenResponse.getCredential

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ChatTokenResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.ClientEventsHandler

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

### messenger.proto.xmpp.connection.ClientEventsHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ClientEventsHandler", 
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

### messenger.proto.xmpp.connection.ClientEventsHandler.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ClientEventsHandler", 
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

### messenger.proto.xmpp.connection.ClientEventsHandler.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ClientEventsHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler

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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__cancelConnectingWatchdog

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__cancelReconnectCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__cancelReqTokenCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__doConnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__doLogin

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__doNextConnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__doNextLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__handleConnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__handleDisconnect

- Kind: method
- Signature: (self, reason, description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__handleIQ

- Kind: method
- Signature: (self, iqID, iqType, pyGlooxTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__handleLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__handleTokenError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__invokeConnectFailedEvent

- Kind: method
- Signature: (self, tries)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__loadConnectingWatchdog

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__onConnectingWatchdog

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__onPingTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__onPingTimeoutConfirmed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__sendPing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__startPing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__stopPing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler.connect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler.isInGameServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionHandler.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionHandler", 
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

### messenger.proto.xmpp.connection.ConnectionsInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "getLastAddress", 
    "getNextConnection", 
    "getNextDelay", 
    "getPlayerFullJID", 
    "getTries", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.connection.ConnectionsInfo.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.ConnectionsInfo.getLastAddress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.ConnectionsInfo.getNextConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.ConnectionsInfo.getNextDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.ConnectionsInfo.getPlayerFullJID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.ConnectionsInfo.getTries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.ConnectionsInfo.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.ConnectionsIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "hasNext", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.connection.ConnectionsIterator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionsIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.ConnectionsIterator.hasNext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionsIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.ConnectionsIterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.ConnectionsIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.DISCONNECT_REASON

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

### messenger.proto.xmpp.connection.GLOOX_EVENT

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

### messenger.proto.xmpp.connection.IConnectionManager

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

### messenger.proto.xmpp.connection.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager"
}

### messenger.proto.xmpp.connection.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager"
}

### messenger.proto.xmpp.connection.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager", 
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

### messenger.proto.xmpp.connection.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager"
}

### messenger.proto.xmpp.connection.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager"
}

### messenger.proto.xmpp.connection.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager", 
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

### messenger.proto.xmpp.connection.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager", 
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

### messenger.proto.xmpp.connection.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager", 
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

### messenger.proto.xmpp.connection.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager", 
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

### messenger.proto.xmpp.connection.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager", 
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

### messenger.proto.xmpp.connection.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager", 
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

### messenger.proto.xmpp.connection.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager"
}

### messenger.proto.xmpp.connection.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager"
}

### messenger.proto.xmpp.connection.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager"
}

### messenger.proto.xmpp.connection.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager"
}

### messenger.proto.xmpp.connection.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager"
}

### messenger.proto.xmpp.connection.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager"
}

### messenger.proto.xmpp.connection.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager", 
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

### messenger.proto.xmpp.connection.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager", 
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

### messenger.proto.xmpp.connection.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager", 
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

### messenger.proto.xmpp.connection.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager", 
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

### messenger.proto.xmpp.connection.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.connection.IConnectionManager"
}

### messenger.proto.xmpp.connection.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.connection.PingQuery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyQuery"
  ]
}

### messenger.proto.xmpp.connection.TOKEN_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COOLDOWNS", 
    "SERVICE_NAMES", 
    "WGNI", 
    "WGNI_JWT", 
    "WOTB", 
    "WOTG", 
    "XMPPCS"
  ], 
  "bases": []
}

### messenger.proto.xmpp.connection.TokenRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_TokenRequester__clearTimeoutCb", 
    "_TokenRequester__idsGen", 
    "_TokenRequester__onTimeout", 
    "_getRequester", 
    "_loadTimeout", 
    "_onTokenReceived", 
    "canAllowRequest", 
    "clear", 
    "getReqCoolDown", 
    "isInProcess", 
    "lastResponseDelta", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.connection.TokenRequester._TokenRequester__clearTimeoutCb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.TokenRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.TokenRequester._TokenRequester__onTimeout

- Kind: method
- Signature: (self, requestID, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.TokenRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "tokenType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.TokenRequester._getRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.TokenRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.TokenRequester._loadTimeout

- Kind: method
- Signature: (self, requestID, tokenType, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.TokenRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "tokenType", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.TokenRequester._onTokenReceived

- Kind: method
- Signature: (self, requestID, tokenType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.TokenRequester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "tokenType", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.TokenRequester.canAllowRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.TokenRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.TokenRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.TokenRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.TokenRequester.getReqCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.TokenRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.TokenRequester.isInProcess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.TokenRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.TokenRequester.lastResponseDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.TokenRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenRequester.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.TokenRequester.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.TokenRequester", 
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

### messenger.proto.xmpp.connection.TokenResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_databaseID", 
    "_error", 
    "_receivedAt", 
    "_token", 
    "clear", 
    "getDatabaseID", 
    "getError", 
    "getToken", 
    "hasError", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.connection.TokenResponse.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.TokenResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenResponse.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.TokenResponse.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.TokenResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenResponse.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.TokenResponse.getError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.TokenResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenResponse.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.TokenResponse.getToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.TokenResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenResponse.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.TokenResponse.hasError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.TokenResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenResponse.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.TokenResponse.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.connection.TokenResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/TokenResponse.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.XMPP_EVENT_LOG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "DISCONNECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.connection._BACK_OFF_EXP_RANDOM_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.connection._BACK_OFF_MAX_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.connection._BACK_OFF_MAX_RANDOM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.connection._BACK_OFF_MIN_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.connection._BACK_OFF_MIN_RANDOM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.connection._BACK_OFF_MODIFIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.connection._BACK_OFF_MOD_RANDOM_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.connection._CONNECTING_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### messenger.proto.xmpp.connection._MAX_REQ_TOKEN_TRIES

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.connection._NUMBER_OF_ITEMS_IN_SAMPLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.xmpp.connection._PING_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### messenger.proto.xmpp.connection._PING_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### messenger.proto.xmpp.connection._REQ_TOKEN_TIMEOUT

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.float"
}

### messenger.proto.xmpp.connection._makeSample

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
    "filename": "scripts/client/messenger/proto/xmpp/connection.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.g_logOutput

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

### messenger.proto.xmpp.connection.getPlayerDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.connection.sendEventToServer

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "eventType", 
      "host", 
      "port", 
      "errorCode", 
      "errorDescr", 
      "tries"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "1"
    ], 
    "filename": "scripts/client/messenger/proto/xmpp/logger.py", 
    "first_line": 89, 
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

- messenger.proto.xmpp.connection.CLIENT_LOG_AREA — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.connection.CONNECTION_IMPL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.connection.ChatTokenResponse — DECLARES_METHOD → messenger.proto.xmpp.connection.ChatTokenResponse.getCredential (Runtime class dictionary)
- messenger.proto.xmpp.connection.ChatTokenResponse — INHERITS → gui.shared.utils.requesters.TokenResponse.TokenResponse (Runtime class __bases__)
- messenger.proto.xmpp.connection.ClientEventsHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ClientEventsHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.connection.ClientEventsHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ClientEventsHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.connection.ClientEventsHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ClientEventsHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.connection.ClientEventsHandler — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__cancelConnectingWatchdog (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__cancelReconnectCallback (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__cancelReqTokenCallback (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__doConnect (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__doLogin (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__doNextConnect (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__doNextLogin (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__handleConnect (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__handleDisconnect (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__handleLogin (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__handleTokenError (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__invokeConnectFailedEvent (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__loadConnectingWatchdog (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__onConnectingWatchdog (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__onPingTimeout (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__onPingTimeoutConfirmed (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__sendPing (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__startPing (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler._ConnectionHandler__stopPing (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler.connect (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler.disconnect (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler.isInGameServer (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionHandler — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.connection.ConnectionsInfo — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionsInfo.clear (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionsInfo — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionsInfo.getLastAddress (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionsInfo — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionsInfo.getNextConnection (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionsInfo — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionsInfo.getNextDelay (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionsInfo — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionsInfo.getPlayerFullJID (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionsInfo — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionsInfo.getTries (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionsInfo — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionsInfo.init (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionsInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.connection.ConnectionsIterator — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionsIterator.clear (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionsIterator — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionsIterator.hasNext (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionsIterator — DECLARES_METHOD → messenger.proto.xmpp.connection.ConnectionsIterator.next (Runtime class dictionary)
- messenger.proto.xmpp.connection.ConnectionsIterator — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.connection.DISCONNECT_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.connection.GLOOX_EVENT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.connection.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.connection.IConnectionManager.disconnect (Runtime class dictionary)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.connection.IConnectionManager.initiateConnection (Runtime class dictionary)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.connection.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.connection.IConnectionManager.isConnected (Runtime class dictionary)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.connection.IConnectionManager.isDisconnected (Runtime class dictionary)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.connection.IConnectionManager.isStandalone (Runtime class dictionary)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.connection.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.connection.IConnectionManager.setLastLogin (Runtime class dictionary)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.connection.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_METHOD → messenger.proto.xmpp.connection.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.connection.IConnectionManager.areaID (Runtime property descriptor)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.connection.IConnectionManager.availableHosts (Runtime property descriptor)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.connection.IConnectionManager.connectionMethod (Runtime property descriptor)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.connection.IConnectionManager.databaseID (Runtime property descriptor)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.connection.IConnectionManager.lastLoginName (Runtime property descriptor)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.connection.IConnectionManager.loginName (Runtime property descriptor)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.connection.IConnectionManager.peripheryID (Runtime property descriptor)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.connection.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.connection.IConnectionManager.serverUserName (Runtime property descriptor)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.connection.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- messenger.proto.xmpp.connection.IConnectionManager — DECLARES_PROPERTY → messenger.proto.xmpp.connection.IConnectionManager.url (Runtime property descriptor)
- messenger.proto.xmpp.connection.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.connection.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.connection.PingQuery — INHERITS → messenger.proto.xmpp.extensions.PyQuery (Runtime class __bases__)
- messenger.proto.xmpp.connection.TokenRequester — DECLARES_METHOD → messenger.proto.xmpp.connection.TokenRequester._TokenRequester__clearTimeoutCb (Runtime class dictionary)
- messenger.proto.xmpp.connection.TokenRequester — DECLARES_METHOD → messenger.proto.xmpp.connection.TokenRequester._TokenRequester__onTimeout (Runtime class dictionary)
- messenger.proto.xmpp.connection.TokenRequester — DECLARES_METHOD → messenger.proto.xmpp.connection.TokenRequester._getRequester (Runtime class dictionary)
- messenger.proto.xmpp.connection.TokenRequester — DECLARES_METHOD → messenger.proto.xmpp.connection.TokenRequester._loadTimeout (Runtime class dictionary)
- messenger.proto.xmpp.connection.TokenRequester — DECLARES_METHOD → messenger.proto.xmpp.connection.TokenRequester._onTokenReceived (Runtime class dictionary)
- messenger.proto.xmpp.connection.TokenRequester — DECLARES_METHOD → messenger.proto.xmpp.connection.TokenRequester.canAllowRequest (Runtime class dictionary)
- messenger.proto.xmpp.connection.TokenRequester — DECLARES_METHOD → messenger.proto.xmpp.connection.TokenRequester.clear (Runtime class dictionary)
- messenger.proto.xmpp.connection.TokenRequester — DECLARES_METHOD → messenger.proto.xmpp.connection.TokenRequester.getReqCoolDown (Runtime class dictionary)
- messenger.proto.xmpp.connection.TokenRequester — DECLARES_METHOD → messenger.proto.xmpp.connection.TokenRequester.isInProcess (Runtime class dictionary)
- messenger.proto.xmpp.connection.TokenRequester — DECLARES_METHOD → messenger.proto.xmpp.connection.TokenRequester.lastResponseDelta (Runtime class dictionary)
- messenger.proto.xmpp.connection.TokenRequester — DECLARES_METHOD → messenger.proto.xmpp.connection.TokenRequester.request (Runtime class dictionary)
- messenger.proto.xmpp.connection.TokenRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.connection.TokenResponse — DECLARES_METHOD → messenger.proto.xmpp.connection.TokenResponse.clear (Runtime class dictionary)
- messenger.proto.xmpp.connection.TokenResponse — DECLARES_METHOD → messenger.proto.xmpp.connection.TokenResponse.getDatabaseID (Runtime class dictionary)
- messenger.proto.xmpp.connection.TokenResponse — DECLARES_METHOD → messenger.proto.xmpp.connection.TokenResponse.getError (Runtime class dictionary)
- messenger.proto.xmpp.connection.TokenResponse — DECLARES_METHOD → messenger.proto.xmpp.connection.TokenResponse.getToken (Runtime class dictionary)
- messenger.proto.xmpp.connection.TokenResponse — DECLARES_METHOD → messenger.proto.xmpp.connection.TokenResponse.hasError (Runtime class dictionary)
- messenger.proto.xmpp.connection.TokenResponse — DECLARES_METHOD → messenger.proto.xmpp.connection.TokenResponse.isValid (Runtime class dictionary)
- messenger.proto.xmpp.connection.TokenResponse — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.connection.XMPP_EVENT_LOG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.connection — EXPOSES_RUNTIME_INSTANCE → messenger.proto.xmpp.log_output._LogOutputDecorator (Instance found in module global namespace)
- messenger.proto.xmpp.connection — IMPORTS → BigWorld (Runtime module namespace reference)
- messenger.proto.xmpp.connection — IMPORTS → gui.shared.utils.backoff (Runtime module namespace reference)
- messenger.proto.xmpp.connection — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.proto.xmpp.connection — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:04Z | runtime_introspection | Read-only REPL inventory: 115 symbols and 99 relationships.

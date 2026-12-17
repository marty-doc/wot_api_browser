# messenger.proto.xmpp.logger runtime API

- Module: messenger.proto.xmpp.logger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:35Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.logger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "CLIENT_LOG_AREA", 
    "ClientEventsHandler", 
    "GLOOX_EVENT", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_LEVEL", 
    "LOG_SOURCE", 
    "LogHandler", 
    "XMPP_EVENT_LOG", 
    "_GlooxLogger", 
    "_IEventLogger", 
    "_getLogFunction", 
    "absolute_import", 
    "g_logOutput", 
    "sendEventToServer", 
    "time", 
    "viewvalues"
  ]
}

### messenger.proto.xmpp.logger.CLIENT_LOG_AREA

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

### messenger.proto.xmpp.logger.ClientEventsHandler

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

### messenger.proto.xmpp.logger.ClientEventsHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.logger.ClientEventsHandler", 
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

### messenger.proto.xmpp.logger.ClientEventsHandler.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.logger.ClientEventsHandler", 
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

### messenger.proto.xmpp.logger.ClientEventsHandler.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.logger.ClientEventsHandler", 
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

### messenger.proto.xmpp.logger.GLOOX_EVENT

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

### messenger.proto.xmpp.logger.LOG_CURRENT_EXCEPTION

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

### messenger.proto.xmpp.logger.LOG_LEVEL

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

### messenger.proto.xmpp.logger.LOG_SOURCE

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

### messenger.proto.xmpp.logger.LogHandler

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

### messenger.proto.xmpp.logger.LogHandler._LogHandler__handleLog

- Kind: method
- Signature: (self, level, source, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.logger.LogHandler", 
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

### messenger.proto.xmpp.logger.LogHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.logger.LogHandler", 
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

### messenger.proto.xmpp.logger.LogHandler.getNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.logger.LogHandler", 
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

### messenger.proto.xmpp.logger.LogHandler.logger

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.logger.LogHandler", 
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

### messenger.proto.xmpp.logger.LogHandler.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.logger.LogHandler", 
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

### messenger.proto.xmpp.logger.LogHandler.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.logger.LogHandler", 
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

### messenger.proto.xmpp.logger.XMPP_EVENT_LOG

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

### messenger.proto.xmpp.logger._GlooxLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "log"
  ], 
  "bases": [
    "messenger.proto.xmpp.logger._IEventLogger"
  ]
}

### messenger.proto.xmpp.logger._GlooxLogger.log

- Kind: method
- Signature: (self, level, source, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.logger._GlooxLogger", 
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
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.logger._IEventLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "clear", 
    "log"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.logger._IEventLogger.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.logger._IEventLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/logger.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.logger._IEventLogger.log

- Kind: method
- Signature: (self, level, source, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.logger._IEventLogger", 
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
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.logger._getLogFunction

- Kind: function
- Signature: (output, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "output", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/logger.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.logger.g_logOutput

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

### messenger.proto.xmpp.logger.sendEventToServer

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

### messenger.proto.xmpp.logger.viewvalues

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
    "first_line": 296, 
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

- messenger.proto.xmpp.logger.CLIENT_LOG_AREA — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.logger.ClientEventsHandler — DECLARES_METHOD → messenger.proto.xmpp.logger.ClientEventsHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.logger.ClientEventsHandler — DECLARES_METHOD → messenger.proto.xmpp.logger.ClientEventsHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.logger.ClientEventsHandler — DECLARES_METHOD → messenger.proto.xmpp.logger.ClientEventsHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.logger.ClientEventsHandler — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.logger.GLOOX_EVENT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.logger.LOG_LEVEL — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.logger.LOG_SOURCE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.logger.LogHandler — DECLARES_METHOD → messenger.proto.xmpp.logger.LogHandler._LogHandler__handleLog (Runtime class dictionary)
- messenger.proto.xmpp.logger.LogHandler — DECLARES_METHOD → messenger.proto.xmpp.logger.LogHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.logger.LogHandler — DECLARES_METHOD → messenger.proto.xmpp.logger.LogHandler.getNames (Runtime class dictionary)
- messenger.proto.xmpp.logger.LogHandler — DECLARES_METHOD → messenger.proto.xmpp.logger.LogHandler.logger (Runtime class dictionary)
- messenger.proto.xmpp.logger.LogHandler — DECLARES_METHOD → messenger.proto.xmpp.logger.LogHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.logger.LogHandler — DECLARES_METHOD → messenger.proto.xmpp.logger.LogHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.logger.LogHandler — INHERITS → messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.logger.XMPP_EVENT_LOG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.logger._GlooxLogger — DECLARES_METHOD → messenger.proto.xmpp.logger._GlooxLogger.log (Runtime class dictionary)
- messenger.proto.xmpp.logger._GlooxLogger — INHERITS → messenger.proto.xmpp.logger._IEventLogger (Runtime class __bases__)
- messenger.proto.xmpp.logger._IEventLogger — DECLARES_METHOD → messenger.proto.xmpp.logger._IEventLogger.clear (Runtime class dictionary)
- messenger.proto.xmpp.logger._IEventLogger — DECLARES_METHOD → messenger.proto.xmpp.logger._IEventLogger.log (Runtime class dictionary)
- messenger.proto.xmpp.logger._IEventLogger — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.logger — EXPOSES_RUNTIME_INSTANCE → messenger.proto.xmpp.log_output._LogOutputDecorator (Instance found in module global namespace)
- messenger.proto.xmpp.logger — IMPORTS → BigWorld (Runtime module namespace reference)
- messenger.proto.xmpp.logger — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:35Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 24 relationships.

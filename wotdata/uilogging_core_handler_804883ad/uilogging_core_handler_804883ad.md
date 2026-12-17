# uilogging.core.handler runtime API

- Module: uilogging.core.handler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:55Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### uilogging.core.handler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_COMPRESSION_LEVEL", 
    "DEFAULT_LOGGER_NAME", 
    "Delayer", 
    "FINAL_FLUSH_TIMEOUT", 
    "FeatureSettings", 
    "FeaturesSettings", 
    "HTTP_DEFAULT_TIMEOUT", 
    "HTTP_OK_STATUS", 
    "HTTP_SESSION_EXPIRED", 
    "HttpHeaders", 
    "LOGS_FORCE_SEND_PERIOD", 
    "LOGS_MAX_QUEUE_SIZE", 
    "LOGS_SEND_PERIOD", 
    "LogHandler", 
    "LogLevels", 
    "LogRecord", 
    "SafeEvent", 
    "Session", 
    "_ifDestroyed", 
    "absolute_import", 
    "base64compat", 
    "binascii", 
    "getWithContext", 
    "grouper", 
    "isPlayerAccount", 
    "json", 
    "partial", 
    "safeCancelCallback", 
    "typing", 
    "wraps", 
    "zlib"
  ]
}

### uilogging.core.handler.DEFAULT_COMPRESSION_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### uilogging.core.handler.DEFAULT_LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.core.handler.Delayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_call", 
    "_callbackId", 
    "_destroyed", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.core.handler.Delayer._call

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.Delayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.core.handler.Delayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.Delayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.FINAL_FLUSH_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### uilogging.core.handler.FeatureSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "enabled", 
    "feature", 
    "loglevel", 
    "params", 
    "verifyLog"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.core.handler.FeatureSettings.params

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.FeatureSettings"
}

### uilogging.core.handler.FeatureSettings.verifyLog

- Kind: method
- Signature: (self, log)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.FeatureSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "log"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.FeaturesSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "destroy", 
    "update", 
    "verifyFeature", 
    "verifyLog"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.core.handler.FeaturesSettings.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.FeaturesSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.FeaturesSettings.update

- Kind: method
- Signature: (self, rejected, accepted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.FeaturesSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rejected", 
      "accepted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.FeaturesSettings.verifyFeature

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.FeaturesSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.FeaturesSettings.verifyLog

- Kind: method
- Signature: (self, log)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.FeaturesSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "log"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.HTTP_DEFAULT_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### uilogging.core.handler.HTTP_OK_STATUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### uilogging.core.handler.HTTP_SESSION_EXPIRED

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### uilogging.core.handler.HttpHeaders

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AUTH_TOKEN", 
    "CONTENT_TYPE", 
    "USER_ID", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.core.handler.LOGS_FORCE_SEND_PERIOD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### uilogging.core.handler.LOGS_MAX_QUEUE_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### uilogging.core.handler.LOGS_SEND_PERIOD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### uilogging.core.handler.LogHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_getSession", 
    "_isPlayer", 
    "_periodicSend", 
    "_receive", 
    "_send", 
    "_startSender", 
    "_stopSender", 
    "_tryToSendBatch", 
    "add", 
    "destroy", 
    "destroyed", 
    "getSessionLifetime", 
    "isFeatureEnabled", 
    "logImmediately", 
    "startSender"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.core.handler.LogHandler._getSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.LogHandler._isPlayer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.LogHandler"
}

### uilogging.core.handler.LogHandler._periodicSend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.LogHandler._receive

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.core.handler.LogHandler._send

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "session", 
      "logs", 
      "wait"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.LogHandler._startSender

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.core.handler.LogHandler._stopSender

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.LogHandler._tryToSendBatch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomplete"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.LogHandler.add

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.core.handler.LogHandler.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flush"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.LogHandler.destroyed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.LogHandler"
}

### uilogging.core.handler.LogHandler.getSessionLifetime

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.core.handler.LogHandler.isFeatureEnabled

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.core.handler.LogHandler.logImmediately

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.core.handler.LogHandler.startSender

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.core.handler.LogLevels

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEBUG", 
    "INFO", 
    "NOTSET", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.core.handler.LogRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_properties", 
    "action", 
    "broken", 
    "feature", 
    "group", 
    "level", 
    "partnerID", 
    "time", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.core.handler.LogRecord.action

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.LogRecord"
}

### uilogging.core.handler.LogRecord.broken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.LogRecord"
}

### uilogging.core.handler.LogRecord.feature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.LogRecord"
}

### uilogging.core.handler.LogRecord.group

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.LogRecord"
}

### uilogging.core.handler.LogRecord.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.LogRecord"
}

### uilogging.core.handler.LogRecord.partnerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.LogRecord"
}

### uilogging.core.handler.LogRecord.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.LogRecord"
}

### uilogging.core.handler.LogRecord.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/log.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.SafeEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Event.Event"
  ]
}

### uilogging.core.handler.Session

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_clear", 
    "_getSessionData", 
    "_isInitialized", 
    "_update", 
    "destroy", 
    "get", 
    "remove", 
    "request", 
    "update", 
    "webController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.core.handler.Session._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.Session", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/session.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.Session._getSessionData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.Session", 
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

### uilogging.core.handler.Session._isInitialized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.Session"
}

### uilogging.core.handler.Session._update

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.Session", 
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

### uilogging.core.handler.Session.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.Session", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/session.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.Session.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.Session", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/session.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.Session.remove

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.Session", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/session.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.Session.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.Session", 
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

### uilogging.core.handler.Session.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.Session", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/session.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler._ifDestroyed

- Kind: function
- Signature: (result=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "result"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/uilogging/core/handler.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.getWithContext

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "loggerName", 
      "instance"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/log/adapters.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### uilogging.core.handler.grouper

- Kind: function
- Signature: (iterable, batch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "iterable", 
      "batch"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/common.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.isPlayerAccount

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.core.handler.safeCancelCallback

- Kind: function
- Signature: (callbackID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callbackID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.handler.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "wrapped", 
      "assigned", 
      "updated"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 39, 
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

- uilogging.core.handler.Delayer — DECLARES_METHOD → uilogging.core.handler.Delayer._call (Runtime class dictionary)
- uilogging.core.handler.Delayer — DECLARES_METHOD → uilogging.core.handler.Delayer.destroy (Runtime class dictionary)
- uilogging.core.handler.Delayer — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.core.handler.FeatureSettings — DECLARES_METHOD → uilogging.core.handler.FeatureSettings.verifyLog (Runtime class dictionary)
- uilogging.core.handler.FeatureSettings — DECLARES_PROPERTY → uilogging.core.handler.FeatureSettings.params (Runtime property descriptor)
- uilogging.core.handler.FeatureSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.core.handler.FeaturesSettings — DECLARES_METHOD → uilogging.core.handler.FeaturesSettings.destroy (Runtime class dictionary)
- uilogging.core.handler.FeaturesSettings — DECLARES_METHOD → uilogging.core.handler.FeaturesSettings.update (Runtime class dictionary)
- uilogging.core.handler.FeaturesSettings — DECLARES_METHOD → uilogging.core.handler.FeaturesSettings.verifyFeature (Runtime class dictionary)
- uilogging.core.handler.FeaturesSettings — DECLARES_METHOD → uilogging.core.handler.FeaturesSettings.verifyLog (Runtime class dictionary)
- uilogging.core.handler.FeaturesSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.core.handler.HttpHeaders — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.core.handler.HttpHeaders — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.core.handler.LogHandler — DECLARES_METHOD → uilogging.core.handler.LogHandler._getSession (Runtime class dictionary)
- uilogging.core.handler.LogHandler — DECLARES_METHOD → uilogging.core.handler.LogHandler._periodicSend (Runtime class dictionary)
- uilogging.core.handler.LogHandler — DECLARES_METHOD → uilogging.core.handler.LogHandler._receive (Runtime class dictionary)
- uilogging.core.handler.LogHandler — DECLARES_METHOD → uilogging.core.handler.LogHandler._send (Runtime class dictionary)
- uilogging.core.handler.LogHandler — DECLARES_METHOD → uilogging.core.handler.LogHandler._startSender (Runtime class dictionary)
- uilogging.core.handler.LogHandler — DECLARES_METHOD → uilogging.core.handler.LogHandler._stopSender (Runtime class dictionary)
- uilogging.core.handler.LogHandler — DECLARES_METHOD → uilogging.core.handler.LogHandler._tryToSendBatch (Runtime class dictionary)
- uilogging.core.handler.LogHandler — DECLARES_METHOD → uilogging.core.handler.LogHandler.add (Runtime class dictionary)
- uilogging.core.handler.LogHandler — DECLARES_METHOD → uilogging.core.handler.LogHandler.destroy (Runtime class dictionary)
- uilogging.core.handler.LogHandler — DECLARES_METHOD → uilogging.core.handler.LogHandler.getSessionLifetime (Runtime class dictionary)
- uilogging.core.handler.LogHandler — DECLARES_METHOD → uilogging.core.handler.LogHandler.isFeatureEnabled (Runtime class dictionary)
- uilogging.core.handler.LogHandler — DECLARES_METHOD → uilogging.core.handler.LogHandler.logImmediately (Runtime class dictionary)
- uilogging.core.handler.LogHandler — DECLARES_METHOD → uilogging.core.handler.LogHandler.startSender (Runtime class dictionary)
- uilogging.core.handler.LogHandler — DECLARES_PROPERTY → uilogging.core.handler.LogHandler._isPlayer (Runtime property descriptor)
- uilogging.core.handler.LogHandler — DECLARES_PROPERTY → uilogging.core.handler.LogHandler.destroyed (Runtime property descriptor)
- uilogging.core.handler.LogHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.core.handler.LogLevels — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.core.handler.LogRecord — DECLARES_METHOD → uilogging.core.handler.LogRecord.toDict (Runtime class dictionary)
- uilogging.core.handler.LogRecord — DECLARES_PROPERTY → uilogging.core.handler.LogRecord.action (Runtime property descriptor)
- uilogging.core.handler.LogRecord — DECLARES_PROPERTY → uilogging.core.handler.LogRecord.broken (Runtime property descriptor)
- uilogging.core.handler.LogRecord — DECLARES_PROPERTY → uilogging.core.handler.LogRecord.feature (Runtime property descriptor)
- uilogging.core.handler.LogRecord — DECLARES_PROPERTY → uilogging.core.handler.LogRecord.group (Runtime property descriptor)
- uilogging.core.handler.LogRecord — DECLARES_PROPERTY → uilogging.core.handler.LogRecord.level (Runtime property descriptor)
- uilogging.core.handler.LogRecord — DECLARES_PROPERTY → uilogging.core.handler.LogRecord.partnerID (Runtime property descriptor)
- uilogging.core.handler.LogRecord — DECLARES_PROPERTY → uilogging.core.handler.LogRecord.time (Runtime property descriptor)
- uilogging.core.handler.LogRecord — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.core.handler.SafeEvent — INHERITS → Event.Event (Runtime class __bases__)
- uilogging.core.handler.Session — DECLARES_METHOD → uilogging.core.handler.Session._clear (Runtime class dictionary)
- uilogging.core.handler.Session — DECLARES_METHOD → uilogging.core.handler.Session._getSessionData (Runtime class dictionary)
- uilogging.core.handler.Session — DECLARES_METHOD → uilogging.core.handler.Session._update (Runtime class dictionary)
- uilogging.core.handler.Session — DECLARES_METHOD → uilogging.core.handler.Session.destroy (Runtime class dictionary)
- uilogging.core.handler.Session — DECLARES_METHOD → uilogging.core.handler.Session.get (Runtime class dictionary)
- uilogging.core.handler.Session — DECLARES_METHOD → uilogging.core.handler.Session.remove (Runtime class dictionary)
- uilogging.core.handler.Session — DECLARES_METHOD → uilogging.core.handler.Session.request (Runtime class dictionary)
- uilogging.core.handler.Session — DECLARES_METHOD → uilogging.core.handler.Session.update (Runtime class dictionary)
- uilogging.core.handler.Session — DECLARES_PROPERTY → uilogging.core.handler.Session._isInitialized (Runtime property descriptor)
- uilogging.core.handler.Session — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.core.handler.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.core.handler — IMPORTS → BigWorld (Runtime module namespace reference)
- uilogging.core.handler — IMPORTS → binascii (Runtime module namespace reference)
- uilogging.core.handler — IMPORTS → json (Runtime module namespace reference)
- uilogging.core.handler — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)
- uilogging.core.handler — IMPORTS → typing (Runtime module namespace reference)
- uilogging.core.handler — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:55Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 57 relationships.

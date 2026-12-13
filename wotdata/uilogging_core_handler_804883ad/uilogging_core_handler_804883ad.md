# uilogging.core.handler runtime API

- Module: uilogging.core.handler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:07Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### uilogging.core.handler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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
  "attribute_count": 8, 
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
  "owner_class": "uilogging.core.handler.Delayer"
}

### uilogging.core.handler.Delayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.Delayer"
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
  "attribute_count": 14, 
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
  "owner_class": "uilogging.core.handler.FeatureSettings"
}

### uilogging.core.handler.FeaturesSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "uilogging.core.handler.FeaturesSettings"
}

### uilogging.core.handler.FeaturesSettings.update

- Kind: method
- Signature: (self, rejected, accepted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.FeaturesSettings"
}

### uilogging.core.handler.FeaturesSettings.verifyFeature

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.FeaturesSettings"
}

### uilogging.core.handler.FeaturesSettings.verifyLog

- Kind: method
- Signature: (self, log)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.FeaturesSettings"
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
  "attribute_count": 15, 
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
  "attribute_count": 20, 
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
  "owner_class": "uilogging.core.handler.LogHandler"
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
  "owner_class": "uilogging.core.handler.LogHandler"
}

### uilogging.core.handler.LogHandler._receive

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler"
}

### uilogging.core.handler.LogHandler._send

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler"
}

### uilogging.core.handler.LogHandler._startSender

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler"
}

### uilogging.core.handler.LogHandler._stopSender

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler"
}

### uilogging.core.handler.LogHandler._tryToSendBatch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler"
}

### uilogging.core.handler.LogHandler.add

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler"
}

### uilogging.core.handler.LogHandler.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler"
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
  "owner_class": "uilogging.core.handler.LogHandler"
}

### uilogging.core.handler.LogHandler.isFeatureEnabled

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler"
}

### uilogging.core.handler.LogHandler.logImmediately

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler"
}

### uilogging.core.handler.LogHandler.startSender

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.LogHandler"
}

### uilogging.core.handler.LogLevels

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 16, 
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
  "owner_class": "uilogging.core.handler.LogRecord"
}

### uilogging.core.handler.SafeEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 15, 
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
  "owner_class": "uilogging.core.handler.Session"
}

### uilogging.core.handler.Session._getSessionData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.Session"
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
  "owner_class": "uilogging.core.handler.Session"
}

### uilogging.core.handler.Session.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.Session"
}

### uilogging.core.handler.Session.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.Session"
}

### uilogging.core.handler.Session.remove

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.Session"
}

### uilogging.core.handler.Session.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.Session"
}

### uilogging.core.handler.Session.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.handler.Session"
}

### uilogging.core.handler._ifDestroyed

- Kind: function
- Signature: (result=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### uilogging.core.handler.getWithContext

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### uilogging.core.handler.grouper

- Kind: function
- Signature: (iterable, batch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### uilogging.core.handler.isPlayerAccount

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### uilogging.core.handler.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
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
  "callable": true
}

### uilogging.core.handler.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:37:07Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 57 relationships.

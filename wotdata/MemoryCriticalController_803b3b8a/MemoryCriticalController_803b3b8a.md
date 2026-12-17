# MemoryCriticalController runtime API

- Module: MemoryCriticalController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:49Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### MemoryCriticalController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "Event", 
    "IGameSessionController", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_NOTE", 
    "MemoryCriticalController", 
    "MemoryCriticalLogger", 
    "absolute_import", 
    "dependency", 
    "g_critMemHandler", 
    "partial"
  ]
}

### MemoryCriticalController.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### MemoryCriticalController.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

### MemoryCriticalController.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MemoryCriticalController.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MemoryCriticalController.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MemoryCriticalController.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MemoryCriticalController.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MemoryCriticalController.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MemoryCriticalController.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MemoryCriticalController.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MemoryCriticalController.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MemoryCriticalController.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MemoryCriticalController.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MemoryCriticalController.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MemoryCriticalController.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

### MemoryCriticalController.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

### MemoryCriticalController.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

### MemoryCriticalController.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

### MemoryCriticalController.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

### MemoryCriticalController.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

### MemoryCriticalController.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MemoryCriticalController.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MemoryCriticalController.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

### MemoryCriticalController.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

### MemoryCriticalController.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

### MemoryCriticalController.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.IGameSessionController"
}

### MemoryCriticalController.LOG_CURRENT_EXCEPTION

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

### MemoryCriticalController.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### MemoryCriticalController.LOG_NOTE

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### MemoryCriticalController.MemoryCriticalController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ORIGIN_DEFAULT", 
    "_MemoryCriticalController__checkStep", 
    "_MemoryCriticalController__getLoweredOption", 
    "_MemoryCriticalController__getLoweredOptionLabel", 
    "_MemoryCriticalController__setGraphicsSetting", 
    "cleanupCheck", 
    "destroy", 
    "gameSession", 
    "initializeLogger", 
    "messages", 
    "restore", 
    "startSelfcheck"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### MemoryCriticalController.MemoryCriticalController._MemoryCriticalController__checkStep

- Kind: method
- Signature: (self, blockSize, dt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MemoryCriticalController.MemoryCriticalController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "blockSize", 
      "dt"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MemoryCriticalController.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MemoryCriticalController.MemoryCriticalController._MemoryCriticalController__getLoweredOption

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MemoryCriticalController.MemoryCriticalController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MemoryCriticalController.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MemoryCriticalController.MemoryCriticalController._MemoryCriticalController__getLoweredOptionLabel

- Kind: method
- Signature: (self, token, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MemoryCriticalController.MemoryCriticalController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "token", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MemoryCriticalController.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MemoryCriticalController.MemoryCriticalController._MemoryCriticalController__setGraphicsSetting

- Kind: method
- Signature: (label, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MemoryCriticalController.MemoryCriticalController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "label", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MemoryCriticalController.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MemoryCriticalController.MemoryCriticalController.cleanupCheck

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MemoryCriticalController.MemoryCriticalController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MemoryCriticalController.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MemoryCriticalController.MemoryCriticalController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MemoryCriticalController.MemoryCriticalController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MemoryCriticalController.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MemoryCriticalController.MemoryCriticalController.initializeLogger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MemoryCriticalController.MemoryCriticalController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MemoryCriticalController.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MemoryCriticalController.MemoryCriticalController.messages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MemoryCriticalController.MemoryCriticalController"
}

### MemoryCriticalController.MemoryCriticalController.restore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MemoryCriticalController.MemoryCriticalController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MemoryCriticalController.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MemoryCriticalController.MemoryCriticalController.startSelfcheck

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MemoryCriticalController.MemoryCriticalController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MemoryCriticalController.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MemoryCriticalController.MemoryCriticalLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "initialize", 
    "log"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### MemoryCriticalController.MemoryCriticalLogger.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MemoryCriticalController.MemoryCriticalLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/performance/critical/loggers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MemoryCriticalController.MemoryCriticalLogger.log

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MemoryCriticalController.MemoryCriticalLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### MemoryCriticalController.g_critMemHandler

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_MemoryCriticalController__loweredSettings", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_MemoryCriticalController__selfCheckInProgress", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onMemCrit", 
      "type": "Event.Event"
    }, 
    {
      "name": "_MemoryCriticalController__messages", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_MemoryCriticalController__needReboot", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_memoryLogger", 
      "type": "uilogging.performance.critical.loggers.MemoryCriticalLogger"
    }
  ], 
  "class": "MemoryCriticalController.MemoryCriticalController"
}

### MemoryCriticalController.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- MemoryCriticalController.IGameSessionController — DECLARES_METHOD → MemoryCriticalController.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- MemoryCriticalController.IGameSessionController — DECLARES_METHOD → MemoryCriticalController.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- MemoryCriticalController.IGameSessionController — DECLARES_METHOD → MemoryCriticalController.IGameSessionController.getKickAtTime (Runtime class dictionary)
- MemoryCriticalController.IGameSessionController — DECLARES_METHOD → MemoryCriticalController.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- MemoryCriticalController.IGameSessionController — DECLARES_METHOD → MemoryCriticalController.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- MemoryCriticalController.IGameSessionController — DECLARES_METHOD → MemoryCriticalController.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- MemoryCriticalController.IGameSessionController — DECLARES_METHOD → MemoryCriticalController.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- MemoryCriticalController.IGameSessionController — DECLARES_PROPERTY → MemoryCriticalController.IGameSessionController.battlesCount (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController — DECLARES_PROPERTY → MemoryCriticalController.IGameSessionController.isAdult (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController — DECLARES_PROPERTY → MemoryCriticalController.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController — DECLARES_PROPERTY → MemoryCriticalController.IGameSessionController.isParentControlActive (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController — DECLARES_PROPERTY → MemoryCriticalController.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController — DECLARES_PROPERTY → MemoryCriticalController.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController — DECLARES_PROPERTY → MemoryCriticalController.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController — DECLARES_PROPERTY → MemoryCriticalController.IGameSessionController.lastBanMsg (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController — DECLARES_PROPERTY → MemoryCriticalController.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController — DECLARES_PROPERTY → MemoryCriticalController.IGameSessionController.sessionDuration (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController — DECLARES_PROPERTY → MemoryCriticalController.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- MemoryCriticalController.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- MemoryCriticalController.MemoryCriticalController — DECLARES_METHOD → MemoryCriticalController.MemoryCriticalController._MemoryCriticalController__checkStep (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalController — DECLARES_METHOD → MemoryCriticalController.MemoryCriticalController._MemoryCriticalController__getLoweredOption (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalController — DECLARES_METHOD → MemoryCriticalController.MemoryCriticalController._MemoryCriticalController__getLoweredOptionLabel (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalController — DECLARES_METHOD → MemoryCriticalController.MemoryCriticalController._MemoryCriticalController__setGraphicsSetting (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalController — DECLARES_METHOD → MemoryCriticalController.MemoryCriticalController.cleanupCheck (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalController — DECLARES_METHOD → MemoryCriticalController.MemoryCriticalController.destroy (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalController — DECLARES_METHOD → MemoryCriticalController.MemoryCriticalController.initializeLogger (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalController — DECLARES_METHOD → MemoryCriticalController.MemoryCriticalController.restore (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalController — DECLARES_METHOD → MemoryCriticalController.MemoryCriticalController.startSelfcheck (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalController — DECLARES_PROPERTY → MemoryCriticalController.MemoryCriticalController.messages (Runtime property descriptor)
- MemoryCriticalController.MemoryCriticalController — INHERITS → __builtin__.object (Runtime class __bases__)
- MemoryCriticalController.MemoryCriticalLogger — DECLARES_METHOD → MemoryCriticalController.MemoryCriticalLogger.initialize (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalLogger — DECLARES_METHOD → MemoryCriticalController.MemoryCriticalLogger.log (Runtime class dictionary)
- MemoryCriticalController.MemoryCriticalLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- MemoryCriticalController.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- MemoryCriticalController — EXPOSES_RUNTIME_INSTANCE → MemoryCriticalController.MemoryCriticalController (Instance found in module global namespace)
- MemoryCriticalController — IMPORTS → BigWorld (Runtime module namespace reference)
- MemoryCriticalController — IMPORTS → Event (Runtime module namespace reference)
- MemoryCriticalController — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:49Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 38 relationships.

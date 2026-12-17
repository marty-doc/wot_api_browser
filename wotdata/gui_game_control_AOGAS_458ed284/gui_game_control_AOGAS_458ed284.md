# gui.game_control.AOGAS runtime API

- Module: gui.game_control.AOGAS
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:15Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### gui.game_control.AOGAS

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ACCOUNT_ATTR", 
    "AOGASController", 
    "AOGAS_FORCE_START_NOTIFY", 
    "AOGAS_NOTIFY_MSG", 
    "AOGAS_NOTIFY_PERIOD", 
    "AOGAS_NOTIFY_TIME", 
    "AOGAS_TIME", 
    "AttributeEnumItem", 
    "BigWorld", 
    "Enumeration", 
    "Event", 
    "IAOGASController", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "TIME_MODIFER", 
    "_AOGASNotificator", 
    "_DEFAULT_AOGAS_NOTIFY_TIMEOUT", 
    "absolute_import", 
    "division", 
    "round", 
    "time", 
    "time_utils", 
    "weakref"
  ]
}

### gui.game_control.AOGAS.ACCOUNT_ATTR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ADMIN", 
    "ALPHA", 
    "AOGAS", 
    "ARENA_CHANGE", 
    "BATTLE_TYPE_CHANGE", 
    "CBETA", 
    "CHAT_ADMIN", 
    "CLAN", 
    "DAILY_BONUS_1", 
    "DAILY_BONUS_2", 
    "DAILY_MULTIPLIED_XP", 
    "EXCLUDED_FROM_FAIRPLAY", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "MERCENARY", 
    "NEWBIE_FEATURES_DISABLED", 
    "OBETA", 
    "OUT_OF_SESSION_WALLET", 
    "PAYMENTS", 
    "PREMIUM", 
    "RANDOM_BATTLES", 
    "RATING", 
    "ROAMING", 
    "STATISTICS", 
    "SUSPENDED", 
    "USER_INFO"
  ], 
  "bases": []
}

### gui.game_control.AOGAS.AOGASController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_AOGASController__notifyAccount", 
    "_AOGASController__receiveAccOnline", 
    "_AOGASController__receiveAccountAttrs", 
    "_AOGASController__requestRequiredInfo", 
    "fini", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IAOGASController"
  ]
}

### gui.game_control.AOGAS.AOGASController._AOGASController__notifyAccount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS.AOGASController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "collect"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/AOGAS.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS.AOGASController._AOGASController__receiveAccOnline

- Kind: method
- Signature: (self, resultID, accOnline)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS.AOGASController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "resultID", 
      "accOnline"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AOGAS.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS.AOGASController._AOGASController__receiveAccountAttrs

- Kind: method
- Signature: (self, resultID, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS.AOGASController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "resultID", 
      "attrs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AOGAS.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS.AOGASController._AOGASController__requestRequiredInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS.AOGASController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AOGAS.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS.AOGASController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS.AOGASController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AOGAS.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS.AOGASController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS.AOGASController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AOGAS.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS.AOGASController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS.AOGASController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AOGAS.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS.AOGASController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS.AOGASController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AOGAS.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS.AOGASController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS.AOGASController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AOGAS.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS.AOGAS_FORCE_START_NOTIFY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.game_control.AOGAS.AOGAS_NOTIFY_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AOND_2_3", 
    "AOND_3_5", 
    "AOND_END", 
    "AOND_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.AOGAS.AOGAS_NOTIFY_TIME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AOND_1", 
    "AOND_2", 
    "AOND_3", 
    "AOND_5"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.AOGAS.AOGAS_TIME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "NO_GAIN", 
    "REDUCED_GAIN", 
    "RESET"
  ], 
  "bases": []
}

### gui.game_control.AOGAS.AttributeEnumItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_AttributeEnumItem__data", 
    "get"
  ], 
  "bases": [
    "enumerations.EnumItem"
  ]
}

### gui.game_control.AOGAS.AttributeEnumItem.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS.AttributeEnumItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attr", 
      "defval"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS.Enumeration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

<member '__doc__' of 'Enumeration' objects>

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Enumeration__appendEnumItem", 
    "_Enumeration__appendEnumItems", 
    "_Enumeration__idxLookup", 
    "_Enumeration__lookup", 
    "all", 
    "inject", 
    "keys", 
    "lookup", 
    "of"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.AOGAS.Enumeration._Enumeration__appendEnumItem

- Kind: method
- Signature: (self, idx, enumItem, instance, uniqueNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS.Enumeration", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "idx", 
      "enumItem", 
      "instance", 
      "uniqueNames"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS.Enumeration._Enumeration__appendEnumItems

- Kind: method
- Signature: (self, enumList, instance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS.Enumeration", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enumList", 
      "instance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS.Enumeration.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS.Enumeration", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS.Enumeration.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS.Enumeration", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enumList", 
      "instance"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS.Enumeration.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS.Enumeration", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS.Enumeration.lookup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS.Enumeration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS.Enumeration.of

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS.Enumeration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS.IAOGASController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onNotifyAccount"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.AOGAS.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.AOGAS.LOG_ERROR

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

### gui.game_control.AOGAS.TIME_MODIFER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.AOGAS._AOGASNotificator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_AOGASNotificator__doNotify", 
    "_AOGASNotificator__getNextNotifyTime", 
    "_AOGASNotificator__getNotifyMessages", 
    "_AOGASNotificator__getNotifyPeriod", 
    "_AOGASNotificator__getPrevNotifyTime", 
    "_AOGASNotificator__notify", 
    "isStarted", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__doNotify

- Kind: method
- Signature: (self, messages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS._AOGASNotificator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "messages"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AOGAS.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__getNextNotifyTime

- Kind: method
- Signature: (self, AOND)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS._AOGASNotificator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "AOND"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AOGAS.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__getNotifyMessages

- Kind: method
- Signature: (self, AOND)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS._AOGASNotificator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "AOND"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AOGAS.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__getNotifyPeriod

- Kind: method
- Signature: (self, AOND)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS._AOGASNotificator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "AOND"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AOGAS.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__getPrevNotifyTime

- Kind: method
- Signature: (self, AOND)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS._AOGASNotificator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "AOND"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AOGAS.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__notify

- Kind: method
- Signature: (self, notifyPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS._AOGASNotificator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notifyPeriod"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AOGAS.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS._AOGASNotificator.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS._AOGASNotificator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AOGAS.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS._AOGASNotificator.start

- Kind: method
- Signature: (self, AOND)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS._AOGASNotificator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "AOND"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AOGAS.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS._AOGASNotificator.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.AOGAS._AOGASNotificator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AOGAS.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.AOGAS._DEFAULT_AOGAS_NOTIFY_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.game_control.AOGAS.round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "number", 
      "ndigits"
    ], 
    "code_flags": 8259, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/newround.py", 
    "first_line": 13, 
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

- gui.game_control.AOGAS.AOGASController — DECLARES_METHOD → gui.game_control.AOGAS.AOGASController._AOGASController__notifyAccount (Runtime class dictionary)
- gui.game_control.AOGAS.AOGASController — DECLARES_METHOD → gui.game_control.AOGAS.AOGASController._AOGASController__receiveAccOnline (Runtime class dictionary)
- gui.game_control.AOGAS.AOGASController — DECLARES_METHOD → gui.game_control.AOGAS.AOGASController._AOGASController__receiveAccountAttrs (Runtime class dictionary)
- gui.game_control.AOGAS.AOGASController — DECLARES_METHOD → gui.game_control.AOGAS.AOGASController._AOGASController__requestRequiredInfo (Runtime class dictionary)
- gui.game_control.AOGAS.AOGASController — DECLARES_METHOD → gui.game_control.AOGAS.AOGASController.fini (Runtime class dictionary)
- gui.game_control.AOGAS.AOGASController — DECLARES_METHOD → gui.game_control.AOGAS.AOGASController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.AOGAS.AOGASController — DECLARES_METHOD → gui.game_control.AOGAS.AOGASController.onDisconnected (Runtime class dictionary)
- gui.game_control.AOGAS.AOGASController — DECLARES_METHOD → gui.game_control.AOGAS.AOGASController.onLobbyInited (Runtime class dictionary)
- gui.game_control.AOGAS.AOGASController — DECLARES_METHOD → gui.game_control.AOGAS.AOGASController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.AOGAS.AOGASController — INHERITS → skeletons.gui.game_control.IAOGASController (Runtime class __bases__)
- gui.game_control.AOGAS.AOGAS_NOTIFY_PERIOD — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.AOGAS.AOGAS_NOTIFY_TIME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.AOGAS.AttributeEnumItem — DECLARES_METHOD → gui.game_control.AOGAS.AttributeEnumItem.get (Runtime class dictionary)
- gui.game_control.AOGAS.AttributeEnumItem — INHERITS → enumerations.EnumItem (Runtime class __bases__)
- gui.game_control.AOGAS.Enumeration — DECLARES_METHOD → gui.game_control.AOGAS.Enumeration._Enumeration__appendEnumItem (Runtime class dictionary)
- gui.game_control.AOGAS.Enumeration — DECLARES_METHOD → gui.game_control.AOGAS.Enumeration._Enumeration__appendEnumItems (Runtime class dictionary)
- gui.game_control.AOGAS.Enumeration — DECLARES_METHOD → gui.game_control.AOGAS.Enumeration.all (Runtime class dictionary)
- gui.game_control.AOGAS.Enumeration — DECLARES_METHOD → gui.game_control.AOGAS.Enumeration.inject (Runtime class dictionary)
- gui.game_control.AOGAS.Enumeration — DECLARES_METHOD → gui.game_control.AOGAS.Enumeration.keys (Runtime class dictionary)
- gui.game_control.AOGAS.Enumeration — DECLARES_METHOD → gui.game_control.AOGAS.Enumeration.lookup (Runtime class dictionary)
- gui.game_control.AOGAS.Enumeration — DECLARES_METHOD → gui.game_control.AOGAS.Enumeration.of (Runtime class dictionary)
- gui.game_control.AOGAS.Enumeration — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.AOGAS.IAOGASController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.AOGAS._AOGASNotificator — DECLARES_METHOD → gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__doNotify (Runtime class dictionary)
- gui.game_control.AOGAS._AOGASNotificator — DECLARES_METHOD → gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__getNextNotifyTime (Runtime class dictionary)
- gui.game_control.AOGAS._AOGASNotificator — DECLARES_METHOD → gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__getNotifyMessages (Runtime class dictionary)
- gui.game_control.AOGAS._AOGASNotificator — DECLARES_METHOD → gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__getNotifyPeriod (Runtime class dictionary)
- gui.game_control.AOGAS._AOGASNotificator — DECLARES_METHOD → gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__getPrevNotifyTime (Runtime class dictionary)
- gui.game_control.AOGAS._AOGASNotificator — DECLARES_METHOD → gui.game_control.AOGAS._AOGASNotificator._AOGASNotificator__notify (Runtime class dictionary)
- gui.game_control.AOGAS._AOGASNotificator — DECLARES_METHOD → gui.game_control.AOGAS._AOGASNotificator.isStarted (Runtime class dictionary)
- gui.game_control.AOGAS._AOGASNotificator — DECLARES_METHOD → gui.game_control.AOGAS._AOGASNotificator.start (Runtime class dictionary)
- gui.game_control.AOGAS._AOGASNotificator — DECLARES_METHOD → gui.game_control.AOGAS._AOGASNotificator.stop (Runtime class dictionary)
- gui.game_control.AOGAS._AOGASNotificator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.AOGAS — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.AOGAS — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.AOGAS — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.game_control.AOGAS — IMPORTS → time (Runtime module namespace reference)
- gui.game_control.AOGAS — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:15Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 38 relationships.

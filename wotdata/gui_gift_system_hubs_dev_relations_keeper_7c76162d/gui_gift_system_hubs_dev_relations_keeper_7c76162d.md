# gui.gift_system.hubs.dev.relations_keeper runtime API

- Module: gui.gift_system.hubs.dev.relations_keeper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:28Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.gift_system.hubs.dev.relations_keeper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "GiftEventBaseKeeper", 
    "GiftEventDevKeeper", 
    "IDevMessagesPusher", 
    "_logger", 
    "logging", 
    "text_styles", 
    "typing"
  ]
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_GiftEventBaseKeeper__clearAllRelations", 
    "_GiftEventBaseKeeper__clearCallback", 
    "_GiftEventBaseKeeper__currentTimeInterval", 
    "_GiftEventBaseKeeper__expireDelta", 
    "_GiftEventBaseKeeper__expireTime", 
    "_GiftEventBaseKeeper__getTimestampInterval", 
    "_GiftEventBaseKeeper__incomeRelations", 
    "_GiftEventBaseKeeper__isCurrentTimestamp", 
    "_GiftEventBaseKeeper__outcomeRelations", 
    "_GiftEventBaseKeeper__sendLimit", 
    "_GiftEventBaseKeeper__updateCurrentTimeInterval", 
    "_GiftEventBaseKeeper__updateExpiredRelations", 
    "_processIncomeMessage", 
    "_processOutcomeMessage", 
    "_processWebState", 
    "destroy", 
    "getClearingDelta", 
    "getExpirationDelta", 
    "getIncomeRelations", 
    "getOutcomeRelations", 
    "getSendLimit", 
    "isMessagesEnabled", 
    "isMessagesSuspended", 
    "processIncomeMessage", 
    "processOutcomeMessage", 
    "processWebState", 
    "reset", 
    "updateSettings"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__clearAllRelations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__getTimestampInterval

- Kind: method
- Signature: (self, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timestamp"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__isCurrentTimestamp

- Kind: method
- Signature: (self, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timestamp"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__updateCurrentTimeInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__updateExpiredRelations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._processIncomeMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "messenger"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._processOutcomeMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "messenger"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._processWebState

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "messenger"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getClearingDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getExpirationDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getIncomeRelations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "implicitCopy"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getOutcomeRelations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "implicitCopy"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getSendLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.isMessagesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.isMessagesSuspended

- Kind: method
- Signature: (self, messageData, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "messageData"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.processIncomeMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "messenger"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.processOutcomeMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "messenger"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.processWebState

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "messenger"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.updateSettings

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_formatMessage", 
    "_processIncomeMessage", 
    "_processOutcomeMessage", 
    "_processWebState", 
    "processWebState"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
    "gui.gift_system.hubs.dev.IDevMessagesPusher"
  ]
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper._formatMessage

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/dev/relations_keeper.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper._processIncomeMessage

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/dev/relations_keeper.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper._processOutcomeMessage

- Kind: method
- Signature: (self, outcomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outcomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/dev/relations_keeper.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper._processWebState

- Kind: method
- Signature: (self, webState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "webState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/dev/relations_keeper.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper.processWebState

- Kind: method
- Signature: (self, webState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "webState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/dev/relations_keeper.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_formatMessage", 
    "_pushClientMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher._formatMessage

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/dev/__init__.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher._pushClientMessage

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/dev/__init__.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.relations_keeper._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__clearAllRelations (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__getTimestampInterval (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__isCurrentTimestamp (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__updateCurrentTimeInterval (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__updateExpiredRelations (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._processIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._processOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper._processWebState (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.destroy (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getClearingDelta (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getExpirationDelta (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getIncomeRelations (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getOutcomeRelations (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.getSendLimit (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.processIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.processOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.reset (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — INHERITS → gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper (Runtime class __bases__)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventBaseKeeper — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper._processIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper._processOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper._processWebState (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper — INHERITS → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper (Runtime class __bases__)
- gui.gift_system.hubs.dev.relations_keeper.GiftEventDevKeeper — INHERITS → gui.gift_system.hubs.dev.IDevMessagesPusher (Runtime class __bases__)
- gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher — DECLARES_METHOD → gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher._pushClientMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.relations_keeper.IDevMessagesPusher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.dev.relations_keeper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.gift_system.hubs.dev.relations_keeper — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.gift_system.hubs.dev.relations_keeper — IMPORTS → logging (Runtime module namespace reference)
- gui.gift_system.hubs.dev.relations_keeper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:28Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 37 relationships.

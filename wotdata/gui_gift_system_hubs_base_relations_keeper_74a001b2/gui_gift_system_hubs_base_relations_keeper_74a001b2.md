# gui.gift_system.hubs.base.relations_keeper runtime API

- Module: gui.gift_system.hubs.base.relations_keeper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:26Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### gui.gift_system.hubs.base.relations_keeper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseMessegesDelayer", 
    "GiftEventBaseKeeper", 
    "GiftMessageType", 
    "GifterResponseState", 
    "IGiftEventKeeper", 
    "Notifiable", 
    "SimpleNotifier", 
    "_DEFAULT_SEND_LIMIT", 
    "_ENDLESS_INTERVAL", 
    "defaultdict", 
    "getCurrentTimestamp", 
    "ifMessagesAllowed", 
    "ifMessagesEnabled", 
    "typing"
  ]
}

### gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_clearMessagesQueue", 
    "_msgHandlers", 
    "_msgQueue", 
    "_processMessagesQueue", 
    "addToQueue", 
    "destroy", 
    "isMessagesEnabled", 
    "isMessagesSuspended"
  ], 
  "bases": [
    "gui.gift_system.hubs.subsystems.BaseHubSubsystem"
  ]
}

### gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer._clearMessagesQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/subsystems.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer._processMessagesQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/subsystems.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer.addToQueue

- Kind: method
- Signature: (self, msgType, msgData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "msgType", 
      "msgData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/subsystems.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/subsystems.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer.isMessagesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/subsystems.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer.isMessagesSuspended

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/subsystems.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper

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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__clearAllRelations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__getTimestampInterval

- Kind: method
- Signature: (self, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__isCurrentTimestamp

- Kind: method
- Signature: (self, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__updateCurrentTimeInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__updateExpiredRelations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._processIncomeMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._processOutcomeMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._processWebState

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getClearingDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getExpirationDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getIncomeRelations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getOutcomeRelations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getSendLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.isMessagesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.isMessagesSuspended

- Kind: method
- Signature: (self, messageData, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.processIncomeMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.processOutcomeMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.processWebState

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.updateSettings

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper", 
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

### gui.gift_system.hubs.base.relations_keeper.GiftMessageType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "HISTORY", 
    "INCOME", 
    "LIMITS", 
    "OUTCOME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.gift_system.hubs.base.relations_keeper.GifterResponseState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CENTER_DISCONNECTED", 
    "REQUESTS_DISABLED", 
    "REQUEST_IN_PROGRESS", 
    "WEB_FAILURE", 
    "WEB_SUCCESS", 
    "WGCG_NOT_AVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getClearingDelta", 
    "getExpirationDelta", 
    "getIncomeRelations", 
    "getOutcomeRelations", 
    "getSendLimit", 
    "isMessagesEnabled", 
    "isMessagesSuspended", 
    "processIncomeMessage", 
    "processOutcomeMessage", 
    "processWebState"
  ], 
  "bases": [
    "gui.gift_system.hubs.subsystems.BaseMessegesDelayer"
  ]
}

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getClearingDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getExpirationDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getIncomeRelations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper", 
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
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getOutcomeRelations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper", 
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
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getSendLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.isMessagesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.isMessagesSuspended

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.processIncomeMessage

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.processOutcomeMessage

- Kind: method
- Signature: (self, outcomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outcomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.processWebState

- Kind: method
- Signature: (self, webState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "webState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/relations_keeper.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.gift_system.hubs.base.relations_keeper.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.gift_system.hubs.base.relations_keeper.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.relations_keeper.SimpleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper._DEFAULT_SEND_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.gift_system.hubs.base.relations_keeper._ENDLESS_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.gift_system.hubs.base.relations_keeper.defaultdict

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

### gui.gift_system.hubs.base.relations_keeper.getCurrentTimestamp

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
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.ifMessagesAllowed

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "msgType", 
      "useQueue"
    ], 
    "code_flags": 3, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.relations_keeper.ifMessagesEnabled

- Kind: function
- Signature: (method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "method"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/wrappers.py", 
    "first_line": 21, 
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

- gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer._clearMessagesQueue (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer._processMessagesQueue (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer.addToQueue (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.BaseMessegesDelayer — INHERITS → gui.gift_system.hubs.subsystems.BaseHubSubsystem (Runtime class __bases__)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__clearAllRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__getTimestampInterval (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__isCurrentTimestamp (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__updateCurrentTimeInterval (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._GiftEventBaseKeeper__updateExpiredRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._processIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._processOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper._processWebState (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getClearingDelta (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getExpirationDelta (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getIncomeRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getOutcomeRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.getSendLimit (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.processIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.processOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.reset (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — INHERITS → gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper (Runtime class __bases__)
- gui.gift_system.hubs.base.relations_keeper.GiftEventBaseKeeper — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.gift_system.hubs.base.relations_keeper.GiftMessageType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.gift_system.hubs.base.relations_keeper.GifterResponseState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getClearingDelta (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getExpirationDelta (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getIncomeRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getOutcomeRelations (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.getSendLimit (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.processIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.processOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper.processWebState (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.IGiftEventKeeper — INHERITS → gui.gift_system.hubs.subsystems.BaseMessegesDelayer (Runtime class __bases__)
- gui.gift_system.hubs.base.relations_keeper.Notifiable — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.Notifiable.addNotificator (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.Notifiable — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.Notifiable.addNotificators (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.Notifiable — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.Notifiable.clearNotification (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.Notifiable — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.Notifiable.startNotification (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.Notifiable — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.Notifiable.stopNotification (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.base.relations_keeper.SimpleNotifier — DECLARES_METHOD → gui.gift_system.hubs.base.relations_keeper.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.gift_system.hubs.base.relations_keeper.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.gift_system.hubs.base.relations_keeper.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.gift_system.hubs.base.relations_keeper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:26Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 53 relationships.

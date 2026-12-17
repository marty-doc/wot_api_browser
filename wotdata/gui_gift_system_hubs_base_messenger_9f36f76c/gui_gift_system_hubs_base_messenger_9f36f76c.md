# gui.gift_system.hubs.base.messenger runtime API

- Module: gui.gift_system.hubs.base.messenger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:25Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.gift_system.hubs.base.messenger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BaseMessegesDelayer", 
    "GiftEventBaseMessenger", 
    "GiftMessageType", 
    "IGiftEventMessenger", 
    "ifMessagesAllowed", 
    "ifMessagesEnabled", 
    "typing"
  ]
}

### gui.gift_system.hubs.base.messenger.BaseMessegesDelayer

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

### gui.gift_system.hubs.base.messenger.BaseMessegesDelayer._clearMessagesQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.BaseMessegesDelayer", 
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

### gui.gift_system.hubs.base.messenger.BaseMessegesDelayer._processMessagesQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.BaseMessegesDelayer", 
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

### gui.gift_system.hubs.base.messenger.BaseMessegesDelayer.addToQueue

- Kind: method
- Signature: (self, msgType, msgData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.BaseMessegesDelayer", 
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

### gui.gift_system.hubs.base.messenger.BaseMessegesDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.BaseMessegesDelayer", 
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

### gui.gift_system.hubs.base.messenger.BaseMessegesDelayer.isMessagesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.BaseMessegesDelayer", 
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

### gui.gift_system.hubs.base.messenger.BaseMessegesDelayer.isMessagesSuspended

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.BaseMessegesDelayer", 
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

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_GiftEventBaseMessenger__isMessagesAllowed", 
    "_pushHistoryMessage", 
    "_pushIncomeMessage", 
    "_pushOutcomeMessage", 
    "isMessagesEnabled", 
    "isMessagesSuspended", 
    "pushHistoryMessage", 
    "pushIncomeMessage", 
    "pushOutcomeMessage", 
    "setMessagesAllowed", 
    "updateSettings"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.messenger.IGiftEventMessenger"
  ]
}

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger._pushHistoryMessage

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "history"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger._pushIncomeMessage

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger._pushOutcomeMessage

- Kind: method
- Signature: (self, outcomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outcomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.isMessagesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.isMessagesSuspended

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.pushHistoryMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger", 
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

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.pushIncomeMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger", 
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

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.pushOutcomeMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger", 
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

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.setMessagesAllowed

- Kind: method
- Signature: (self, isMessagesAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMessagesAllowed"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.updateSettings

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.messenger.GiftMessageType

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

### gui.gift_system.hubs.base.messenger.IGiftEventMessenger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isMessagesEnabled", 
    "isMessagesSuspended", 
    "pushHistoryMessage", 
    "pushIncomeMessage", 
    "pushOutcomeMessage", 
    "setMessagesAllowed"
  ], 
  "bases": [
    "gui.gift_system.hubs.subsystems.BaseMessegesDelayer"
  ]
}

### gui.gift_system.hubs.base.messenger.IGiftEventMessenger.isMessagesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.IGiftEventMessenger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.messenger.IGiftEventMessenger.isMessagesSuspended

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.IGiftEventMessenger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.gift_system.hubs.base.messenger.IGiftEventMessenger.pushHistoryMessage

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.IGiftEventMessenger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "history"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.messenger.IGiftEventMessenger.pushIncomeMessage

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.IGiftEventMessenger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.messenger.IGiftEventMessenger.pushOutcomeMessage

- Kind: method
- Signature: (self, outcomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.IGiftEventMessenger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outcomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.messenger.IGiftEventMessenger.setMessagesAllowed

- Kind: method
- Signature: (self, isMessagesAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.base.messenger.IGiftEventMessenger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMessagesAllowed"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/messenger.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.base.messenger.ifMessagesAllowed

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

### gui.gift_system.hubs.base.messenger.ifMessagesEnabled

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

- gui.gift_system.hubs.base.messenger.BaseMessegesDelayer — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.BaseMessegesDelayer._clearMessagesQueue (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.BaseMessegesDelayer — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.BaseMessegesDelayer._processMessagesQueue (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.BaseMessegesDelayer — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.BaseMessegesDelayer.addToQueue (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.BaseMessegesDelayer — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.BaseMessegesDelayer.destroy (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.BaseMessegesDelayer — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.BaseMessegesDelayer.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.BaseMessegesDelayer — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.BaseMessegesDelayer.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.BaseMessegesDelayer — INHERITS → gui.gift_system.hubs.subsystems.BaseHubSubsystem (Runtime class __bases__)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger._pushHistoryMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger._pushIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger._pushOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.pushHistoryMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.pushIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.pushOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.setMessagesAllowed (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger — INHERITS → gui.gift_system.hubs.base.messenger.IGiftEventMessenger (Runtime class __bases__)
- gui.gift_system.hubs.base.messenger.GiftMessageType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.gift_system.hubs.base.messenger.IGiftEventMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.IGiftEventMessenger.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.IGiftEventMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.IGiftEventMessenger.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.IGiftEventMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.IGiftEventMessenger.pushHistoryMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.IGiftEventMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.IGiftEventMessenger.pushIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.IGiftEventMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.IGiftEventMessenger.pushOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.IGiftEventMessenger — DECLARES_METHOD → gui.gift_system.hubs.base.messenger.IGiftEventMessenger.setMessagesAllowed (Runtime class dictionary)
- gui.gift_system.hubs.base.messenger.IGiftEventMessenger — INHERITS → gui.gift_system.hubs.subsystems.BaseMessegesDelayer (Runtime class __bases__)
- gui.gift_system.hubs.base.messenger — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:25Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 27 relationships.

# gui.gift_system.hubs.dev.messenger runtime API

- Module: gui.gift_system.hubs.dev.messenger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:27Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.gift_system.hubs.dev.messenger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "GiftEventBaseMessenger", 
    "GiftEventDevMessenger", 
    "IDevMessagesPusher", 
    "_logger", 
    "logging", 
    "text_styles", 
    "typing"
  ]
}

### gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger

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

### gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger._pushHistoryMessage

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger", 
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

### gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger._pushIncomeMessage

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger", 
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

### gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger._pushOutcomeMessage

- Kind: method
- Signature: (self, outcomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger", 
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

### gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger.isMessagesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger", 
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

### gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger.isMessagesSuspended

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger", 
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

### gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger.pushHistoryMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger", 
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

### gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger.pushIncomeMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger", 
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

### gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger.pushOutcomeMessage

- Kind: method
- Signature: (messenger, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger", 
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

### gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger.setMessagesAllowed

- Kind: method
- Signature: (self, isMessagesAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger", 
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

### gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger.updateSettings

- Kind: method
- Signature: (self, eventSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger", 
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

### gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_formatMessage", 
    "_pushHistoryMessage", 
    "_pushIncomeMessage", 
    "_pushOutcomeMessage"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger", 
    "gui.gift_system.hubs.dev.IDevMessagesPusher"
  ]
}

### gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger._formatMessage

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/dev/messenger.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger._pushHistoryMessage

- Kind: method
- Signature: (self, history)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "history"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/dev/messenger.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger._pushIncomeMessage

- Kind: method
- Signature: (self, incomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/dev/messenger.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger._pushOutcomeMessage

- Kind: method
- Signature: (self, outcomeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outcomeData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/dev/messenger.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.messenger.IDevMessagesPusher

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

### gui.gift_system.hubs.dev.messenger.IDevMessagesPusher._formatMessage

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.messenger.IDevMessagesPusher", 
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

### gui.gift_system.hubs.dev.messenger.IDevMessagesPusher._pushClientMessage

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.messenger.IDevMessagesPusher", 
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

### gui.gift_system.hubs.dev.messenger._logger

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

- gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger._pushHistoryMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger._pushIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger._pushOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger.isMessagesEnabled (Runtime class dictionary)
- gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger.isMessagesSuspended (Runtime class dictionary)
- gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger.pushHistoryMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger.pushIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger.pushOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger.setMessagesAllowed (Runtime class dictionary)
- gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger — DECLARES_METHOD → gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger.updateSettings (Runtime class dictionary)
- gui.gift_system.hubs.dev.messenger.GiftEventBaseMessenger — INHERITS → gui.gift_system.hubs.base.messenger.IGiftEventMessenger (Runtime class __bases__)
- gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger — DECLARES_METHOD → gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger — DECLARES_METHOD → gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger._pushHistoryMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger — DECLARES_METHOD → gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger._pushIncomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger — DECLARES_METHOD → gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger._pushOutcomeMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger — INHERITS → gui.gift_system.hubs.base.messenger.GiftEventBaseMessenger (Runtime class __bases__)
- gui.gift_system.hubs.dev.messenger.GiftEventDevMessenger — INHERITS → gui.gift_system.hubs.dev.IDevMessagesPusher (Runtime class __bases__)
- gui.gift_system.hubs.dev.messenger.IDevMessagesPusher — DECLARES_METHOD → gui.gift_system.hubs.dev.messenger.IDevMessagesPusher._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.messenger.IDevMessagesPusher — DECLARES_METHOD → gui.gift_system.hubs.dev.messenger.IDevMessagesPusher._pushClientMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.messenger.IDevMessagesPusher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.dev.messenger — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.gift_system.hubs.dev.messenger — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.gift_system.hubs.dev.messenger — IMPORTS → logging (Runtime module namespace reference)
- gui.gift_system.hubs.dev.messenger — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:27Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 24 relationships.

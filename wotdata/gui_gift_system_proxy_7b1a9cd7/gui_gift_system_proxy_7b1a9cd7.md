# gui.gift_system.proxy runtime API

- Module: gui.gift_system.proxy
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:29Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.gift_system.proxy

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "GiftEventID", 
    "GiftSystemMessagesProxy", 
    "IGiftSystemController", 
    "IncomeSysMessage", 
    "ServiceChannelFormatter", 
    "_logger", 
    "dependency", 
    "logging", 
    "makeTupleByDict"
  ]
}

### gui.gift_system.proxy.GiftEventID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "DEV_TEST", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.gift_system.proxy.GiftSystemMessagesProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_GiftSystemMessagesProxy__giftSystemCtrl", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### gui.gift_system.proxy.GiftSystemMessagesProxy.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.proxy.GiftSystemMessagesProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/proxy.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.gift_system.proxy.IGiftSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getEventHub", 
    "getSettings", 
    "onEventHubsCreated", 
    "onEventHubsDestroyed", 
    "requestWebState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.gift_system.proxy.IGiftSystemController.getEventHub

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.proxy.IGiftSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.proxy.IGiftSystemController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.proxy.IGiftSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.proxy.IGiftSystemController.requestWebState

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.proxy.IGiftSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.proxy.IncomeSysMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

IncomeSysMessage(eventID, senderID, giftItemID, meta, executionTime)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "eventID", 
    "executionTime", 
    "giftItemID", 
    "meta", 
    "senderID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.gift_system.proxy.IncomeSysMessage._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.proxy.IncomeSysMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.proxy.IncomeSysMessage._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new IncomeSysMessage object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.gift_system.proxy.IncomeSysMessage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.proxy.IncomeSysMessage._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new IncomeSysMessage object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.gift_system.proxy.IncomeSysMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.gift_system.proxy.IncomeSysMessage.eventID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.proxy.IncomeSysMessage"
}

### gui.gift_system.proxy.IncomeSysMessage.executionTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.proxy.IncomeSysMessage"
}

### gui.gift_system.proxy.IncomeSysMessage.giftItemID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.proxy.IncomeSysMessage"
}

### gui.gift_system.proxy.IncomeSysMessage.meta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.proxy.IncomeSysMessage"
}

### gui.gift_system.proxy.IncomeSysMessage.senderID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.gift_system.proxy.IncomeSysMessage"
}

### gui.gift_system.proxy.ServiceChannelFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.gift_system.proxy.ServiceChannelFormatter._getGuiSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.proxy.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "data", 
      "key", 
      "priorityLevel", 
      "messageType", 
      "messageSubtype", 
      "decorator"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.proxy.ServiceChannelFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.proxy.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.proxy.ServiceChannelFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.proxy.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.gift_system.proxy.ServiceChannelFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.proxy.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.proxy.ServiceChannelFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.proxy.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.proxy._logger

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

### gui.gift_system.proxy.makeTupleByDict

- Kind: function
- Signature: (ntClass, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ntClass", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 33, 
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

- gui.gift_system.proxy.GiftEventID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.gift_system.proxy.GiftSystemMessagesProxy — DECLARES_METHOD → gui.gift_system.proxy.GiftSystemMessagesProxy.format (Runtime class dictionary)
- gui.gift_system.proxy.GiftSystemMessagesProxy — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- gui.gift_system.proxy.IGiftSystemController — DECLARES_METHOD → gui.gift_system.proxy.IGiftSystemController.getEventHub (Runtime class dictionary)
- gui.gift_system.proxy.IGiftSystemController — DECLARES_METHOD → gui.gift_system.proxy.IGiftSystemController.getSettings (Runtime class dictionary)
- gui.gift_system.proxy.IGiftSystemController — DECLARES_METHOD → gui.gift_system.proxy.IGiftSystemController.requestWebState (Runtime class dictionary)
- gui.gift_system.proxy.IGiftSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.gift_system.proxy.IncomeSysMessage — DECLARES_METHOD → gui.gift_system.proxy.IncomeSysMessage._asdict (Runtime class dictionary)
- gui.gift_system.proxy.IncomeSysMessage — DECLARES_METHOD → gui.gift_system.proxy.IncomeSysMessage._make (Runtime class dictionary)
- gui.gift_system.proxy.IncomeSysMessage — DECLARES_METHOD → gui.gift_system.proxy.IncomeSysMessage._replace (Runtime class dictionary)
- gui.gift_system.proxy.IncomeSysMessage — DECLARES_PROPERTY → gui.gift_system.proxy.IncomeSysMessage.eventID (Runtime property descriptor)
- gui.gift_system.proxy.IncomeSysMessage — DECLARES_PROPERTY → gui.gift_system.proxy.IncomeSysMessage.executionTime (Runtime property descriptor)
- gui.gift_system.proxy.IncomeSysMessage — DECLARES_PROPERTY → gui.gift_system.proxy.IncomeSysMessage.giftItemID (Runtime property descriptor)
- gui.gift_system.proxy.IncomeSysMessage — DECLARES_PROPERTY → gui.gift_system.proxy.IncomeSysMessage.meta (Runtime property descriptor)
- gui.gift_system.proxy.IncomeSysMessage — DECLARES_PROPERTY → gui.gift_system.proxy.IncomeSysMessage.senderID (Runtime property descriptor)
- gui.gift_system.proxy.IncomeSysMessage — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.gift_system.proxy.ServiceChannelFormatter — DECLARES_METHOD → gui.gift_system.proxy.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- gui.gift_system.proxy.ServiceChannelFormatter — DECLARES_METHOD → gui.gift_system.proxy.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- gui.gift_system.proxy.ServiceChannelFormatter — DECLARES_METHOD → gui.gift_system.proxy.ServiceChannelFormatter.format (Runtime class dictionary)
- gui.gift_system.proxy.ServiceChannelFormatter — DECLARES_METHOD → gui.gift_system.proxy.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- gui.gift_system.proxy.ServiceChannelFormatter — DECLARES_METHOD → gui.gift_system.proxy.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- gui.gift_system.proxy.ServiceChannelFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.gift_system.proxy — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.gift_system.proxy — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.gift_system.proxy — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:29Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 25 relationships.

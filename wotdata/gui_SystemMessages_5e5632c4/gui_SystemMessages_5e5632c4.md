# gui.SystemMessages runtime API

- Module: gui.SystemMessages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:16Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### gui.SystemMessages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CURRENCY_TO_SM_TYPE", 
    "CURRENCY_TO_SM_TYPE_DISMANTLING", 
    "Currency", 
    "Enumeration", 
    "ISystemMessages", 
    "ResultMsg", 
    "SM_TYPE", 
    "_getSystemMessages", 
    "absolute_import", 
    "dependency", 
    "namedtuple", 
    "pushI18nMessage", 
    "pushMessage", 
    "pushMessagesFromResult"
  ]
}

### gui.SystemMessages.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.SystemMessages.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.SystemMessages.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.SystemMessages.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.SystemMessages.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.SystemMessages.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.SystemMessages.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.SystemMessages.Enumeration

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

### gui.SystemMessages.Enumeration._Enumeration__appendEnumItem

- Kind: method
- Signature: (self, idx, enumItem, instance, uniqueNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.SystemMessages.Enumeration", 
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

### gui.SystemMessages.Enumeration._Enumeration__appendEnumItems

- Kind: method
- Signature: (self, enumList, instance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.SystemMessages.Enumeration", 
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

### gui.SystemMessages.Enumeration.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.SystemMessages.Enumeration", 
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

### gui.SystemMessages.Enumeration.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.SystemMessages.Enumeration", 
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

### gui.SystemMessages.Enumeration.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.SystemMessages.Enumeration", 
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

### gui.SystemMessages.Enumeration.lookup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.SystemMessages.Enumeration", 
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

### gui.SystemMessages.Enumeration.of

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.SystemMessages.Enumeration", 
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

### gui.SystemMessages.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.SystemMessages.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.SystemMessages.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.SystemMessages.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.SystemMessages.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.SystemMessages.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.SystemMessages.ISystemMessages"
}

### gui.SystemMessages.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.SystemMessages.ISystemMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.SystemMessages.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.SystemMessages.ISystemMessages", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "text", 
      "type", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.SystemMessages.ResultMsg

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ResultMsg(success, userMsg, sysMsgType, msgPriority, msgData, auxData)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "auxData", 
    "msgData", 
    "msgPriority", 
    "success", 
    "sysMsgType", 
    "userMsg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.SystemMessages.ResultMsg._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.SystemMessages.ResultMsg", 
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

### gui.SystemMessages.ResultMsg._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ResultMsg object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.SystemMessages.ResultMsg", 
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

### gui.SystemMessages.ResultMsg._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ResultMsg object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.SystemMessages.ResultMsg", 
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

### gui.SystemMessages.ResultMsg.auxData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.SystemMessages.ResultMsg"
}

### gui.SystemMessages.ResultMsg.msgData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.SystemMessages.ResultMsg"
}

### gui.SystemMessages.ResultMsg.msgPriority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.SystemMessages.ResultMsg"
}

### gui.SystemMessages.ResultMsg.success

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.SystemMessages.ResultMsg"
}

### gui.SystemMessages.ResultMsg.sysMsgType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.SystemMessages.ResultMsg"
}

### gui.SystemMessages.ResultMsg.userMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.SystemMessages.ResultMsg"
}

### gui.SystemMessages._getSystemMessages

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
    "filename": "scripts/client/gui/SystemMessages.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.SystemMessages.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.SystemMessages.pushI18nMessage

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/SystemMessages.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.SystemMessages.pushMessage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "text", 
      "type", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:enumerations.EnumItem>", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/SystemMessages.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.SystemMessages.pushMessagesFromResult

- Kind: function
- Signature: (resultMsg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "resultMsg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/SystemMessages.py", 
    "first_line": 152, 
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

- gui.SystemMessages.Currency — DECLARES_METHOD → gui.SystemMessages.Currency.convertExternal (Runtime class dictionary)
- gui.SystemMessages.Currency — DECLARES_METHOD → gui.SystemMessages.Currency.currencyExternalName (Runtime class dictionary)
- gui.SystemMessages.Currency — DECLARES_METHOD → gui.SystemMessages.Currency.currencyInternalName (Runtime class dictionary)
- gui.SystemMessages.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.SystemMessages.Enumeration — DECLARES_METHOD → gui.SystemMessages.Enumeration._Enumeration__appendEnumItem (Runtime class dictionary)
- gui.SystemMessages.Enumeration — DECLARES_METHOD → gui.SystemMessages.Enumeration._Enumeration__appendEnumItems (Runtime class dictionary)
- gui.SystemMessages.Enumeration — DECLARES_METHOD → gui.SystemMessages.Enumeration.all (Runtime class dictionary)
- gui.SystemMessages.Enumeration — DECLARES_METHOD → gui.SystemMessages.Enumeration.inject (Runtime class dictionary)
- gui.SystemMessages.Enumeration — DECLARES_METHOD → gui.SystemMessages.Enumeration.keys (Runtime class dictionary)
- gui.SystemMessages.Enumeration — DECLARES_METHOD → gui.SystemMessages.Enumeration.lookup (Runtime class dictionary)
- gui.SystemMessages.Enumeration — DECLARES_METHOD → gui.SystemMessages.Enumeration.of (Runtime class dictionary)
- gui.SystemMessages.Enumeration — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.SystemMessages.ISystemMessages — DECLARES_METHOD → gui.SystemMessages.ISystemMessages.destroy (Runtime class dictionary)
- gui.SystemMessages.ISystemMessages — DECLARES_METHOD → gui.SystemMessages.ISystemMessages.init (Runtime class dictionary)
- gui.SystemMessages.ISystemMessages — DECLARES_METHOD → gui.SystemMessages.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.SystemMessages.ISystemMessages — DECLARES_METHOD → gui.SystemMessages.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.SystemMessages.ISystemMessages — DECLARES_PROPERTY → gui.SystemMessages.ISystemMessages.proto (Runtime property descriptor)
- gui.SystemMessages.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.SystemMessages.ResultMsg — DECLARES_METHOD → gui.SystemMessages.ResultMsg._asdict (Runtime class dictionary)
- gui.SystemMessages.ResultMsg — DECLARES_METHOD → gui.SystemMessages.ResultMsg._make (Runtime class dictionary)
- gui.SystemMessages.ResultMsg — DECLARES_METHOD → gui.SystemMessages.ResultMsg._replace (Runtime class dictionary)
- gui.SystemMessages.ResultMsg — DECLARES_PROPERTY → gui.SystemMessages.ResultMsg.auxData (Runtime property descriptor)
- gui.SystemMessages.ResultMsg — DECLARES_PROPERTY → gui.SystemMessages.ResultMsg.msgData (Runtime property descriptor)
- gui.SystemMessages.ResultMsg — DECLARES_PROPERTY → gui.SystemMessages.ResultMsg.msgPriority (Runtime property descriptor)
- gui.SystemMessages.ResultMsg — DECLARES_PROPERTY → gui.SystemMessages.ResultMsg.success (Runtime property descriptor)
- gui.SystemMessages.ResultMsg — DECLARES_PROPERTY → gui.SystemMessages.ResultMsg.sysMsgType (Runtime property descriptor)
- gui.SystemMessages.ResultMsg — DECLARES_PROPERTY → gui.SystemMessages.ResultMsg.userMsg (Runtime property descriptor)
- gui.SystemMessages.ResultMsg — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.SystemMessages — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:16Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 29 relationships.

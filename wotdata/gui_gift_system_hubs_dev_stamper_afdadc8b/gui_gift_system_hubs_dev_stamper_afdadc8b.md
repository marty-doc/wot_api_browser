# gui.gift_system.hubs.dev.stamper runtime API

- Module: gui.gift_system.hubs.dev.stamper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:28Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### gui.gift_system.hubs.dev.stamper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEV_STAMP_CODE", 
    "GiftEventBaseStamper", 
    "GiftEventDevStamper", 
    "_logger", 
    "logging"
  ]
}

### gui.gift_system.hubs.dev.stamper.DEV_STAMP_CODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_GiftEventBaseStamper__initBalanceWatchers", 
    "_GiftEventBaseStamper__isBalanceAvailable", 
    "_GiftEventBaseStamper__itemsCache", 
    "_GiftEventBaseStamper__notifyGiftEventHub", 
    "_GiftEventBaseStamper__onItemsSyncCompleted", 
    "_GiftEventBaseStamper__updateBalanceAvailability", 
    "_GiftEventBaseStamper__updateBalanceContent", 
    "_GiftEventBaseStamper__updateCallback", 
    "_GiftEventBaseStamper__wasBalanceAvailable", 
    "_STAMPS", 
    "_isNotificationsEnabled", 
    "destroy", 
    "getStampCount", 
    "isBalanceAvailable", 
    "wasBalanceAvailable"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.stamper.IGiftEventStamper"
  ]
}

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__initBalanceWatchers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__notifyGiftEventHub

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__onItemsSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceAvailability

- Kind: method
- Signature: (self, isAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAvailable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceContent

- Kind: method
- Signature: (self, entitlementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entitlementsData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._isNotificationsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper.getStampCount

- Kind: method
- Signature: (self, stampName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stampName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper.isBalanceAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper.wasBalanceAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/gift_system/hubs/base/stamper.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.gift_system.hubs.dev.stamper.GiftEventDevStamper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_STAMPS"
  ], 
  "bases": [
    "gui.gift_system.hubs.base.stamper.GiftEventBaseStamper"
  ]
}

### gui.gift_system.hubs.dev.stamper._logger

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

- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__initBalanceWatchers (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__notifyGiftEventHub (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__onItemsSyncCompleted (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceAvailability (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._GiftEventBaseStamper__updateBalanceContent (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper._isNotificationsEnabled (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper.destroy (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper.getStampCount (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper.isBalanceAvailable (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper — DECLARES_METHOD → gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper.wasBalanceAvailable (Runtime class dictionary)
- gui.gift_system.hubs.dev.stamper.GiftEventBaseStamper — INHERITS → gui.gift_system.hubs.base.stamper.IGiftEventStamper (Runtime class __bases__)
- gui.gift_system.hubs.dev.stamper.GiftEventDevStamper — INHERITS → gui.gift_system.hubs.base.stamper.GiftEventBaseStamper (Runtime class __bases__)
- gui.gift_system.hubs.dev.stamper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.gift_system.hubs.dev.stamper — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:28Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 14 relationships.

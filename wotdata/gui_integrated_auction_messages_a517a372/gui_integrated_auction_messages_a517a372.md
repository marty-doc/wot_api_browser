# gui.integrated_auction.messages runtime API

- Module: gui.integrated_auction.messages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:18Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.integrated_auction.messages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ISystemMessages", 
    "R", 
    "SM_TYPE", 
    "backport", 
    "dependency", 
    "pushBelowCompetitiveRateMessage", 
    "pushRateErrorMessage"
  ]
}

### gui.integrated_auction.messages.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.integrated_auction.messages.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.messages.ISystemMessages"
}

### gui.integrated_auction.messages.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.messages.ISystemMessages"
}

### gui.integrated_auction.messages.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.messages.ISystemMessages"
}

### gui.integrated_auction.messages.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.messages.ISystemMessages"
}

### gui.integrated_auction.messages.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.integrated_auction.messages.ISystemMessages"
}

### gui.integrated_auction.messages.pushBelowCompetitiveRateMessage

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.integrated_auction.messages.pushRateErrorMessage

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.integrated_auction.messages.ISystemMessages — DECLARES_METHOD → gui.integrated_auction.messages.ISystemMessages.destroy (Runtime class dictionary)
- gui.integrated_auction.messages.ISystemMessages — DECLARES_METHOD → gui.integrated_auction.messages.ISystemMessages.init (Runtime class dictionary)
- gui.integrated_auction.messages.ISystemMessages — DECLARES_METHOD → gui.integrated_auction.messages.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.integrated_auction.messages.ISystemMessages — DECLARES_METHOD → gui.integrated_auction.messages.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.integrated_auction.messages.ISystemMessages — DECLARES_PROPERTY → gui.integrated_auction.messages.ISystemMessages.proto (Runtime property descriptor)
- gui.integrated_auction.messages.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.integrated_auction.messages — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.integrated_auction.messages — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:18Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.

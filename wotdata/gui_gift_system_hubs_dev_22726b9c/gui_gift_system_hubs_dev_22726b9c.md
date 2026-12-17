# gui.gift_system.hubs.dev runtime API

- Module: gui.gift_system.hubs.dev
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:27Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.gift_system.hubs.dev

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "IDevMessagesPusher", 
    "SystemMessages", 
    "gifter", 
    "hub_core", 
    "messenger", 
    "relations_keeper", 
    "stamper", 
    "text_styles"
  ]
}

### gui.gift_system.hubs.dev.IDevMessagesPusher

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

### gui.gift_system.hubs.dev.IDevMessagesPusher._formatMessage

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.IDevMessagesPusher", 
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

### gui.gift_system.hubs.dev.IDevMessagesPusher._pushClientMessage

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.gift_system.hubs.dev.IDevMessagesPusher", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.gift_system.hubs.dev.IDevMessagesPusher — DECLARES_METHOD → gui.gift_system.hubs.dev.IDevMessagesPusher._formatMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.IDevMessagesPusher — DECLARES_METHOD → gui.gift_system.hubs.dev.IDevMessagesPusher._pushClientMessage (Runtime class dictionary)
- gui.gift_system.hubs.dev.IDevMessagesPusher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.gift_system.hubs.dev — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.gift_system.hubs.dev — IMPORTS → gui.gift_system.hubs.dev.gifter (Runtime module namespace reference)
- gui.gift_system.hubs.dev — IMPORTS → gui.gift_system.hubs.dev.hub_core (Runtime module namespace reference)
- gui.gift_system.hubs.dev — IMPORTS → gui.gift_system.hubs.dev.messenger (Runtime module namespace reference)
- gui.gift_system.hubs.dev — IMPORTS → gui.gift_system.hubs.dev.relations_keeper (Runtime module namespace reference)
- gui.gift_system.hubs.dev — IMPORTS → gui.gift_system.hubs.dev.stamper (Runtime module namespace reference)
- gui.gift_system.hubs.dev — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:27Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 10 relationships.

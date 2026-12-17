# gui.wgnc.events runtime API

- Module: gui.wgnc.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:43Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.wgnc.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Event", 
    "_WGNCEvents", 
    "g_wgncEvents"
  ]
}

### gui.wgnc.events._WGNCEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_WGNCEvents__eManager", 
    "clear", 
    "onItemActionFired", 
    "onItemShowByAction", 
    "onItemShowByDefault", 
    "onItemUpdatedByAction", 
    "onProxyDataItemShowByDefault"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.events._WGNCEvents.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.events._WGNCEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/events.py", 
    "first_line": 40, 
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

- gui.wgnc.events._WGNCEvents — DECLARES_METHOD → gui.wgnc.events._WGNCEvents.clear (Runtime class dictionary)
- gui.wgnc.events._WGNCEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.events — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:43Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.

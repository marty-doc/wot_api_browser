# resource_well.gui.shared.events runtime API

- Module: resource_well.gui.shared.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:44Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### resource_well.gui.shared.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "HasCtxEvent", 
    "ResourceWellLoadingViewEvent", 
    "absolute_import"
  ]
}

### resource_well.gui.shared.events.HasCtxEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### resource_well.gui.shared.events.ResourceWellLoadingViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DESTROY", 
    "LOAD"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- resource_well.gui.shared.events.HasCtxEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- resource_well.gui.shared.events.ResourceWellLoadingViewEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:44Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.

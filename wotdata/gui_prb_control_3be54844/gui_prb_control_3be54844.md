# gui.prb_control runtime API

- Module: gui.prb_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:41Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.prb_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ctrl_events", 
    "dispatcher", 
    "entities", 
    "events_dispatcher", 
    "factories", 
    "formatters", 
    "invites", 
    "items", 
    "prbAutoInvitesProperty", 
    "prbDispatcherProperty", 
    "prbEntityProperty", 
    "prbInvitesProperty", 
    "prbPeripheriesHandlerProperty", 
    "prb_getters", 
    "prb_helpers", 
    "prb_utils", 
    "settings", 
    "storages", 
    "typing"
  ]
}

### gui.prb_control.prbAutoInvitesProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.prb_control.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.prb_control.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.prb_control.prbInvitesProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.prb_control.prbPeripheriesHandlerProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.prbAutoInvitesProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.prb_control.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.prb_control.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.prb_control.prbInvitesProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.prb_control.prbPeripheriesHandlerProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.prb_control — IMPORTS → gui.prb_control.ctrl_events (Runtime module namespace reference)
- gui.prb_control — IMPORTS → gui.prb_control.dispatcher (Runtime module namespace reference)
- gui.prb_control — IMPORTS → gui.prb_control.entities (Runtime module namespace reference)
- gui.prb_control — IMPORTS → gui.prb_control.events_dispatcher (Runtime module namespace reference)
- gui.prb_control — IMPORTS → gui.prb_control.factories (Runtime module namespace reference)
- gui.prb_control — IMPORTS → gui.prb_control.formatters (Runtime module namespace reference)
- gui.prb_control — IMPORTS → gui.prb_control.invites (Runtime module namespace reference)
- gui.prb_control — IMPORTS → gui.prb_control.items (Runtime module namespace reference)
- gui.prb_control — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control — IMPORTS → gui.prb_control.prb_helpers (Runtime module namespace reference)
- gui.prb_control — IMPORTS → gui.prb_control.prb_utils (Runtime module namespace reference)
- gui.prb_control — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)
- gui.prb_control — IMPORTS → gui.prb_control.storages (Runtime module namespace reference)
- gui.prb_control — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:41Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 19 relationships.

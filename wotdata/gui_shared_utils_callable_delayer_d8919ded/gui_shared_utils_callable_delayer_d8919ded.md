# gui.shared.utils.callable_delayer runtime API

- Module: gui.shared.utils.callable_delayer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:40Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.shared.utils.callable_delayer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CallableDelayer", 
    "Event", 
    "WeakMethodProxy", 
    "absolute_import", 
    "delayUntilParentWindowReady", 
    "typing", 
    "weakref"
  ]
}

### gui.shared.utils.callable_delayer.CallableDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_CallableDelayer__removeWrapper", 
    "_CleanupWrapper", 
    "clear", 
    "delayUntilEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.callable_delayer.CallableDelayer._CallableDelayer__removeWrapper

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.callable_delayer.CallableDelayer"
}

### gui.shared.utils.callable_delayer.CallableDelayer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.callable_delayer.CallableDelayer"
}

### gui.shared.utils.callable_delayer.CallableDelayer.delayUntilEvent

- Kind: method
- Signature: (self, event, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.callable_delayer.CallableDelayer"
}

### gui.shared.utils.callable_delayer.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.shared.utils.callable_delayer.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.callable_delayer.Event"
}

### gui.shared.utils.callable_delayer.WeakMethodProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.callable_delayer.delayUntilParentWindowReady

- Kind: function
- Signature: (delayer, view, fn)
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

- gui.shared.utils.callable_delayer.CallableDelayer — DECLARES_METHOD → gui.shared.utils.callable_delayer.CallableDelayer._CallableDelayer__removeWrapper (Runtime class dictionary)
- gui.shared.utils.callable_delayer.CallableDelayer — DECLARES_METHOD → gui.shared.utils.callable_delayer.CallableDelayer.clear (Runtime class dictionary)
- gui.shared.utils.callable_delayer.CallableDelayer — DECLARES_METHOD → gui.shared.utils.callable_delayer.CallableDelayer.delayUntilEvent (Runtime class dictionary)
- gui.shared.utils.callable_delayer.CallableDelayer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.callable_delayer.Event — DECLARES_METHOD → gui.shared.utils.callable_delayer.Event.clear (Runtime class dictionary)
- gui.shared.utils.callable_delayer.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.shared.utils.callable_delayer.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.callable_delayer — IMPORTS → typing (Runtime module namespace reference)
- gui.shared.utils.callable_delayer — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:40Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 9 relationships.

# fun_random.gui.shared runtime API

- Module: fun_random.gui.shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:14Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### fun_random.gui.shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "EventBus", 
    "absolute_import", 
    "event_dispatcher", 
    "events", 
    "fun_system_factory", 
    "g_funEventBus", 
    "gui_items"
  ]
}

### fun_random.gui.shared.EventBus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_EventBus__handlers", 
    "_EventBus__restrictions", 
    "_EventBus__verify", 
    "_EventBus__verifyAsyncProcess", 
    "addListener", 
    "addRestriction", 
    "clear", 
    "handleEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.shared.EventBus._EventBus__verify

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.EventBus"
}

### fun_random.gui.shared.EventBus._EventBus__verifyAsyncProcess

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.EventBus"
}

### fun_random.gui.shared.EventBus.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.EventBus"
}

### fun_random.gui.shared.EventBus.addRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.EventBus"
}

### fun_random.gui.shared.EventBus.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.EventBus"
}

### fun_random.gui.shared.EventBus.handleEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.EventBus"
}

### fun_random.gui.shared.EventBus.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.EventBus"
}

### fun_random.gui.shared.EventBus.removeRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.shared.EventBus"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.shared.EventBus — DECLARES_METHOD → fun_random.gui.shared.EventBus._EventBus__verify (Runtime class dictionary)
- fun_random.gui.shared.EventBus — DECLARES_METHOD → fun_random.gui.shared.EventBus._EventBus__verifyAsyncProcess (Runtime class dictionary)
- fun_random.gui.shared.EventBus — DECLARES_METHOD → fun_random.gui.shared.EventBus.addListener (Runtime class dictionary)
- fun_random.gui.shared.EventBus — DECLARES_METHOD → fun_random.gui.shared.EventBus.addRestriction (Runtime class dictionary)
- fun_random.gui.shared.EventBus — DECLARES_METHOD → fun_random.gui.shared.EventBus.clear (Runtime class dictionary)
- fun_random.gui.shared.EventBus — DECLARES_METHOD → fun_random.gui.shared.EventBus.handleEvent (Runtime class dictionary)
- fun_random.gui.shared.EventBus — DECLARES_METHOD → fun_random.gui.shared.EventBus.removeListener (Runtime class dictionary)
- fun_random.gui.shared.EventBus — DECLARES_METHOD → fun_random.gui.shared.EventBus.removeRestriction (Runtime class dictionary)
- fun_random.gui.shared.EventBus — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.shared — IMPORTS → fun_random.gui.shared.event_dispatcher (Runtime module namespace reference)
- fun_random.gui.shared — IMPORTS → fun_random.gui.shared.events (Runtime module namespace reference)
- fun_random.gui.shared — IMPORTS → fun_random.gui.shared.fun_system_factory (Runtime module namespace reference)
- fun_random.gui.shared — IMPORTS → fun_random.gui.shared.gui_items (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:32Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 13 relationships.

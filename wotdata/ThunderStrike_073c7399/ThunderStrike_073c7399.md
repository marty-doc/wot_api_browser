# ThunderStrike runtime API

- Module: ThunderStrike
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:54Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### ThunderStrike

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "Event", 
    "LOG_DEBUG_DEV", 
    "ThunderStrike", 
    "absolute_import"
  ]
}

### ThunderStrike.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### ThunderStrike.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ThunderStrike.CallbackDelayer"
}

### ThunderStrike.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ThunderStrike.CallbackDelayer"
}

### ThunderStrike.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ThunderStrike.CallbackDelayer"
}

### ThunderStrike.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ThunderStrike.CallbackDelayer"
}

### ThunderStrike.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ThunderStrike.CallbackDelayer"
}

### ThunderStrike.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ThunderStrike.CallbackDelayer"
}

### ThunderStrike.Event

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

### ThunderStrike.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ThunderStrike.Event"
}

### ThunderStrike.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ThunderStrike.ThunderStrike

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "hitThunderStrike"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### ThunderStrike.ThunderStrike.hitThunderStrike

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ThunderStrike.ThunderStrike"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ThunderStrike.CallbackDelayer — DECLARES_METHOD → ThunderStrike.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- ThunderStrike.CallbackDelayer — DECLARES_METHOD → ThunderStrike.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- ThunderStrike.CallbackDelayer — DECLARES_METHOD → ThunderStrike.CallbackDelayer.delayCallback (Runtime class dictionary)
- ThunderStrike.CallbackDelayer — DECLARES_METHOD → ThunderStrike.CallbackDelayer.destroy (Runtime class dictionary)
- ThunderStrike.CallbackDelayer — DECLARES_METHOD → ThunderStrike.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- ThunderStrike.CallbackDelayer — DECLARES_METHOD → ThunderStrike.CallbackDelayer.stopCallback (Runtime class dictionary)
- ThunderStrike.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- ThunderStrike.Event — DECLARES_METHOD → ThunderStrike.Event.clear (Runtime class dictionary)
- ThunderStrike.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- ThunderStrike.ThunderStrike — DECLARES_METHOD → ThunderStrike.ThunderStrike.hitThunderStrike (Runtime class dictionary)
- ThunderStrike.ThunderStrike — INHERITS → BigWorld.Entity (Runtime class __bases__)
- ThunderStrike.ThunderStrike — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- ThunderStrike — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:54Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 13 relationships.

# vehicle_systems.stricted_loading runtime API

- Module: vehicle_systems.stricted_loading
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:28Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### vehicle_systems.stricted_loading

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "IS_EDITOR", 
    "_HIGH_PRIORITY", 
    "_LOG_LEAKS", 
    "_LOG_MSG", 
    "_MAX_PRIORITY", 
    "_restrictedLoadCall", 
    "_weakCall", 
    "_weakMethodCall", 
    "absolute_import", 
    "debug_utils", 
    "functools", 
    "inspect", 
    "loadingPriority", 
    "makeCallbackWeak", 
    "restrictBySpace", 
    "restrictBySpaceAndNode", 
    "weakref"
  ]
}

### vehicle_systems.stricted_loading.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_systems.stricted_loading._HIGH_PRIORITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_systems.stricted_loading._LOG_LEAKS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_systems.stricted_loading._LOG_MSG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### vehicle_systems.stricted_loading._MAX_PRIORITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_systems.stricted_loading._restrictedLoadCall

- Kind: function
- Signature: (spaceID, node, callback, resource, args, kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.stricted_loading._weakCall

- Kind: function
- Signature: (callbackWeak, predefArgs, predefKwargs, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.stricted_loading._weakMethodCall

- Kind: function
- Signature: (selfWeak, methodWeak, predefArgs, predefKwargs, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.stricted_loading.loadingPriority

- Kind: function
- Signature: (vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.stricted_loading.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.stricted_loading.restrictBySpace

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.stricted_loading.restrictBySpaceAndNode

- Kind: function
- Signature: (node, callback, *args, **kwargs)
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

- vehicle_systems.stricted_loading — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_systems.stricted_loading — IMPORTS → debug_utils (Runtime module namespace reference)
- vehicle_systems.stricted_loading — IMPORTS → functools (Runtime module namespace reference)
- vehicle_systems.stricted_loading — IMPORTS → inspect (Runtime module namespace reference)
- vehicle_systems.stricted_loading — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:28Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 5 relationships.

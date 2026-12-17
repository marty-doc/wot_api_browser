# _collections runtime API

- Module: _collections
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:46Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### _collections

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

High performance data structures.
- deque:        ordered collection accessible from endpoints only
- defaultdict:  dict subclass with a default value factory


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "defaultdict", 
    "deque"
  ]
}

### _collections.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### _collections.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- _collections.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- _collections.deque — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:46Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.

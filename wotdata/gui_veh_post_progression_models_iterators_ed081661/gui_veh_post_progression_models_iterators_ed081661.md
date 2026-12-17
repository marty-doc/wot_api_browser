# gui.veh_post_progression.models.iterators runtime API

- Module: gui.veh_post_progression.models.iterators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:37Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.veh_post_progression.models.iterators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "OrderedStepsIterator", 
    "UnorederdStepsIterator", 
    "deque", 
    "typing"
  ]
}

### gui.veh_post_progression.models.iterators.OrderedStepsIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_OrderedStepsIterator__fifo", 
    "_OrderedStepsIterator__visited", 
    "_getOrderedUnlocks", 
    "next"
  ], 
  "bases": [
    "gui.veh_post_progression.models.iterators.UnorederdStepsIterator"
  ]
}

### gui.veh_post_progression.models.iterators.OrderedStepsIterator._getOrderedUnlocks

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.iterators.OrderedStepsIterator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlocks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/iterators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.iterators.OrderedStepsIterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.iterators.OrderedStepsIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/iterators.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.iterators.UnorederdStepsIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_postProgression", 
    "_tree"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_post_progression.models.iterators.deque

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

- gui.veh_post_progression.models.iterators.OrderedStepsIterator — DECLARES_METHOD → gui.veh_post_progression.models.iterators.OrderedStepsIterator._getOrderedUnlocks (Runtime class dictionary)
- gui.veh_post_progression.models.iterators.OrderedStepsIterator — DECLARES_METHOD → gui.veh_post_progression.models.iterators.OrderedStepsIterator.next (Runtime class dictionary)
- gui.veh_post_progression.models.iterators.OrderedStepsIterator — INHERITS → gui.veh_post_progression.models.iterators.UnorederdStepsIterator (Runtime class __bases__)
- gui.veh_post_progression.models.iterators.UnorederdStepsIterator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.iterators.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.iterators — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:37Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.

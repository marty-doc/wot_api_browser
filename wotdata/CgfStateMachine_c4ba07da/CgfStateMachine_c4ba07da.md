# CgfStateMachine runtime API

- Module: CgfStateMachine
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:31Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### CgfStateMachine

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "StateEvent", 
    "StateEventCollection", 
    "StateMachineComponent", 
    "StateMachineEvent", 
    "StateMachineEvents", 
    "StateMachineSystem"
  ]
}

### CgfStateMachine.StateEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "activeStateIndex", 
    "enteredState", 
    "gameObject", 
    "stateName"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CgfStateMachine.StateEvent.activeStateIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CgfStateMachine.StateEvent"
}

### CgfStateMachine.StateEvent.enteredState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CgfStateMachine.StateEvent"
}

### CgfStateMachine.StateEvent.gameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CgfStateMachine.StateEvent"
}

### CgfStateMachine.StateEvent.stateName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CgfStateMachine.StateEvent"
}

### CgfStateMachine.StateEventCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "append", 
    "clear", 
    "extend", 
    "insert", 
    "pop"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CgfStateMachine.StateEventCollection.append

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

append(self: List[CgfStateMachine.StateEvent], x: CgfStateMachine.StateEvent) -> None

Add an item to the end of the list


Attributes JSON:
{
  "owner_class": "CgfStateMachine.StateEventCollection"
}

### CgfStateMachine.StateEventCollection.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: List[CgfStateMachine.StateEvent]) -> None

Clear the contents


Attributes JSON:
{
  "owner_class": "CgfStateMachine.StateEventCollection"
}

### CgfStateMachine.StateEventCollection.extend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

extend(*args, **kwargs)
Overloaded function.

1. extend(self: List[CgfStateMachine.StateEvent], L: List[CgfStateMachine.StateEvent]) -> None

Extend the list by appending all the items in the given list

2. extend(self: List[CgfStateMachine.StateEvent], L: iterable) -> None

Extend the list by appending all the items in the given list


Attributes JSON:
{
  "owner_class": "CgfStateMachine.StateEventCollection"
}

### CgfStateMachine.StateEventCollection.insert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insert(self: List[CgfStateMachine.StateEvent], i: int, x: CgfStateMachine.StateEvent) -> None

Insert an item at a given position.


Attributes JSON:
{
  "owner_class": "CgfStateMachine.StateEventCollection"
}

### CgfStateMachine.StateEventCollection.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pop(*args, **kwargs)
Overloaded function.

1. pop(self: List[CgfStateMachine.StateEvent]) -> CgfStateMachine.StateEvent

Remove and return the last item

2. pop(self: List[CgfStateMachine.StateEvent], i: int) -> CgfStateMachine.StateEvent

Remove and return the item at index ``i``


Attributes JSON:
{
  "owner_class": "CgfStateMachine.StateEventCollection"
}

### CgfStateMachine.StateMachineComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "activeStateIndex", 
    "replicatedActiveStateIndex"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### CgfStateMachine.StateMachineComponent.activeStateIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CgfStateMachine.StateMachineComponent"
}

### CgfStateMachine.StateMachineComponent.replicatedActiveStateIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CgfStateMachine.StateMachineComponent"
}

### CgfStateMachine.StateMachineEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "gameObjectUUID", 
    "tag"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CgfStateMachine.StateMachineEvent.gameObjectUUID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CgfStateMachine.StateMachineEvent"
}

### CgfStateMachine.StateMachineEvent.tag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CgfStateMachine.StateMachineEvent"
}

### CgfStateMachine.StateMachineEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "uniqueStateEvents"
  ], 
  "bases": [
    "CGF.ISingleton"
  ]
}

### CgfStateMachine.StateMachineEvents.uniqueStateEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

uniqueStateEvents(self: CgfStateMachine.StateMachineEvents) -> List[CgfStateMachine.StateEvent]


Attributes JSON:
{
  "owner_class": "CgfStateMachine.StateMachineEvents"
}

### CgfStateMachine.StateMachineSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.ISystem"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- CgfStateMachine.StateEventCollection — DECLARES_METHOD → CgfStateMachine.StateEventCollection.append (Runtime class dictionary)
- CgfStateMachine.StateEventCollection — DECLARES_METHOD → CgfStateMachine.StateEventCollection.clear (Runtime class dictionary)
- CgfStateMachine.StateEventCollection — DECLARES_METHOD → CgfStateMachine.StateEventCollection.extend (Runtime class dictionary)
- CgfStateMachine.StateEventCollection — DECLARES_METHOD → CgfStateMachine.StateEventCollection.insert (Runtime class dictionary)
- CgfStateMachine.StateEventCollection — DECLARES_METHOD → CgfStateMachine.StateEventCollection.pop (Runtime class dictionary)
- CgfStateMachine.StateEventCollection — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CgfStateMachine.StateEvent — DECLARES_PROPERTY → CgfStateMachine.StateEvent.activeStateIndex (Runtime property descriptor)
- CgfStateMachine.StateEvent — DECLARES_PROPERTY → CgfStateMachine.StateEvent.enteredState (Runtime property descriptor)
- CgfStateMachine.StateEvent — DECLARES_PROPERTY → CgfStateMachine.StateEvent.gameObject (Runtime property descriptor)
- CgfStateMachine.StateEvent — DECLARES_PROPERTY → CgfStateMachine.StateEvent.stateName (Runtime property descriptor)
- CgfStateMachine.StateEvent — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CgfStateMachine.StateMachineComponent — DECLARES_PROPERTY → CgfStateMachine.StateMachineComponent.activeStateIndex (Runtime property descriptor)
- CgfStateMachine.StateMachineComponent — DECLARES_PROPERTY → CgfStateMachine.StateMachineComponent.replicatedActiveStateIndex (Runtime property descriptor)
- CgfStateMachine.StateMachineComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- CgfStateMachine.StateMachineEvents — DECLARES_METHOD → CgfStateMachine.StateMachineEvents.uniqueStateEvents (Runtime class dictionary)
- CgfStateMachine.StateMachineEvents — INHERITS → CGF.ISingleton (Runtime class __bases__)
- CgfStateMachine.StateMachineEvent — DECLARES_PROPERTY → CgfStateMachine.StateMachineEvent.gameObjectUUID (Runtime property descriptor)
- CgfStateMachine.StateMachineEvent — DECLARES_PROPERTY → CgfStateMachine.StateMachineEvent.tag (Runtime property descriptor)
- CgfStateMachine.StateMachineEvent — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CgfStateMachine.StateMachineSystem — INHERITS → CGF.ISystem (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:31Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 20 relationships.

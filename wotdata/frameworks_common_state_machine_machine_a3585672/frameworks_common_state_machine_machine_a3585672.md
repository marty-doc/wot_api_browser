# frameworks_common.state_machine.machine runtime API

- Module: frameworks_common.state_machine.machine
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:21Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### frameworks_common.state_machine.machine

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BaseTransition", 
    "StateEvent", 
    "StateMachine", 
    "StateMachineError", 
    "StateObserversContainer", 
    "TransitionType", 
    "_InitialTransition", 
    "_logger", 
    "_states", 
    "absolute_import", 
    "chain", 
    "deque", 
    "logging", 
    "operator", 
    "typing", 
    "validator", 
    "visitor"
  ]
}

### frameworks_common.state_machine.machine.BaseTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_BaseTransition__priority", 
    "_BaseTransition__targets", 
    "_BaseTransition__type", 
    "clear", 
    "execute", 
    "getPriority", 
    "getSource", 
    "getTargets", 
    "getType", 
    "setTarget"
  ], 
  "bases": [
    "frameworks_common.state_machine.node.Node"
  ]
}

### frameworks_common.state_machine.machine.BaseTransition.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.BaseTransition"
}

### frameworks_common.state_machine.machine.BaseTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.BaseTransition"
}

### frameworks_common.state_machine.machine.BaseTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.BaseTransition"
}

### frameworks_common.state_machine.machine.BaseTransition.getSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.BaseTransition"
}

### frameworks_common.state_machine.machine.BaseTransition.getTargets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.BaseTransition"
}

### frameworks_common.state_machine.machine.BaseTransition.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.BaseTransition"
}

### frameworks_common.state_machine.machine.BaseTransition.setTarget

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.BaseTransition"
}

### frameworks_common.state_machine.machine.StateEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_StateEvent__arguments", 
    "getArgument"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks_common.state_machine.machine.StateEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateEvent"
}

### frameworks_common.state_machine.machine.StateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_StateMachine__acollect", 
    "_StateMachine__collect", 
    "_StateMachine__dcollect", 
    "_StateMachine__enter", 
    "_StateMachine__execute", 
    "_StateMachine__exit", 
    "_StateMachine__history", 
    "_StateMachine__isRunning", 
    "_StateMachine__notify", 
    "_StateMachine__observers", 
    "_StateMachine__pcollect", 
    "_StateMachine__restore", 
    "_StateMachine__select", 
    "_StateMachine__tick", 
    "_entered", 
    "_process", 
    "addState", 
    "connect", 
    "disconnect", 
    "getStateByID", 
    "isMachine", 
    "isRunning", 
    "isStateEntered", 
    "post", 
    "removeState", 
    "start", 
    "stop"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__acollect

- Kind: method
- Signature: (self, state, root, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__collect

- Kind: method
- Signature: (self, transition, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__dcollect

- Kind: method
- Signature: (self, state, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__enter

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__execute

- Kind: method
- Signature: (self, states, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__exit

- Kind: method
- Signature: (self, transitions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__notify

- Kind: method
- Signature: (self, states, flag, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__pcollect

- Kind: method
- Signature: (self, state, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__restore

- Kind: method
- Signature: (self, history, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__select

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._StateMachine__tick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine._process

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.addState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.connect

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.disconnect

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.getStateByID

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.isRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.isStateEntered

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.post

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.removeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateMachine"
}

### frameworks_common.state_machine.machine.StateMachineError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### frameworks_common.state_machine.machine.StateObserversContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_observers", 
    "addObserver", 
    "clear", 
    "isObservingState", 
    "onStateChanged", 
    "removeObserver"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### frameworks_common.state_machine.machine.StateObserversContainer.addObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateObserversContainer"
}

### frameworks_common.state_machine.machine.StateObserversContainer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateObserversContainer"
}

### frameworks_common.state_machine.machine.StateObserversContainer.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateObserversContainer"
}

### frameworks_common.state_machine.machine.StateObserversContainer.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateObserversContainer"
}

### frameworks_common.state_machine.machine.StateObserversContainer.removeObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine.StateObserversContainer"
}

### frameworks_common.state_machine.machine.TransitionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### frameworks_common.state_machine.machine._InitialTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getSource"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

### frameworks_common.state_machine.machine._InitialTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine._InitialTransition"
}

### frameworks_common.state_machine.machine._InitialTransition.getSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.machine._InitialTransition"
}

### frameworks_common.state_machine.machine._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### frameworks_common.state_machine.machine.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks_common.state_machine.machine.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 34, 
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

- frameworks_common.state_machine.machine.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.machine.BaseTransition.clear (Runtime class dictionary)
- frameworks_common.state_machine.machine.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.machine.BaseTransition.execute (Runtime class dictionary)
- frameworks_common.state_machine.machine.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.machine.BaseTransition.getPriority (Runtime class dictionary)
- frameworks_common.state_machine.machine.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.machine.BaseTransition.getSource (Runtime class dictionary)
- frameworks_common.state_machine.machine.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.machine.BaseTransition.getTargets (Runtime class dictionary)
- frameworks_common.state_machine.machine.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.machine.BaseTransition.getType (Runtime class dictionary)
- frameworks_common.state_machine.machine.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.machine.BaseTransition.setTarget (Runtime class dictionary)
- frameworks_common.state_machine.machine.BaseTransition — INHERITS → frameworks_common.state_machine.node.Node (Runtime class __bases__)
- frameworks_common.state_machine.machine.StateEvent — DECLARES_METHOD → frameworks_common.state_machine.machine.StateEvent.getArgument (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.machine.StateMachineError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine._StateMachine__acollect (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine._StateMachine__collect (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine._StateMachine__dcollect (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine._StateMachine__enter (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine._StateMachine__execute (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine._StateMachine__exit (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine._StateMachine__notify (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine._StateMachine__pcollect (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine._StateMachine__restore (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine._StateMachine__select (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine._StateMachine__tick (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine._process (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine.addState (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine.connect (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine.disconnect (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine.getStateByID (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine.isMachine (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine.isRunning (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine.isStateEntered (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine.post (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine.removeState (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine.start (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.machine.StateMachine.stop (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateMachine — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- frameworks_common.state_machine.machine.StateObserversContainer — DECLARES_METHOD → frameworks_common.state_machine.machine.StateObserversContainer.addObserver (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateObserversContainer — DECLARES_METHOD → frameworks_common.state_machine.machine.StateObserversContainer.clear (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateObserversContainer — DECLARES_METHOD → frameworks_common.state_machine.machine.StateObserversContainer.isObservingState (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateObserversContainer — DECLARES_METHOD → frameworks_common.state_machine.machine.StateObserversContainer.onStateChanged (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateObserversContainer — DECLARES_METHOD → frameworks_common.state_machine.machine.StateObserversContainer.removeObserver (Runtime class dictionary)
- frameworks_common.state_machine.machine.StateObserversContainer — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- frameworks_common.state_machine.machine.TransitionType — INHERITS → enum.IntEnum (Runtime class __bases__)
- frameworks_common.state_machine.machine._InitialTransition — DECLARES_METHOD → frameworks_common.state_machine.machine._InitialTransition.execute (Runtime class dictionary)
- frameworks_common.state_machine.machine._InitialTransition — DECLARES_METHOD → frameworks_common.state_machine.machine._InitialTransition.getSource (Runtime class dictionary)
- frameworks_common.state_machine.machine._InitialTransition — INHERITS → frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- frameworks_common.state_machine.machine.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.machine.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.machine — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- frameworks_common.state_machine.machine — IMPORTS → frameworks_common.state_machine.states (Runtime module namespace reference)
- frameworks_common.state_machine.machine — IMPORTS → frameworks_common.state_machine.validator (Runtime module namespace reference)
- frameworks_common.state_machine.machine — IMPORTS → frameworks_common.state_machine.visitor (Runtime module namespace reference)
- frameworks_common.state_machine.machine — IMPORTS → logging (Runtime module namespace reference)
- frameworks_common.state_machine.machine — IMPORTS → operator (Runtime module namespace reference)
- frameworks_common.state_machine.machine — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:33Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 54 relationships.
- 2026-12-13T12:17:21Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 54 relationships.

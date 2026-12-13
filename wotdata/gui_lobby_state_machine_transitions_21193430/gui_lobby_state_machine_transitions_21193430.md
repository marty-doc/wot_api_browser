# gui.lobby_state_machine.transitions runtime API

- Module: gui.lobby_state_machine.transitions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:22Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### gui.lobby_state_machine.transitions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseTransition", 
    "ConditionalTransition", 
    "GuardTransition", 
    "HijackTransition", 
    "NavigationEvent", 
    "NavigationTransition", 
    "State", 
    "StateEvent", 
    "TransitionType", 
    "_StopEvent", 
    "_StopTransition", 
    "absolute_import", 
    "first", 
    "sys"
  ]
}

### gui.lobby_state_machine.transitions.BaseTransition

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

### gui.lobby_state_machine.transitions.BaseTransition.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.BaseTransition"
}

### gui.lobby_state_machine.transitions.BaseTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.BaseTransition"
}

### gui.lobby_state_machine.transitions.BaseTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.BaseTransition"
}

### gui.lobby_state_machine.transitions.BaseTransition.getSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.BaseTransition"
}

### gui.lobby_state_machine.transitions.BaseTransition.getTargets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.BaseTransition"
}

### gui.lobby_state_machine.transitions.BaseTransition.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.BaseTransition"
}

### gui.lobby_state_machine.transitions.BaseTransition.setTarget

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.BaseTransition"
}

### gui.lobby_state_machine.transitions.ConditionalTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "execute"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.NavigationTransition"
  ]
}

### gui.lobby_state_machine.transitions.ConditionalTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.ConditionalTransition"
}

### gui.lobby_state_machine.transitions.GuardTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.ConditionalTransition"
  ]
}

### gui.lobby_state_machine.transitions.GuardTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.GuardTransition"
}

### gui.lobby_state_machine.transitions.GuardTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.GuardTransition"
}

### gui.lobby_state_machine.transitions.HijackTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.GuardTransition"
  ]
}

### gui.lobby_state_machine.transitions.HijackTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.HijackTransition"
}

### gui.lobby_state_machine.transitions.HijackTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.HijackTransition"
}

### gui.lobby_state_machine.transitions.NavigationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent", 
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

### gui.lobby_state_machine.transitions.NavigationTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

### gui.lobby_state_machine.transitions.NavigationTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.NavigationTransition"
}

### gui.lobby_state_machine.transitions.NavigationTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.NavigationTransition"
}

### gui.lobby_state_machine.transitions.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_Node__counter", 
    "_State__descendantsCache", 
    "_State__flags", 
    "_State__isEntered", 
    "_State__stateID", 
    "_onEntered", 
    "_onExited", 
    "addChild", 
    "addChildState", 
    "addTransition", 
    "clear", 
    "configure", 
    "enter", 
    "exit", 
    "getChildrenStates", 
    "getEnteredChildrenStates", 
    "getFlags", 
    "getHistoryStates", 
    "getInitial", 
    "getMachine", 
    "getRecursiveChildrenStates", 
    "getStateID", 
    "getTransitions", 
    "isAtomic", 
    "isCompound", 
    "isEntered", 
    "isFinal", 
    "isHistory", 
    "isInitial", 
    "isMachine", 
    "isParallel", 
    "isSingular", 
    "removeChild", 
    "removeChildState", 
    "removeTransition"
  ], 
  "bases": [
    "frameworks_common.state_machine.node.Node"
  ]
}

### gui.lobby_state_machine.transitions.State._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.addChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.addChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.addTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.enter

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.getChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.getEnteredChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.getHistoryStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.getInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.getRecursiveChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.getTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.isAtomic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.isEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.isFinal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.isHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.isParallel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.isSingular

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.removeChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.removeChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.State.removeTransition

- Kind: method
- Signature: (self, transition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.State"
}

### gui.lobby_state_machine.transitions.StateEvent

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

### gui.lobby_state_machine.transitions.StateEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions.StateEvent"
}

### gui.lobby_state_machine.transitions.TransitionType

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

### gui.lobby_state_machine.transitions._StopEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events.NavigationEvent"
  ]
}

### gui.lobby_state_machine.transitions._StopTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.NavigationTransition"
  ]
}

### gui.lobby_state_machine.transitions._StopTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions._StopTransition"
}

### gui.lobby_state_machine.transitions._StopTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.transitions._StopTransition"
}

### gui.lobby_state_machine.transitions.first

- Kind: function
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

- gui.lobby_state_machine.transitions.BaseTransition — DECLARES_METHOD → gui.lobby_state_machine.transitions.BaseTransition.clear (Runtime class dictionary)
- gui.lobby_state_machine.transitions.BaseTransition — DECLARES_METHOD → gui.lobby_state_machine.transitions.BaseTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.transitions.BaseTransition — DECLARES_METHOD → gui.lobby_state_machine.transitions.BaseTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.transitions.BaseTransition — DECLARES_METHOD → gui.lobby_state_machine.transitions.BaseTransition.getSource (Runtime class dictionary)
- gui.lobby_state_machine.transitions.BaseTransition — DECLARES_METHOD → gui.lobby_state_machine.transitions.BaseTransition.getTargets (Runtime class dictionary)
- gui.lobby_state_machine.transitions.BaseTransition — DECLARES_METHOD → gui.lobby_state_machine.transitions.BaseTransition.getType (Runtime class dictionary)
- gui.lobby_state_machine.transitions.BaseTransition — DECLARES_METHOD → gui.lobby_state_machine.transitions.BaseTransition.setTarget (Runtime class dictionary)
- gui.lobby_state_machine.transitions.BaseTransition — INHERITS → frameworks_common.state_machine.node.Node (Runtime class __bases__)
- gui.lobby_state_machine.transitions.ConditionalTransition — DECLARES_METHOD → gui.lobby_state_machine.transitions.ConditionalTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.transitions.ConditionalTransition — INHERITS → gui.lobby_state_machine.transitions.NavigationTransition (Runtime class __bases__)
- gui.lobby_state_machine.transitions.GuardTransition — DECLARES_METHOD → gui.lobby_state_machine.transitions.GuardTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.transitions.GuardTransition — DECLARES_METHOD → gui.lobby_state_machine.transitions.GuardTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.transitions.GuardTransition — INHERITS → gui.lobby_state_machine.transitions.ConditionalTransition (Runtime class __bases__)
- gui.lobby_state_machine.transitions.HijackTransition — DECLARES_METHOD → gui.lobby_state_machine.transitions.HijackTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.transitions.HijackTransition — DECLARES_METHOD → gui.lobby_state_machine.transitions.HijackTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.transitions.HijackTransition — INHERITS → gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- gui.lobby_state_machine.transitions.NavigationEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.lobby_state_machine.transitions.NavigationEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.transitions.NavigationTransition — DECLARES_METHOD → gui.lobby_state_machine.transitions.NavigationTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.transitions.NavigationTransition — DECLARES_METHOD → gui.lobby_state_machine.transitions.NavigationTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.transitions.NavigationTransition — INHERITS → frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gui.lobby_state_machine.transitions.StateEvent — DECLARES_METHOD → gui.lobby_state_machine.transitions.StateEvent.getArgument (Runtime class dictionary)
- gui.lobby_state_machine.transitions.StateEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State._onExited (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.addChild (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.addChildState (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.addTransition (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.clear (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.configure (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.enter (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.exit (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.getChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.getEnteredChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.getFlags (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.getHistoryStates (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.getInitial (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.getMachine (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.getRecursiveChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.getStateID (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.getTransitions (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.isAtomic (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.isCompound (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.isEntered (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.isFinal (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.isHistory (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.isInitial (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.isMachine (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.isParallel (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.isSingular (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.removeChild (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.removeChildState (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — DECLARES_METHOD → gui.lobby_state_machine.transitions.State.removeTransition (Runtime class dictionary)
- gui.lobby_state_machine.transitions.State — INHERITS → frameworks_common.state_machine.node.Node (Runtime class __bases__)
- gui.lobby_state_machine.transitions.TransitionType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.lobby_state_machine.transitions._StopEvent — INHERITS → gui.shared.events.NavigationEvent (Runtime class __bases__)
- gui.lobby_state_machine.transitions._StopTransition — DECLARES_METHOD → gui.lobby_state_machine.transitions._StopTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.transitions._StopTransition — DECLARES_METHOD → gui.lobby_state_machine.transitions._StopTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.transitions._StopTransition — INHERITS → gui.lobby_state_machine.transitions.NavigationTransition (Runtime class __bases__)
- gui.lobby_state_machine.transitions — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:22Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 60 relationships.

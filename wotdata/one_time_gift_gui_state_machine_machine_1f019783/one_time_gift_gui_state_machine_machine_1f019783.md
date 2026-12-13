# one_time_gift.gui.state_machine.machine runtime API

- Module: one_time_gift.gui.state_machine.machine
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:54Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### one_time_gift.gui.state_machine.machine

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ConditionTransition", 
    "OTGEvent", 
    "OTGStateID", 
    "OneTimeGiftStateMachine", 
    "State", 
    "StateFlags", 
    "StateMachine", 
    "StringEventTransition", 
    "absolute_import", 
    "helpers", 
    "states"
  ]
}

### one_time_gift.gui.state_machine.machine.ConditionTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ConditionTransition__condition", 
    "_ConditionTransition__invert", 
    "_Node__counter", 
    "clear", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

### one_time_gift.gui.state_machine.machine.ConditionTransition.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.ConditionTransition"
}

### one_time_gift.gui.state_machine.machine.ConditionTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.ConditionTransition"
}

### one_time_gift.gui.state_machine.machine.OTGEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CONFIRM", 
    "ENTRY_POINT_CLICK", 
    "ERROR", 
    "INFO_CLICK", 
    "INTRO_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.state_machine.machine.OTGStateID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ENTERED", 
    "ENTERED_INITIAL", 
    "ERROR", 
    "FINAL", 
    "INFO", 
    "INTRO", 
    "REWARD_ADDITIONAL", 
    "REWARD_BRANCH_FULL", 
    "REWARD_BRANCH_NEWBIE", 
    "REWARD_COLLECTOR", 
    "ROOT", 
    "ROOT_START", 
    "ROOT_WAIT", 
    "SELECTION", 
    "SELECTION_EMPTY", 
    "SELECTION_FULL", 
    "SELECTION_HISTORY", 
    "SELECTION_INITIAL", 
    "SELECTION_NEWBIE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.state_machine.machine.OneTimeGiftStateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "configure"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine"
  ]
}

### one_time_gift.gui.state_machine.machine.OneTimeGiftStateMachine.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.OneTimeGiftStateMachine"
}

### one_time_gift.gui.state_machine.machine.State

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

### one_time_gift.gui.state_machine.machine.State._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.addChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.addChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.addTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.enter

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.getChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.getEnteredChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.getHistoryStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.getInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.getRecursiveChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.getTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.isAtomic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.isEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.isFinal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.isHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.isParallel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.isSingular

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.removeChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.removeChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.State.removeTransition

- Kind: method
- Signature: (self, transition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.State"
}

### one_time_gift.gui.state_machine.machine.StateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.state_machine.machine.StateMachine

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

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__acollect

- Kind: method
- Signature: (self, state, root, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__collect

- Kind: method
- Signature: (self, transition, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__dcollect

- Kind: method
- Signature: (self, state, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__enter

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__execute

- Kind: method
- Signature: (self, states, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__exit

- Kind: method
- Signature: (self, transitions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__notify

- Kind: method
- Signature: (self, states, flag, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__pcollect

- Kind: method
- Signature: (self, state, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__restore

- Kind: method
- Signature: (self, history, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__select

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__tick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine._process

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine.addState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine.connect

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine.disconnect

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine.getStateByID

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine.isRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine.isStateEntered

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine.post

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine.removeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StateMachine"
}

### one_time_gift.gui.state_machine.machine.StringEventTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "_StringEventTransition__token", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

### one_time_gift.gui.state_machine.machine.StringEventTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.state_machine.machine.StringEventTransition"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- one_time_gift.gui.state_machine.machine.ConditionTransition — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.ConditionTransition.clear (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.ConditionTransition — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.ConditionTransition.execute (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.ConditionTransition — INHERITS → frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- one_time_gift.gui.state_machine.machine.OTGEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.state_machine.machine.OTGStateID — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.state_machine.machine.OneTimeGiftStateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.OneTimeGiftStateMachine.configure (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.OneTimeGiftStateMachine — INHERITS → frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- one_time_gift.gui.state_machine.machine.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__acollect (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__collect (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__dcollect (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__enter (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__execute (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__exit (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__notify (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__pcollect (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__restore (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__select (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine._StateMachine__tick (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine._process (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine.addState (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine.connect (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine.disconnect (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine.getStateByID (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine.isMachine (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine.isRunning (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine.isStateEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine.post (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine.removeState (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine.start (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StateMachine.stop (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StateMachine — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State._onEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State._onExited (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.addChild (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.addChildState (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.addTransition (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.clear (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.configure (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.enter (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.exit (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.getChildrenStates (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.getEnteredChildrenStates (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.getFlags (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.getHistoryStates (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.getInitial (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.getMachine (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.getRecursiveChildrenStates (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.getStateID (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.getTransitions (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.isAtomic (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.isCompound (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.isEntered (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.isFinal (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.isHistory (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.isInitial (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.isMachine (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.isParallel (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.isSingular (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.removeChild (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.removeChildState (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.State.removeTransition (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.State — INHERITS → frameworks_common.state_machine.node.Node (Runtime class __bases__)
- one_time_gift.gui.state_machine.machine.StringEventTransition — DECLARES_METHOD → one_time_gift.gui.state_machine.machine.StringEventTransition.execute (Runtime class dictionary)
- one_time_gift.gui.state_machine.machine.StringEventTransition — INHERITS → frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- one_time_gift.gui.state_machine.machine — IMPORTS → one_time_gift.gui.state_machine.state_helpers (Runtime module namespace reference)
- one_time_gift.gui.state_machine.machine — IMPORTS → one_time_gift.gui.state_machine.states (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:54Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 67 relationships.

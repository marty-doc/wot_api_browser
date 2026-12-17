# frameworks_common.state_machine runtime API

- Module: frameworks_common.state_machine
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:56Z
- Symbols: 94
- Resources: 0

## Runtime symbols

### frameworks_common.state_machine

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BaseStateObserver", 
    "BaseTransition", 
    "ConditionTransition", 
    "OneshotStateIdsObserver", 
    "State", 
    "StateEvent", 
    "StateFlags", 
    "StateIdsObserver", 
    "StateMachine", 
    "StateObserversContainer", 
    "StringEvent", 
    "StringEventTransition", 
    "absolute_import", 
    "events", 
    "exceptions", 
    "machine", 
    "node", 
    "observers", 
    "states", 
    "transitions", 
    "validator", 
    "visitor"
  ]
}

### frameworks_common.state_machine.BaseStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks_common.state_machine.BaseStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.BaseStateObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.BaseStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.BaseStateObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.BaseStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.BaseStateObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.BaseStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.BaseStateObserver", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.BaseTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### frameworks_common.state_machine.BaseTransition.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.BaseTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.BaseTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.BaseTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.BaseTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.BaseTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.BaseTransition.getSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.BaseTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.BaseTransition.getTargets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.BaseTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.BaseTransition.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.BaseTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.BaseTransition.setTarget

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.BaseTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.ConditionTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### frameworks_common.state_machine.ConditionTransition.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.ConditionTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.ConditionTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.ConditionTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.OneshotStateIdsObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_tryDisconnect", 
    "clear", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.StateIdsObserver"
  ]
}

### frameworks_common.state_machine.OneshotStateIdsObserver._tryDisconnect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.OneshotStateIdsObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceRemove"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frameworks_common.state_machine.OneshotStateIdsObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.OneshotStateIdsObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.OneshotStateIdsObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.OneshotStateIdsObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.OneshotStateIdsObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.OneshotStateIdsObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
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

### frameworks_common.state_machine.State._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.addChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.addChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.addTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transition", 
      "target"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frameworks_common.state_machine.State.enter

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.getChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.getEnteredChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.getHistoryStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.getInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.getRecursiveChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.getTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.isAtomic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.isEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.isFinal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.isHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.isParallel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.isSingular

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.removeChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.removeChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.State.removeTransition

- Kind: method
- Signature: (self, transition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "transition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_StateEvent__arguments", 
    "getArgument"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks_common.state_machine.StateEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateEvent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/events.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### frameworks_common.state_machine.StateIdsObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_stateIDs", 
    "getStateIDs", 
    "isObservingState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### frameworks_common.state_machine.StateIdsObserver.getStateIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateIdsObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateIdsObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateIdsObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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

### frameworks_common.state_machine.StateMachine._StateMachine__acollect

- Kind: method
- Signature: (self, state, root, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "root", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine._StateMachine__collect

- Kind: method
- Signature: (self, transition, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transition", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine._StateMachine__dcollect

- Kind: method
- Signature: (self, state, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine._StateMachine__enter

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transitions", 
      "event"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine._StateMachine__execute

- Kind: method
- Signature: (self, states, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "states", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine._StateMachine__exit

- Kind: method
- Signature: (self, transitions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "transitions"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine._StateMachine__notify

- Kind: method
- Signature: (self, states, flag, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "states", 
      "flag", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine._StateMachine__pcollect

- Kind: method
- Signature: (self, state, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine._StateMachine__restore

- Kind: method
- Signature: (self, history, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "history", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine._StateMachine__select

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine._StateMachine__tick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine._process

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transitions", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine.addState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine.connect

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine.disconnect

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine.getStateByID

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine.isRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine.isStateEntered

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine.post

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine.removeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doValidate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateObserversContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### frameworks_common.state_machine.StateObserversContainer.addObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateObserversContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateObserversContainer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateObserversContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateObserversContainer.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateObserversContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateObserversContainer.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateObserversContainer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StateObserversContainer.removeObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StateObserversContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.StringEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_StringEvent__token", 
    "token"
  ], 
  "bases": [
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

### frameworks_common.state_machine.StringEvent.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks_common.state_machine.StringEvent"
}

### frameworks_common.state_machine.StringEventTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Node__counter", 
    "_StringEventTransition__token", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

### frameworks_common.state_machine.StringEventTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.StringEventTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frameworks_common.state_machine.BaseStateObserver — DECLARES_METHOD → frameworks_common.state_machine.BaseStateObserver.clear (Runtime class dictionary)
- frameworks_common.state_machine.BaseStateObserver — DECLARES_METHOD → frameworks_common.state_machine.BaseStateObserver.isObservingState (Runtime class dictionary)
- frameworks_common.state_machine.BaseStateObserver — DECLARES_METHOD → frameworks_common.state_machine.BaseStateObserver.onEnterState (Runtime class dictionary)
- frameworks_common.state_machine.BaseStateObserver — DECLARES_METHOD → frameworks_common.state_machine.BaseStateObserver.onExitState (Runtime class dictionary)
- frameworks_common.state_machine.BaseStateObserver — DECLARES_METHOD → frameworks_common.state_machine.BaseStateObserver.onStateChanged (Runtime class dictionary)
- frameworks_common.state_machine.BaseStateObserver — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.BaseTransition.clear (Runtime class dictionary)
- frameworks_common.state_machine.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.BaseTransition.execute (Runtime class dictionary)
- frameworks_common.state_machine.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.BaseTransition.getPriority (Runtime class dictionary)
- frameworks_common.state_machine.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.BaseTransition.getSource (Runtime class dictionary)
- frameworks_common.state_machine.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.BaseTransition.getTargets (Runtime class dictionary)
- frameworks_common.state_machine.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.BaseTransition.getType (Runtime class dictionary)
- frameworks_common.state_machine.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.BaseTransition.setTarget (Runtime class dictionary)
- frameworks_common.state_machine.BaseTransition — INHERITS → frameworks_common.state_machine.node.Node (Runtime class __bases__)
- frameworks_common.state_machine.ConditionTransition — DECLARES_METHOD → frameworks_common.state_machine.ConditionTransition.clear (Runtime class dictionary)
- frameworks_common.state_machine.ConditionTransition — DECLARES_METHOD → frameworks_common.state_machine.ConditionTransition.execute (Runtime class dictionary)
- frameworks_common.state_machine.ConditionTransition — INHERITS → frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- frameworks_common.state_machine.OneshotStateIdsObserver — DECLARES_METHOD → frameworks_common.state_machine.OneshotStateIdsObserver._tryDisconnect (Runtime class dictionary)
- frameworks_common.state_machine.OneshotStateIdsObserver — DECLARES_METHOD → frameworks_common.state_machine.OneshotStateIdsObserver.clear (Runtime class dictionary)
- frameworks_common.state_machine.OneshotStateIdsObserver — DECLARES_METHOD → frameworks_common.state_machine.OneshotStateIdsObserver.onEnterState (Runtime class dictionary)
- frameworks_common.state_machine.OneshotStateIdsObserver — DECLARES_METHOD → frameworks_common.state_machine.OneshotStateIdsObserver.onExitState (Runtime class dictionary)
- frameworks_common.state_machine.OneshotStateIdsObserver — INHERITS → frameworks_common.state_machine.observers.StateIdsObserver (Runtime class __bases__)
- frameworks_common.state_machine.StateEvent — DECLARES_METHOD → frameworks_common.state_machine.StateEvent.getArgument (Runtime class dictionary)
- frameworks_common.state_machine.StateEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.StateIdsObserver — DECLARES_METHOD → frameworks_common.state_machine.StateIdsObserver.getStateIDs (Runtime class dictionary)
- frameworks_common.state_machine.StateIdsObserver — DECLARES_METHOD → frameworks_common.state_machine.StateIdsObserver.isObservingState (Runtime class dictionary)
- frameworks_common.state_machine.StateIdsObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine._StateMachine__acollect (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine._StateMachine__collect (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine._StateMachine__dcollect (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine._StateMachine__enter (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine._StateMachine__execute (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine._StateMachine__exit (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine._StateMachine__notify (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine._StateMachine__pcollect (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine._StateMachine__restore (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine._StateMachine__select (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine._StateMachine__tick (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine._process (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine.addState (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine.connect (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine.disconnect (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine.getStateByID (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine.isMachine (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine.isRunning (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine.isStateEntered (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine.post (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine.removeState (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine.start (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — DECLARES_METHOD → frameworks_common.state_machine.StateMachine.stop (Runtime class dictionary)
- frameworks_common.state_machine.StateMachine — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- frameworks_common.state_machine.StateObserversContainer — DECLARES_METHOD → frameworks_common.state_machine.StateObserversContainer.addObserver (Runtime class dictionary)
- frameworks_common.state_machine.StateObserversContainer — DECLARES_METHOD → frameworks_common.state_machine.StateObserversContainer.clear (Runtime class dictionary)
- frameworks_common.state_machine.StateObserversContainer — DECLARES_METHOD → frameworks_common.state_machine.StateObserversContainer.isObservingState (Runtime class dictionary)
- frameworks_common.state_machine.StateObserversContainer — DECLARES_METHOD → frameworks_common.state_machine.StateObserversContainer.onStateChanged (Runtime class dictionary)
- frameworks_common.state_machine.StateObserversContainer — DECLARES_METHOD → frameworks_common.state_machine.StateObserversContainer.removeObserver (Runtime class dictionary)
- frameworks_common.state_machine.StateObserversContainer — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State._onEntered (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State._onExited (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.addChild (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.addChildState (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.addTransition (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.clear (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.configure (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.enter (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.exit (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.getChildrenStates (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.getEnteredChildrenStates (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.getFlags (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.getHistoryStates (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.getInitial (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.getMachine (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.getRecursiveChildrenStates (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.getStateID (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.getTransitions (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.isAtomic (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.isCompound (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.isEntered (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.isFinal (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.isHistory (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.isInitial (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.isMachine (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.isParallel (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.isSingular (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.removeChild (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.removeChildState (Runtime class dictionary)
- frameworks_common.state_machine.State — DECLARES_METHOD → frameworks_common.state_machine.State.removeTransition (Runtime class dictionary)
- frameworks_common.state_machine.State — INHERITS → frameworks_common.state_machine.node.Node (Runtime class __bases__)
- frameworks_common.state_machine.StringEventTransition — DECLARES_METHOD → frameworks_common.state_machine.StringEventTransition.execute (Runtime class dictionary)
- frameworks_common.state_machine.StringEventTransition — INHERITS → frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- frameworks_common.state_machine.StringEvent — DECLARES_PROPERTY → frameworks_common.state_machine.StringEvent.token (Runtime property descriptor)
- frameworks_common.state_machine.StringEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- frameworks_common.state_machine — IMPORTS → frameworks_common.state_machine.events (Runtime module namespace reference)
- frameworks_common.state_machine — IMPORTS → frameworks_common.state_machine.exceptions (Runtime module namespace reference)
- frameworks_common.state_machine — IMPORTS → frameworks_common.state_machine.machine (Runtime module namespace reference)
- frameworks_common.state_machine — IMPORTS → frameworks_common.state_machine.node (Runtime module namespace reference)
- frameworks_common.state_machine — IMPORTS → frameworks_common.state_machine.observers (Runtime module namespace reference)
- frameworks_common.state_machine — IMPORTS → frameworks_common.state_machine.states (Runtime module namespace reference)
- frameworks_common.state_machine — IMPORTS → frameworks_common.state_machine.transitions (Runtime module namespace reference)
- frameworks_common.state_machine — IMPORTS → frameworks_common.state_machine.validator (Runtime module namespace reference)
- frameworks_common.state_machine — IMPORTS → frameworks_common.state_machine.visitor (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:56Z | runtime_introspection | Read-only REPL inventory: 94 symbols and 102 relationships.

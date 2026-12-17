# frameworks_common.state_machine.states runtime API

- Module: frameworks_common.state_machine.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:58Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### frameworks_common.state_machine.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseTransition", 
    "Node", 
    "State", 
    "StateEnteringSortKey", 
    "StateError", 
    "StateExitingSortKey", 
    "StateFlags", 
    "_FROM_ANCESTOR_TO_DESCENDANT", 
    "_FROM_DESCENDANT_TO_ANCESTOR", 
    "_SortDirection", 
    "_StateTogglingSortKey", 
    "_filterBaseTransition", 
    "_filterEnteredState", 
    "_filterHistoryState", 
    "_filterInitialState", 
    "_filterState", 
    "absolute_import", 
    "cmp", 
    "namedtuple", 
    "typing", 
    "visitor"
  ]
}

### frameworks_common.state_machine.states.BaseTransition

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

### frameworks_common.state_machine.states.BaseTransition.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.BaseTransition", 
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

### frameworks_common.state_machine.states.BaseTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.BaseTransition", 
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

### frameworks_common.state_machine.states.BaseTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.BaseTransition", 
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

### frameworks_common.state_machine.states.BaseTransition.getSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.BaseTransition", 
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

### frameworks_common.state_machine.states.BaseTransition.getTargets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.BaseTransition", 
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

### frameworks_common.state_machine.states.BaseTransition.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.BaseTransition", 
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

### frameworks_common.state_machine.states.BaseTransition.setTarget

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.BaseTransition", 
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

### frameworks_common.state_machine.states.Node

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_Node__children", 
    "_Node__counter", 
    "_Node__genID", 
    "_Node__id", 
    "_Node__parent", 
    "_addChild", 
    "_removeChild", 
    "addChild", 
    "clear", 
    "getChildByIndex", 
    "getChildren", 
    "getNodeID", 
    "getParent", 
    "removeChild", 
    "visitInOrder"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks_common.state_machine.states.Node._Node__genID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.Node", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states.Node._addChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states.Node._removeChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states.Node.addChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states.Node.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.Node", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states.Node.getChildByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states.Node.getChildren

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filter_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states.Node.getNodeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.Node", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states.Node.getParent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.Node", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states.Node.removeChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states.Node.visitInOrder

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.Node", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filter_"
    ], 
    "code_flags": 16483, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/node.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states.State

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

### frameworks_common.state_machine.states.State._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.addChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.addChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.addTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.enter

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.getChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.getEnteredChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.getHistoryStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.getInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.getRecursiveChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.getTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.isAtomic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.isEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.isFinal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.isHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.isParallel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.isSingular

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.removeChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.removeChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.State.removeTransition

- Kind: method
- Signature: (self, transition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states.State", 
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

### frameworks_common.state_machine.states.StateEnteringSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "frameworks_common.state_machine.states._StateTogglingSortKey"
  ]
}

### frameworks_common.state_machine.states.StateError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### frameworks_common.state_machine.states.StateExitingSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "frameworks_common.state_machine.states._StateTogglingSortKey"
  ]
}

### frameworks_common.state_machine.states.StateFlags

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

### frameworks_common.state_machine.states._FROM_ANCESTOR_TO_DESCENDANT

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "ancestor", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "descendant", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "frameworks_common.state_machine.states._SortDirection"
}

### frameworks_common.state_machine.states._FROM_DESCENDANT_TO_ANCESTOR

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "ancestor", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "descendant", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "frameworks_common.state_machine.states._SortDirection"
}

### frameworks_common.state_machine.states._SortDirection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_SortDirection(ancestor, descendant)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ancestor", 
    "descendant"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### frameworks_common.state_machine.states._SortDirection._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states._SortDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states._SortDirection._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _SortDirection object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states._SortDirection", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states._SortDirection._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _SortDirection object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states._SortDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### frameworks_common.state_machine.states._SortDirection.ancestor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks_common.state_machine.states._SortDirection"
}

### frameworks_common.state_machine.states._SortDirection.descendant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks_common.state_machine.states._SortDirection"
}

### frameworks_common.state_machine.states._StateTogglingSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_cmp", 
    "direction", 
    "state"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks_common.state_machine.states._StateTogglingSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.states._StateTogglingSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states._filterBaseTransition

- Kind: function
- Signature: (child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states._filterEnteredState

- Kind: function
- Signature: (child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states._filterHistoryState

- Kind: function
- Signature: (child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states._filterInitialState

- Kind: function
- Signature: (child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states._filterState

- Kind: function
- Signature: (child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.states.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "cmp(x, y) -> integer\n\nReturn negative if x<y, zero if x==y, positive if x>y.", 
    "kind": "native_callable"
  }
}

### frameworks_common.state_machine.states.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frameworks_common.state_machine.states.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.states.BaseTransition.clear (Runtime class dictionary)
- frameworks_common.state_machine.states.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.states.BaseTransition.execute (Runtime class dictionary)
- frameworks_common.state_machine.states.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.states.BaseTransition.getPriority (Runtime class dictionary)
- frameworks_common.state_machine.states.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.states.BaseTransition.getSource (Runtime class dictionary)
- frameworks_common.state_machine.states.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.states.BaseTransition.getTargets (Runtime class dictionary)
- frameworks_common.state_machine.states.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.states.BaseTransition.getType (Runtime class dictionary)
- frameworks_common.state_machine.states.BaseTransition — DECLARES_METHOD → frameworks_common.state_machine.states.BaseTransition.setTarget (Runtime class dictionary)
- frameworks_common.state_machine.states.BaseTransition — INHERITS → frameworks_common.state_machine.node.Node (Runtime class __bases__)
- frameworks_common.state_machine.states.Node — DECLARES_METHOD → frameworks_common.state_machine.states.Node._Node__genID (Runtime class dictionary)
- frameworks_common.state_machine.states.Node — DECLARES_METHOD → frameworks_common.state_machine.states.Node._addChild (Runtime class dictionary)
- frameworks_common.state_machine.states.Node — DECLARES_METHOD → frameworks_common.state_machine.states.Node._removeChild (Runtime class dictionary)
- frameworks_common.state_machine.states.Node — DECLARES_METHOD → frameworks_common.state_machine.states.Node.addChild (Runtime class dictionary)
- frameworks_common.state_machine.states.Node — DECLARES_METHOD → frameworks_common.state_machine.states.Node.clear (Runtime class dictionary)
- frameworks_common.state_machine.states.Node — DECLARES_METHOD → frameworks_common.state_machine.states.Node.getChildByIndex (Runtime class dictionary)
- frameworks_common.state_machine.states.Node — DECLARES_METHOD → frameworks_common.state_machine.states.Node.getChildren (Runtime class dictionary)
- frameworks_common.state_machine.states.Node — DECLARES_METHOD → frameworks_common.state_machine.states.Node.getNodeID (Runtime class dictionary)
- frameworks_common.state_machine.states.Node — DECLARES_METHOD → frameworks_common.state_machine.states.Node.getParent (Runtime class dictionary)
- frameworks_common.state_machine.states.Node — DECLARES_METHOD → frameworks_common.state_machine.states.Node.removeChild (Runtime class dictionary)
- frameworks_common.state_machine.states.Node — DECLARES_METHOD → frameworks_common.state_machine.states.Node.visitInOrder (Runtime class dictionary)
- frameworks_common.state_machine.states.Node — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.states.StateEnteringSortKey — INHERITS → frameworks_common.state_machine.states._StateTogglingSortKey (Runtime class __bases__)
- frameworks_common.state_machine.states.StateError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- frameworks_common.state_machine.states.StateExitingSortKey — INHERITS → frameworks_common.state_machine.states._StateTogglingSortKey (Runtime class __bases__)
- frameworks_common.state_machine.states.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State._onEntered (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State._onExited (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.addChild (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.addChildState (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.addTransition (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.clear (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.configure (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.enter (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.exit (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.getChildrenStates (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.getEnteredChildrenStates (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.getFlags (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.getHistoryStates (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.getInitial (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.getMachine (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.getRecursiveChildrenStates (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.getStateID (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.getTransitions (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.isAtomic (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.isCompound (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.isEntered (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.isFinal (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.isHistory (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.isInitial (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.isMachine (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.isParallel (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.isSingular (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.removeChild (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.removeChildState (Runtime class dictionary)
- frameworks_common.state_machine.states.State — DECLARES_METHOD → frameworks_common.state_machine.states.State.removeTransition (Runtime class dictionary)
- frameworks_common.state_machine.states.State — INHERITS → frameworks_common.state_machine.node.Node (Runtime class __bases__)
- frameworks_common.state_machine.states._SortDirection — DECLARES_METHOD → frameworks_common.state_machine.states._SortDirection._asdict (Runtime class dictionary)
- frameworks_common.state_machine.states._SortDirection — DECLARES_METHOD → frameworks_common.state_machine.states._SortDirection._make (Runtime class dictionary)
- frameworks_common.state_machine.states._SortDirection — DECLARES_METHOD → frameworks_common.state_machine.states._SortDirection._replace (Runtime class dictionary)
- frameworks_common.state_machine.states._SortDirection — DECLARES_PROPERTY → frameworks_common.state_machine.states._SortDirection.ancestor (Runtime property descriptor)
- frameworks_common.state_machine.states._SortDirection — DECLARES_PROPERTY → frameworks_common.state_machine.states._SortDirection.descendant (Runtime property descriptor)
- frameworks_common.state_machine.states._SortDirection — INHERITS → __builtin__.tuple (Runtime class __bases__)
- frameworks_common.state_machine.states._StateTogglingSortKey — DECLARES_METHOD → frameworks_common.state_machine.states._StateTogglingSortKey._cmp (Runtime class dictionary)
- frameworks_common.state_machine.states._StateTogglingSortKey — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.states — EXPOSES_RUNTIME_INSTANCE → frameworks_common.state_machine.states._SortDirection (Instance found in module global namespace)
- frameworks_common.state_machine.states — IMPORTS → frameworks_common.state_machine.visitor (Runtime module namespace reference)
- frameworks_common.state_machine.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:58Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 67 relationships.

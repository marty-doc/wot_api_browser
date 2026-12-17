# gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine runtime API

- Module: gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:24Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BuyAndExchangeEventEnum", 
    "BuyAndExchangeStateEnum", 
    "BuyAndExchangeStateMachine", 
    "BuyAndExchangeStateObserver", 
    "Enum", 
    "State", 
    "StateFlags", 
    "StateIdsObserver", 
    "StateMachine", 
    "StringEvent", 
    "StringEventTransition", 
    "_logger", 
    "logging", 
    "typing", 
    "weakref"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeEventEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ACCEPT_CLICKED", 
    "CAN_BUY", 
    "CAN_NOT_BUY", 
    "EXCHANGE_COMPLETED", 
    "EXCHANGE_VALIDATION_ERROR", 
    "NEED_EXCHANGE", 
    "START_EXCHANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BUY_CONTENT", 
    "BUY_NOT_REQUIRED", 
    "CAN_NOT_BUY", 
    "EXCHANGE_CONTENT", 
    "EXCHANGE_IN_PROCESS", 
    "EXCHANGE_NOT_REQUIRED", 
    "GOLD_NOT_ENOUGH", 
    "NEED_EXCHANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_configuredStates", 
    "getCurrentContentType", 
    "getCurrentState", 
    "isCurrentState", 
    "run", 
    "stop", 
    "transit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine._configuredStates

- Kind: method
- Signature: (self, startState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/buy_and_exchange_state_machine.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine.getCurrentContentType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/buy_and_exchange_state_machine.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine.getCurrentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/buy_and_exchange_state_machine.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine.isCurrentState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/buy_and_exchange_state_machine.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine.run

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/buy_and_exchange_state_machine.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/buy_and_exchange_state_machine.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine.transit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "condition"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/buy_and_exchange_state_machine.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BuyAndExchangeStateObserver__currentState", 
    "_BuyAndExchangeStateObserver__proxy", 
    "getCurrentState", 
    "onStateChanged"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.StateIdsObserver"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateObserver.getCurrentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/buy_and_exchange_state_machine.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateObserver", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/buy_and_exchange_state_machine.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State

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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.addChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.addChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.addTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.enter

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.getChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.getEnteredChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.getHistoryStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.getInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.getRecursiveChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.getTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.isAtomic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.isEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.isFinal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.isHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.isParallel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.isSingular

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.removeChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.removeChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.removeTransition

- Kind: method
- Signature: (self, transition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateFlags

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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateIdsObserver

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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateIdsObserver.getStateIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateIdsObserver", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateIdsObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateIdsObserver", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine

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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__acollect

- Kind: method
- Signature: (self, state, root, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__collect

- Kind: method
- Signature: (self, transition, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__dcollect

- Kind: method
- Signature: (self, state, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__enter

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__execute

- Kind: method
- Signature: (self, states, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__exit

- Kind: method
- Signature: (self, transitions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__notify

- Kind: method
- Signature: (self, states, flag, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__pcollect

- Kind: method
- Signature: (self, state, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__restore

- Kind: method
- Signature: (self, history, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__select

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__tick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._process

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.addState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.connect

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.disconnect

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.getStateByID

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.isRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.isStateEntered

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.post

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.removeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StringEvent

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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StringEvent.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StringEvent"
}

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StringEventTransition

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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StringEventTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StringEventTransition", 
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

### gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeEventEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine._configuredStates (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine.getCurrentContentType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine.getCurrentState (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine.isCurrentState (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine.run (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine.stop (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine.transit (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateMachine — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateObserver — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateObserver.getCurrentState (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateObserver — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateObserver.onStateChanged (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.BuyAndExchangeStateObserver — INHERITS → frameworks_common.state_machine.observers.StateIdsObserver (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.Enum — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateIdsObserver — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateIdsObserver.getStateIDs (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateIdsObserver — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateIdsObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateIdsObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__acollect (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__collect (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__dcollect (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__enter (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__execute (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__exit (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__notify (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__pcollect (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__restore (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__select (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._StateMachine__tick (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine._process (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.addState (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.connect (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.disconnect (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.getStateByID (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.isMachine (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.isRunning (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.isStateEntered (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.post (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.removeState (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.start (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine.stop (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StateMachine — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State._onEntered (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State._onExited (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.addChild (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.addChildState (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.addTransition (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.clear (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.configure (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.enter (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.exit (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.getChildrenStates (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.getEnteredChildrenStates (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.getFlags (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.getHistoryStates (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.getInitial (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.getMachine (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.getRecursiveChildrenStates (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.getStateID (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.getTransitions (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.isAtomic (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.isCompound (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.isEntered (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.isFinal (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.isHistory (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.isInitial (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.isMachine (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.isParallel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.isSingular (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.removeChild (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.removeChildState (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State.removeTransition (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.State — INHERITS → frameworks_common.state_machine.node.Node (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StringEventTransition — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StringEventTransition.execute (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StringEventTransition — INHERITS → frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StringEvent — DECLARES_PROPERTY → gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StringEvent.token (Runtime property descriptor)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine.StringEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine — IMPORTS → typing (Runtime module namespace reference)
- gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:24Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 82 relationships.

# resource_well.gui.impl.lobby.feature.states runtime API

- Module: resource_well.gui.impl.lobby.feature.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:57Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### resource_well.gui.impl.lobby.feature.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BaseProgressionState", 
    "BaseVehiclePreviewState", 
    "HangarState", 
    "LobbyStateDescription", 
    "LobbyStateMachine", 
    "Optional", 
    "ProgressionCompletedState", 
    "ProgressionState", 
    "R", 
    "SubScopeSubLayerState", 
    "VIEW_ALIAS", 
    "VehiclePreviewState", 
    "ViewKey", 
    "ViewLobbyState", 
    "absolute_import", 
    "backport", 
    "openInfoPageScreen", 
    "registerStates", 
    "registerTransitions"
  ]
}

### resource_well.gui.impl.lobby.feature.states.BaseProgressionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getBackNavigationDescription", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### resource_well.gui.impl.lobby.feature.states.BaseProgressionState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.BaseProgressionState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/states.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.BaseProgressionState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.BaseProgressionState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/states.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.BaseVehiclePreviewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto"
  ]
}

### resource_well.gui.impl.lobby.feature.states.HangarState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype"
  ]
}

### resource_well.gui.impl.lobby.feature.states.HangarState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.HangarState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.HangarState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.HangarState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_LobbyStateMachine__findPreviousVisibleState", 
    "_LobbyStateMachine__findRelevantTransition", 
    "_LobbyStateMachine__getBackNavigationTargetAndParams", 
    "_LobbyStateMachine__sortNavigationQueue", 
    "_LobbyStateMachine__updateVisibleRoute", 
    "_Node__counter", 
    "_getListeners", 
    "_process", 
    "addHistoryRemovableStateSelector", 
    "addNavigationTransitionFromParent", 
    "addState", 
    "addStateConfigurator", 
    "addTransitionConfigurator", 
    "backNavigationDescription", 
    "configure", 
    "findOwningSubtree", 
    "getEmptyStateInSubtreeOf", 
    "getNonEmptyEnteredStates", 
    "getRelatedView", 
    "getStateByCls", 
    "getStateByID", 
    "getStateByViewKey", 
    "getStateFromView", 
    "getUntrackedStateFor", 
    "post", 
    "removeSubtreePrefix", 
    "start", 
    "stop", 
    "visibleRouteInfo", 
    "visibleState"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine", 
    "helpers.events_handler.EventsHandler"
  ]
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine._LobbyStateMachine__findRelevantTransition

- Kind: method
- Signature: (self, transitions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "transitions"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentVisibleState", 
      "peekOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine._process

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transitions", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.addHistoryRemovableStateSelector

- Kind: method
- Signature: (self, selector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selector"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.addNavigationTransitionFromParent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "transitionType", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "TransitionType.INTERNAL", 
      "False"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.addState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.addStateConfigurator

- Kind: method
- Signature: (self, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.addTransitionConfigurator

- Kind: method
- Signature: (self, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.backNavigationDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine"
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.findOwningSubtree

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.getEmptyStateInSubtreeOf

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.getNonEmptyEnteredStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "predicate", 
      "onlyLeaves", 
      "withNavigationDescription"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.getRelatedView

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.getStateByCls

- Kind: method
- Signature: (self, cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.getStateByID

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.getStateByViewKey

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81951, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.getStateFromView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.getUntrackedStateFor

- Kind: method
- Signature: (self, scope, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "scope", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.post

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.removeSubtreePrefix

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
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
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.visibleRouteInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine"
}

### resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.visibleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.states.LobbyStateMachine"
}

### resource_well.gui.impl.lobby.feature.states.ProgressionCompletedState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "resource_well.gui.impl.lobby.feature.states.BaseProgressionState"
  ]
}

### resource_well.gui.impl.lobby.feature.states.ProgressionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "resource_well.gui.impl.lobby.feature.states.BaseProgressionState"
  ]
}

### resource_well.gui.impl.lobby.feature.states.SubScopeSubLayerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### resource_well.gui.impl.lobby.feature.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.SubScopeSubLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.SubScopeSubLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.SubScopeSubLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### resource_well.gui.impl.lobby.feature.states.VehiclePreviewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewState"
  ]
}

### resource_well.gui.impl.lobby.feature.states.VehiclePreviewState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.VehiclePreviewState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/states.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.VehiclePreviewState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.VehiclePreviewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/states.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### resource_well.gui.impl.lobby.feature.states.ViewLobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### resource_well.gui.impl.lobby.feature.states.ViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.ViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.ViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.lobby.feature.states.ViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.openInfoPageScreen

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well.gui.impl.lobby.feature.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "machine"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/states.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well.gui.impl.lobby.feature.states.registerTransitions

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "machine"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/states.py", 
    "first_line": 25, 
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

- resource_well.gui.impl.lobby.feature.states.BaseProgressionState — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.BaseProgressionState.getBackNavigationDescription (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.BaseProgressionState — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.BaseProgressionState.getNavigationDescription (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.BaseProgressionState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.states.BaseVehiclePreviewState — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.states.HangarState — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.HangarState.registerStates (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.HangarState — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.HangarState.registerTransitions (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.HangarState — INHERITS → gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine._LobbyStateMachine__findRelevantTransition (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine._getListeners (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine._process (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.addHistoryRemovableStateSelector (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.addNavigationTransitionFromParent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.addState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.addStateConfigurator (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.addTransitionConfigurator (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.configure (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.findOwningSubtree (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.getEmptyStateInSubtreeOf (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.getNonEmptyEnteredStates (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.getRelatedView (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.getStateByCls (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.getStateByID (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.getStateByViewKey (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.getStateFromView (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.getUntrackedStateFor (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.post (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.removeSubtreePrefix (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.start (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.stop (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.backNavigationDescription (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.visibleRouteInfo (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — DECLARES_PROPERTY → resource_well.gui.impl.lobby.feature.states.LobbyStateMachine.visibleState (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — INHERITS → frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.states.LobbyStateMachine — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.states.ProgressionCompletedState — INHERITS → resource_well.gui.impl.lobby.feature.states.BaseProgressionState (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.states.ProgressionState — INHERITS → resource_well.gui.impl.lobby.feature.states.BaseProgressionState (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.states.SubScopeSubLayerState — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.SubScopeSubLayerState — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.SubScopeSubLayerState — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.states.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.states.VehiclePreviewState — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.VehiclePreviewState._getViewLoadCtx (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.VehiclePreviewState — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.VehiclePreviewState.getNavigationDescription (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.VehiclePreviewState — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewState (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.states.ViewLobbyState — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.ViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.ViewLobbyState — DECLARES_METHOD → resource_well.gui.impl.lobby.feature.states.ViewLobbyState._onEntered (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.states.ViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:57Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 54 relationships.

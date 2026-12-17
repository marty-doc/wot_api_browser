# gui.lobby_state_machine.router runtime API

- Module: gui.lobby_state_machine.router
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:32Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### gui.lobby_state_machine.router

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseStateObserver", 
    "EVENT_BUS_SCOPE", 
    "EventsHandler", 
    "LobbyState", 
    "NavigationEvent", 
    "Router", 
    "SubstateRouter", 
    "UntrackedState", 
    "_NAVIGATION_PARAMS_KEY", 
    "_NAVIGATION_ROUTE_KEY", 
    "_logger", 
    "absolute_import", 
    "g_eventBus", 
    "getLobbyStateMachine", 
    "json", 
    "logging", 
    "resLayoutToStateId", 
    "stateIdToResLayout", 
    "typing", 
    "visitor"
  ]
}

### gui.lobby_state_machine.router.BaseStateObserver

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

### gui.lobby_state_machine.router.BaseStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.BaseStateObserver", 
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

### gui.lobby_state_machine.router.BaseStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.BaseStateObserver", 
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

### gui.lobby_state_machine.router.BaseStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.BaseStateObserver", 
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

### gui.lobby_state_machine.router.BaseStateObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.BaseStateObserver", 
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

### gui.lobby_state_machine.router.BaseStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.BaseStateObserver", 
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

### gui.lobby_state_machine.router.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lobby_state_machine.router.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lobby_state_machine.router.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_LobbyState__onWindowStatusChanged", 
    "_LobbyState__shouldDisposeView", 
    "_LobbyState__subscribeToWindowChanges", 
    "_LobbyState__unsubscribeFromWindowChanges", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onViewExternallyDestroyed", 
    "addGuardTransition", 
    "addNavigationTransition", 
    "compareParams", 
    "getBackNavigationDescription", 
    "getMachine", 
    "getNavigationDescription", 
    "getViewKey", 
    "goBack", 
    "goTo", 
    "makeTransition", 
    "parentOf", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gui.lobby_state_machine.router.LobbyState._LobbyState__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueWindowId, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueWindowId", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState._LobbyState__shouldDisposeView

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState._LobbyState__subscribeToWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState._onViewExternallyDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState.addGuardTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "targetViewState", 
      "condition", 
      "transitionType", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "TransitionType.INTERNAL", 
      "False"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState.addNavigationTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "targetViewState", 
      "transitionType", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "TransitionType.INTERNAL", 
      "False"
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "params", 
      "otherParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState.goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState.goTo

- Kind: method
- Signature: (cls, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.lobby_state_machine.router.LobbyState.makeTransition

- Kind: method
- Signature: (self, transitionType, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transitionType", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState.parentOf

- Kind: method
- Signature: (cls, childStateCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "childStateCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.LobbyState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.NavigationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent", 
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

### gui.lobby_state_machine.router.Router

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_Router__navigateBack", 
    "_Router__navigateTo", 
    "_Router__updateModel", 
    "_decodeJsonParams", 
    "_decodeStateId", 
    "_encodeParams", 
    "_encodeRoute", 
    "_getEvents", 
    "fini", 
    "init", 
    "routePrefix", 
    "setRoute"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.lobby_state_machine.router.Router._Router__navigateBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.Router", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.Router._Router__navigateTo

- Kind: method
- Signature: (self, navigationInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.Router", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "navigationInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.Router._Router__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.Router", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.Router._decodeJsonParams

- Kind: method
- Signature: (self, jsonParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.Router", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "jsonParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.Router._decodeStateId

- Kind: method
- Signature: (self, route)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.Router", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "route"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.Router._encodeParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.Router", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.Router._encodeRoute

- Kind: method
- Signature: (self, stateId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.Router", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.Router._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.Router", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.Router.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.Router", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.Router.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.Router", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.Router.routePrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.router.Router"
}

### gui.lobby_state_machine.router.Router.setRoute

- Kind: method
- Signature: (self, stateId, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.Router", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateId", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.SubstateRouter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.lobby_state_machine.router.SubstateRouter.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.SubstateRouter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.SubstateRouter.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.SubstateRouter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.SubstateRouter.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.SubstateRouter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.SubstateRouter.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.SubstateRouter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/router.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.UntrackedState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LOAD_PARAMS_KEY", 
    "_onEntered", 
    "_onExited", 
    "getParamsExitedWith", 
    "getViewKey", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.lobby_state_machine.router.UntrackedState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.UntrackedState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.UntrackedState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.UntrackedState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.UntrackedState.getParamsExitedWith

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.UntrackedState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.UntrackedState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.UntrackedState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.UntrackedState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.router.UntrackedState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router._NAVIGATION_PARAMS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.lobby_state_machine.router._NAVIGATION_ROUTE_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.lobby_state_machine.router._logger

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

### gui.lobby_state_machine.router.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.resLayoutToStateId

- Kind: function
- Signature: (resLayout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "resLayout"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/resource_mapping.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.router.stateIdToResLayout

- Kind: function
- Signature: (stateId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "stateId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/resource_mapping.py", 
    "first_line": 47, 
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

- gui.lobby_state_machine.router.BaseStateObserver — DECLARES_METHOD → gui.lobby_state_machine.router.BaseStateObserver.clear (Runtime class dictionary)
- gui.lobby_state_machine.router.BaseStateObserver — DECLARES_METHOD → gui.lobby_state_machine.router.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.lobby_state_machine.router.BaseStateObserver — DECLARES_METHOD → gui.lobby_state_machine.router.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.lobby_state_machine.router.BaseStateObserver — DECLARES_METHOD → gui.lobby_state_machine.router.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.lobby_state_machine.router.BaseStateObserver — DECLARES_METHOD → gui.lobby_state_machine.router.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.lobby_state_machine.router.BaseStateObserver — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.router.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.router.EventsHandler — DECLARES_METHOD → gui.lobby_state_machine.router.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.lobby_state_machine.router.EventsHandler — DECLARES_METHOD → gui.lobby_state_machine.router.EventsHandler._getEvents (Runtime class dictionary)
- gui.lobby_state_machine.router.EventsHandler — DECLARES_METHOD → gui.lobby_state_machine.router.EventsHandler._getListeners (Runtime class dictionary)
- gui.lobby_state_machine.router.EventsHandler — DECLARES_METHOD → gui.lobby_state_machine.router.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.lobby_state_machine.router.EventsHandler — DECLARES_METHOD → gui.lobby_state_machine.router.EventsHandler._subscribe (Runtime class dictionary)
- gui.lobby_state_machine.router.EventsHandler — DECLARES_METHOD → gui.lobby_state_machine.router.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.lobby_state_machine.router.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState.compareParams (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState.getMachine (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState.getViewKey (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState.goBack (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState.goTo (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState.makeTransition (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState.parentOf (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.router.LobbyState.serializeParams (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.lobby_state_machine.router.NavigationEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.lobby_state_machine.router.NavigationEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.router.Router — DECLARES_METHOD → gui.lobby_state_machine.router.Router._Router__navigateBack (Runtime class dictionary)
- gui.lobby_state_machine.router.Router — DECLARES_METHOD → gui.lobby_state_machine.router.Router._Router__navigateTo (Runtime class dictionary)
- gui.lobby_state_machine.router.Router — DECLARES_METHOD → gui.lobby_state_machine.router.Router._Router__updateModel (Runtime class dictionary)
- gui.lobby_state_machine.router.Router — DECLARES_METHOD → gui.lobby_state_machine.router.Router._decodeJsonParams (Runtime class dictionary)
- gui.lobby_state_machine.router.Router — DECLARES_METHOD → gui.lobby_state_machine.router.Router._decodeStateId (Runtime class dictionary)
- gui.lobby_state_machine.router.Router — DECLARES_METHOD → gui.lobby_state_machine.router.Router._encodeParams (Runtime class dictionary)
- gui.lobby_state_machine.router.Router — DECLARES_METHOD → gui.lobby_state_machine.router.Router._encodeRoute (Runtime class dictionary)
- gui.lobby_state_machine.router.Router — DECLARES_METHOD → gui.lobby_state_machine.router.Router._getEvents (Runtime class dictionary)
- gui.lobby_state_machine.router.Router — DECLARES_METHOD → gui.lobby_state_machine.router.Router.fini (Runtime class dictionary)
- gui.lobby_state_machine.router.Router — DECLARES_METHOD → gui.lobby_state_machine.router.Router.init (Runtime class dictionary)
- gui.lobby_state_machine.router.Router — DECLARES_METHOD → gui.lobby_state_machine.router.Router.setRoute (Runtime class dictionary)
- gui.lobby_state_machine.router.Router — DECLARES_PROPERTY → gui.lobby_state_machine.router.Router.routePrefix (Runtime property descriptor)
- gui.lobby_state_machine.router.Router — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.lobby_state_machine.router.SubstateRouter — DECLARES_METHOD → gui.lobby_state_machine.router.SubstateRouter.fini (Runtime class dictionary)
- gui.lobby_state_machine.router.SubstateRouter — DECLARES_METHOD → gui.lobby_state_machine.router.SubstateRouter.init (Runtime class dictionary)
- gui.lobby_state_machine.router.SubstateRouter — DECLARES_METHOD → gui.lobby_state_machine.router.SubstateRouter.isObservingState (Runtime class dictionary)
- gui.lobby_state_machine.router.SubstateRouter — DECLARES_METHOD → gui.lobby_state_machine.router.SubstateRouter.onEnterState (Runtime class dictionary)
- gui.lobby_state_machine.router.SubstateRouter — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.lobby_state_machine.router.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.router.UntrackedState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.router.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.router.UntrackedState._onExited (Runtime class dictionary)
- gui.lobby_state_machine.router.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.router.UntrackedState.getParamsExitedWith (Runtime class dictionary)
- gui.lobby_state_machine.router.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.router.UntrackedState.getViewKey (Runtime class dictionary)
- gui.lobby_state_machine.router.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.router.UntrackedState.serializeParams (Runtime class dictionary)
- gui.lobby_state_machine.router.UntrackedState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.router — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.lobby_state_machine.router — IMPORTS → frameworks_common.state_machine.visitor (Runtime module namespace reference)
- gui.lobby_state_machine.router — IMPORTS → json (Runtime module namespace reference)
- gui.lobby_state_machine.router — IMPORTS → logging (Runtime module namespace reference)
- gui.lobby_state_machine.router — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:32Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 66 relationships.

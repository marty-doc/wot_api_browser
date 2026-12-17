# gui.lobby_state_machine.lobby_state_machine runtime API

- Module: gui.lobby_state_machine.lobby_state_machine
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:29Z
- Symbols: 252
- Resources: 0

## Runtime symbols

### gui.lobby_state_machine.lobby_state_machine

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "BackNavigationEvent", 
    "EVENT_BUS_SCOPE", 
    "EmptyState", 
    "Event", 
    "EventManager", 
    "EventsHandler", 
    "GuardTransition", 
    "IGuiLoader", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateMachine", 
    "NavigationEvent", 
    "NavigationTransition", 
    "NodeError", 
    "ScopeTemplates", 
    "SimpleScope", 
    "State", 
    "StateFlags", 
    "StateMachine", 
    "StateMachineError", 
    "SubScopeSubLayerState", 
    "SubScopeTopLayerState", 
    "TopScopeTopLayerState", 
    "TransitionError", 
    "TransitionType", 
    "UntrackedState", 
    "VisibleRouteInfo", 
    "WeakMethodProxy", 
    "WindowLayer", 
    "WulfPackageLayoutAdapter", 
    "_BackNavigationEvent", 
    "_BackNavigationGeneratedNavigationEvent", 
    "_NonViewClosingBackNavigationEvent", 
    "_RecordedStates", 
    "_StateClosingObserver", 
    "_StopEvent", 
    "_SubScopeState", 
    "_SubScopeSubLayerEmptyState", 
    "_SubScopeSubLayerFinalState", 
    "_SubScopeTopLayerEmptyState", 
    "_TopScopeState", 
    "_TopScopeTopLayerEmptyState", 
    "_ViewKillingObserver", 
    "_getInitialLeaf", 
    "_logger", 
    "absolute_import", 
    "buildSerializedParamsTopDown", 
    "compareViewKeys", 
    "dependency", 
    "deprecated", 
    "deque", 
    "first", 
    "getNavigationDescriptionSafe", 
    "isDescendantOf", 
    "itervalues", 
    "logging", 
    "typing"
  ]
}

### gui.lobby_state_machine.lobby_state_machine.BackNavigationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.lobby_state_machine.lobby_state_machine.EVENT_BUS_SCOPE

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

### gui.lobby_state_machine.lobby_state_machine.EmptyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.lobby_state_machine.lobby_state_machine.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.lobby_state_machine.lobby_state_machine.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lobby_state_machine.lobby_state_machine.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.EventManager"
}

### gui.lobby_state_machine.lobby_state_machine.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.EventsHandler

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

### gui.lobby_state_machine.lobby_state_machine.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.EventsHandler", 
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

### gui.lobby_state_machine.lobby_state_machine.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.EventsHandler", 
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

### gui.lobby_state_machine.lobby_state_machine.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.EventsHandler", 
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

### gui.lobby_state_machine.lobby_state_machine.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.EventsHandler", 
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

### gui.lobby_state_machine.lobby_state_machine.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.EventsHandler", 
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

### gui.lobby_state_machine.lobby_state_machine.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.EventsHandler", 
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

### gui.lobby_state_machine.lobby_state_machine.GuardTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.ConditionalTransition"
  ]
}

### gui.lobby_state_machine.lobby_state_machine.GuardTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.GuardTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/transitions.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.GuardTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.GuardTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/transitions.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

### gui.lobby_state_machine.lobby_state_machine.LobbyState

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

### gui.lobby_state_machine.lobby_state_machine.LobbyState._LobbyState__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueWindowId, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState._LobbyState__shouldDisposeView

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState._LobbyState__subscribeToWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState._onViewExternallyDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState.addGuardTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState.addNavigationTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState.goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState.goTo

- Kind: method
- Signature: (cls, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState.makeTransition

- Kind: method
- Signature: (self, transitionType, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState.parentOf

- Kind: method
- Signature: (cls, childStateCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateDescription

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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine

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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__findRelevantTransition

- Kind: method
- Signature: (self, transitions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._process

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addHistoryRemovableStateSelector

- Kind: method
- Signature: (self, selector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addNavigationTransitionFromParent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addStateConfigurator

- Kind: method
- Signature: (self, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addTransitionConfigurator

- Kind: method
- Signature: (self, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.backNavigationDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.findOwningSubtree

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getEmptyStateInSubtreeOf

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getNonEmptyEnteredStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getRelatedView

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getStateByCls

- Kind: method
- Signature: (self, cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getStateByID

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getStateByViewKey

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getStateFromView

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getUntrackedStateFor

- Kind: method
- Signature: (self, scope, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.post

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.removeSubtreePrefix

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.visibleRouteInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.visibleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

### gui.lobby_state_machine.lobby_state_machine.NavigationEvent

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

### gui.lobby_state_machine.lobby_state_machine.NavigationTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

### gui.lobby_state_machine.lobby_state_machine.NavigationTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.NavigationTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/transitions.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.NavigationTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.NavigationTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/transitions.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.NodeError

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

### gui.lobby_state_machine.lobby_state_machine.SimpleScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SimpleScope__dependencedScopes", 
    "_SimpleScope__parentScope", 
    "_SimpleScope__scopeType", 
    "_setParentScope", 
    "addDependencedScope", 
    "getRecommendedScopeData", 
    "getScopeType", 
    "isInScope", 
    "isOwnerFor", 
    "searchOwnersFor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lobby_state_machine.lobby_state_machine.SimpleScope._setParentScope

- Kind: method
- Signature: (self, parentScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SimpleScope", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parentScope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeTemplates.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.SimpleScope.addDependencedScope

- Kind: method
- Signature: (self, simpleScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SimpleScope", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "simpleScope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeTemplates.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.SimpleScope.getRecommendedScopeData

- Kind: method
- Signature: (self, currentScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SimpleScope", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentScope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeTemplates.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.SimpleScope.getScopeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SimpleScope", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeTemplates.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.SimpleScope.isInScope

- Kind: method
- Signature: (self, scopeType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SimpleScope", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scopeType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeTemplates.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.SimpleScope.isOwnerFor

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SimpleScope", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeTemplates.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.SimpleScope.searchOwnersFor

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SimpleScope", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/ScopeTemplates.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.State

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

### gui.lobby_state_machine.lobby_state_machine.State._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.addChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.addChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.addTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.enter

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.getChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.getEnteredChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.getHistoryStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.getInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.getRecursiveChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.getTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.isAtomic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.isEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.isFinal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.isHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.isParallel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.isSingular

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.removeChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.removeChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.State.removeTransition

- Kind: method
- Signature: (self, transition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State", 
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

### gui.lobby_state_machine.lobby_state_machine.StateFlags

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

### gui.lobby_state_machine.lobby_state_machine.StateMachine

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

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__acollect

- Kind: method
- Signature: (self, state, root, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__collect

- Kind: method
- Signature: (self, transition, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__dcollect

- Kind: method
- Signature: (self, state, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__enter

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__execute

- Kind: method
- Signature: (self, states, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__exit

- Kind: method
- Signature: (self, transitions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__notify

- Kind: method
- Signature: (self, states, flag, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__pcollect

- Kind: method
- Signature: (self, state, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__restore

- Kind: method
- Signature: (self, history, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__select

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__tick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine._process

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine.addState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine.connect

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine.disconnect

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine.getStateByID

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine.isRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine.isStateEntered

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine.post

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine.removeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine", 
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

### gui.lobby_state_machine.lobby_state_machine.StateMachineError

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

### gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState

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

### gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState", 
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

### gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState", 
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

### gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState", 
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

### gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState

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
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState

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
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.TransitionError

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

### gui.lobby_state_machine.lobby_state_machine.TransitionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.lobby_state_machine.lobby_state_machine.UntrackedState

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

### gui.lobby_state_machine.lobby_state_machine.UntrackedState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.UntrackedState", 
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

### gui.lobby_state_machine.lobby_state_machine.UntrackedState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.UntrackedState", 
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

### gui.lobby_state_machine.lobby_state_machine.UntrackedState.getParamsExitedWith

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.UntrackedState", 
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

### gui.lobby_state_machine.lobby_state_machine.UntrackedState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.UntrackedState", 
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

### gui.lobby_state_machine.lobby_state_machine.UntrackedState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.UntrackedState", 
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

### gui.lobby_state_machine.lobby_state_machine.VisibleRouteInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lobby_state_machine.lobby_state_machine.WeakMethodProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lobby_state_machine.lobby_state_machine.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_WulfPackageLayoutAdapter__app", 
    "_WulfPackageLayoutAdapter__eManager", 
    "_WulfPackageLayoutAdapter__isDestroyed", 
    "_WulfPackageLayoutAdapter__key", 
    "_WulfPackageLayoutAdapter__loadID", 
    "_WulfPackageLayoutAdapter__onShowingStatusChanged", 
    "_WulfPackageLayoutAdapter__onStatusChanged", 
    "_WulfPackageLayoutAdapter__onViewLoaded", 
    "_WulfPackageLayoutAdapter__scope", 
    "_WulfPackageLayoutAdapter__settings", 
    "_WulfPackageLayoutAdapter__sfWindow", 
    "_WulfPackageLayoutAdapter__window", 
    "_WulfPackageLayoutAdapter__windowLoad", 
    "alias", 
    "content", 
    "create", 
    "destroy", 
    "getAlias", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "initWindow", 
    "isCreated", 
    "isDisposed", 
    "isViewModal", 
    "key", 
    "layer", 
    "load", 
    "onCreated", 
    "onDispose", 
    "onDisposed", 
    "onWulfViewLoadError", 
    "onWulfViewLoaded", 
    "setEnvironment", 
    "setParentWindow", 
    "setSettings", 
    "setUniqueName", 
    "settings", 
    "shoudBeWrapped", 
    "uiImpl", 
    "uniqueName", 
    "validate", 
    "viewScope"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onShowingStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onViewLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__windowLoad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.getSubContainersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.initWindow

- Kind: method
- Signature: (self, windowClass, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "windowClass"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.isCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.isDisposed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.isViewModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.setEnvironment

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "app"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.setParentWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.setUniqueName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.shoudBeWrapped

- Kind: method
- Signature: (cls, windowClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "windowClass"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.validate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/wulf_adapter.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.viewScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

### gui.lobby_state_machine.lobby_state_machine._BackNavigationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.lobby_state_machine.lobby_state_machine._BackNavigationGeneratedNavigationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events.NavigationEvent"
  ]
}

### gui.lobby_state_machine.lobby_state_machine._NonViewClosingBackNavigationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.lobby_state_machine.events._BackNavigationEvent"
  ]
}

### gui.lobby_state_machine.lobby_state_machine._RecordedStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_RecordedStates__onWindowStatusChanged", 
    "_getEvents", 
    "clear", 
    "clearCycles", 
    "contains", 
    "getStateWithParamStack", 
    "hasEntries", 
    "peek", 
    "pop", 
    "push", 
    "pushRecordedTransitionSource"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.lobby_state_machine.lobby_state_machine._RecordedStates._RecordedStates__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueWindowId, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueWindowId", 
      "status"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/recorded_states.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._RecordedStates._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/recorded_states.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._RecordedStates.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/recorded_states.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._RecordedStates.clearCycles

- Kind: method
- Signature: (self, lsm, state, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "lsm", 
      "state", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/recorded_states.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._RecordedStates.contains

- Kind: method
- Signature: (self, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "predicate"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/recorded_states.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._RecordedStates.getStateWithParamStack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/recorded_states.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._RecordedStates.hasEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/recorded_states.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._RecordedStates.peek

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/recorded_states.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._RecordedStates.pop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/recorded_states.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._RecordedStates.push

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/lobby_state_machine/recorded_states.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._RecordedStates.pushRecordedTransitionSource

- Kind: method
- Signature: (self, transition, isTransitioningByBackNavigation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transition", 
      "isTransitioningByBackNavigation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/recorded_states.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._StateClosingObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onStateChanged"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.lobby_state_machine.lobby_state_machine._StateClosingObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._StateClosingObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/observers.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._StateClosingObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._StateClosingObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/observers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._StateClosingObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._StateClosingObserver", 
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
    "filename": "scripts/client/gui/lobby_state_machine/observers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._StopEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events.NavigationEvent"
  ]
}

### gui.lobby_state_machine.lobby_state_machine._SubScopeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerEmptyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.EmptyState"
  ]
}

### gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerEmptyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerEmptyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "_onViewExternallyDestroyed"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState._onViewExternallyDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._SubScopeTopLayerEmptyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.EmptyState"
  ]
}

### gui.lobby_state_machine.lobby_state_machine._TopScopeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "SCOPE", 
    "STATE_ID", 
    "_Node__counter"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.lobby_state_machine.lobby_state_machine._TopScopeTopLayerEmptyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.EmptyState"
  ]
}

### gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ViewKillingObserver__visibleRouteChanged", 
    "_ViewKillingObserver__windowsWithViewKeys", 
    "clear", 
    "destroyViewsOfExitedStates", 
    "isObservingState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver._ViewKillingObserver__visibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/observers.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver._ViewKillingObserver__windowsWithViewKeys

- Kind: method
- Signature: (self, viewKeys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewKeys"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/observers.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/observers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver.destroyViewsOfExitedStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/observers.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/observers.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/observers.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._getInitialLeaf

- Kind: function
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/lobby_state_machine.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine._logger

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

### gui.lobby_state_machine.lobby_state_machine.buildSerializedParamsTopDown

- Kind: function
- Signature: (sourceState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "sourceState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/recorded_states.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.compareViewKeys

- Kind: function
- Signature: (view, stateViewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "view", 
      "stateViewKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.deprecated

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 81923, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.deque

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

### gui.lobby_state_machine.lobby_state_machine.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.getNavigationDescriptionSafe

- Kind: function
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.isDescendantOf

- Kind: function
- Signature: (node, ancestor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "node", 
      "ancestor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/visitor.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.lobby_state_machine.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.lobby_state_machine.lobby_state_machine.BackNavigationEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.EmptyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.EventManager — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.EventManager.clear (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.EventManager — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.EventManager.register (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.EventManager — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.EventManager.hasAnyListener (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.EventsHandler — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.EventsHandler — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.EventsHandler._getEvents (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.EventsHandler — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.EventsHandler._getListeners (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.EventsHandler — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.EventsHandler — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.EventsHandler._subscribe (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.EventsHandler — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.Event — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.Event.clear (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.GuardTransition — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.GuardTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.GuardTransition — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.GuardTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.GuardTransition — INHERITS → gui.lobby_state_machine.transitions.ConditionalTransition (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.IGuiLoader.fini (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.IGuiLoader.init (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.IGuiLoader.formatters (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.IGuiLoader.scale (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.IGuiLoader.tutorial (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__findRelevantTransition (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._getListeners (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._process (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addHistoryRemovableStateSelector (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addNavigationTransitionFromParent (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addState (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addStateConfigurator (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addTransitionConfigurator (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.configure (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.findOwningSubtree (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getEmptyStateInSubtreeOf (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getNonEmptyEnteredStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getRelatedView (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getStateByCls (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getStateByID (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getStateByViewKey (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getStateFromView (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getUntrackedStateFor (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.post (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.removeSubtreePrefix (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.start (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.stop (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.backNavigationDescription (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.visibleRouteInfo (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.visibleState (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — INHERITS → frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState.compareParams (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState.getMachine (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState.getViewKey (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState.goBack (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState.goTo (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState.makeTransition (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState.parentOf (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.LobbyState.serializeParams (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.NavigationEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.NavigationEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.NavigationTransition — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.NavigationTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.NavigationTransition — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.NavigationTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.NavigationTransition — INHERITS → frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.NodeError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.SimpleScope — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.SimpleScope._setParentScope (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SimpleScope — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.SimpleScope.addDependencedScope (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SimpleScope — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.SimpleScope.getRecommendedScopeData (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SimpleScope — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.SimpleScope.getScopeType (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SimpleScope — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.SimpleScope.isInScope (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SimpleScope — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.SimpleScope.isOwnerFor (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SimpleScope — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.SimpleScope.searchOwnersFor (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SimpleScope — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.StateMachineError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__acollect (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__collect (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__dcollect (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__enter (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__execute (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__exit (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__notify (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__pcollect (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__restore (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__select (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__tick (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine._process (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine.addState (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine.connect (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine.disconnect (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine.getStateByID (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine.isMachine (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine.isRunning (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine.isStateEntered (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine.post (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine.removeState (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine.start (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.StateMachine.stop (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State._onExited (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.addChild (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.addChildState (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.addTransition (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.clear (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.configure (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.enter (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.exit (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.getChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.getEnteredChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.getFlags (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.getHistoryStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.getInitial (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.getMachine (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.getRecursiveChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.getStateID (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.getTransitions (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.isAtomic (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.isCompound (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.isEntered (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.isFinal (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.isHistory (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.isInitial (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.isMachine (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.isParallel (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.isSingular (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.removeChild (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.removeChildState (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.State.removeTransition (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State — INHERITS → frameworks_common.state_machine.node.Node (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.TransitionError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.TransitionType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.UntrackedState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.UntrackedState._onExited (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.UntrackedState.getParamsExitedWith (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.UntrackedState.getViewKey (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.UntrackedState.serializeParams (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.UntrackedState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.VisibleRouteInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onShowingStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onViewLoaded (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__windowLoad (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.create (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.destroy (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.getAlias (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.getCurrentScope (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.getParentWindow (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.getSubContainersSettings (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.initWindow (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.isCreated (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.isDisposed (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.isViewModal (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.load (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.setEnvironment (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.setParentWindow (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.setSettings (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.setUniqueName (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.shoudBeWrapped (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.validate (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.alias (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.content (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.key (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.layer (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.settings (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.uiImpl (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.uniqueName (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.viewScope (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._BackNavigationEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._BackNavigationGeneratedNavigationEvent — INHERITS → gui.shared.events.NavigationEvent (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._NonViewClosingBackNavigationEvent — INHERITS → gui.lobby_state_machine.events._BackNavigationEvent (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._RecordedStates._RecordedStates__onWindowStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._RecordedStates._getEvents (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._RecordedStates.clear (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._RecordedStates.clearCycles (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._RecordedStates.contains (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._RecordedStates.getStateWithParamStack (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._RecordedStates.hasEntries (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._RecordedStates.peek (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._RecordedStates.pop (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._RecordedStates.push (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._RecordedStates.pushRecordedTransitionSource (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._StateClosingObserver — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._StateClosingObserver.clear (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._StateClosingObserver — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._StateClosingObserver.isObservingState (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._StateClosingObserver — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._StateClosingObserver.onStateChanged (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._StateClosingObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._StopEvent — INHERITS → gui.shared.events.NavigationEvent (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._SubScopeState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerEmptyState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerEmptyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerEmptyState — INHERITS → gui.lobby_state_machine.states.EmptyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState._onExited (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._SubScopeTopLayerEmptyState — INHERITS → gui.lobby_state_machine.states.EmptyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._TopScopeState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._TopScopeTopLayerEmptyState — INHERITS → gui.lobby_state_machine.states.EmptyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver._ViewKillingObserver__visibleRouteChanged (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver._ViewKillingObserver__windowsWithViewKeys (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver.clear (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver.destroyViewsOfExitedStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver.isObservingState (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver — DECLARES_METHOD → gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver.onExitState (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.lobby_state_machine.lobby_state_machine — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.lobby_state_machine.lobby_state_machine — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.lobby_state_machine.lobby_state_machine — IMPORTS → logging (Runtime module namespace reference)
- gui.lobby_state_machine.lobby_state_machine — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:29Z | runtime_introspection | Read-only REPL inventory: 252 symbols and 249 relationships.

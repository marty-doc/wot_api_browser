# gui.lobby_state_machine.states runtime API

- Module: gui.lobby_state_machine.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:33Z
- Symbols: 207
- Resources: 0

## Runtime symbols

### gui.lobby_state_machine.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "EMPTY_STATE_ID_ENDING", 
    "EVENT_BUS_SCOPE", 
    "EmptyState", 
    "GuardTransition", 
    "GuiImplViewLoadParams", 
    "GuiImplViewLobbyState", 
    "IGuiLoader", 
    "IntEnum", 
    "LoadGuiImplViewEvent", 
    "LoadViewEvent", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "NavigationEvent", 
    "NavigationTransition", 
    "R", 
    "SFViewLoadParams", 
    "SFViewLobbyState", 
    "ScopeTemplates", 
    "SimpleScope", 
    "State", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "SubScopeTopLayerState", 
    "TopScopeTopLayerState", 
    "TransitionType", 
    "UNTRACKED_STATE_ID_ENDING", 
    "UntrackedState", 
    "View", 
    "ViewLobbyState", 
    "WeakMethodProxy", 
    "WindowStatus", 
    "WulfPackageLayoutAdapter", 
    "_BackNavigationEvent", 
    "_NonViewClosingBackNavigationEvent", 
    "_StopTransition", 
    "_SubScopeState", 
    "_SubScopeSubLayerEmptyState", 
    "_SubScopeSubLayerFinalState", 
    "_SubScopeSubLayerUntrackedState", 
    "_SubScopeTopLayerEmptyState", 
    "_SubScopeTopLayerUntrackedState", 
    "_TopScopeState", 
    "_TopScopeTopLayerEmptyState", 
    "_TopScopeTopLayerUntrackedState", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "compareViewKeys", 
    "dependency", 
    "g_eventBus", 
    "getLCA", 
    "getNavigationDescriptionSafe", 
    "isDescendantOf", 
    "isHangarState", 
    "isInHangarState", 
    "itertools", 
    "logging", 
    "typing", 
    "weakref"
  ]
}

### gui.lobby_state_machine.states.EMPTY_STATE_ID_ENDING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.lobby_state_machine.states.EVENT_BUS_SCOPE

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

### gui.lobby_state_machine.states.EmptyState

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

### gui.lobby_state_machine.states.GuardTransition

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

### gui.lobby_state_machine.states.GuardTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.GuardTransition", 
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

### gui.lobby_state_machine.states.GuardTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.GuardTransition", 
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

### gui.lobby_state_machine.states.GuiImplViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_GuiImplViewLoadParams__scope", 
    "_GuiImplViewLoadParams__viewClass", 
    "scope", 
    "uiImpl", 
    "viewClass"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.lobby_state_machine.states.GuiImplViewLoadParams.scope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.GuiImplViewLoadParams"
}

### gui.lobby_state_machine.states.GuiImplViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.GuiImplViewLoadParams"
}

### gui.lobby_state_machine.states.GuiImplViewLoadParams.viewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.GuiImplViewLoadParams"
}

### gui.lobby_state_machine.states.GuiImplViewLobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_focusView", 
    "_getViewLoadCtx", 
    "_getViewLoadParams", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.lobby_state_machine.states.GuiImplViewLobbyState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "view", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.GuiImplViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.GuiImplViewLobbyState._getViewLoadParams

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.GuiImplViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.IGuiLoader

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

### gui.lobby_state_machine.states.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

### gui.lobby_state_machine.states.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader", 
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

### gui.lobby_state_machine.states.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

### gui.lobby_state_machine.states.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader", 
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

### gui.lobby_state_machine.states.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

### gui.lobby_state_machine.states.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

### gui.lobby_state_machine.states.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

### gui.lobby_state_machine.states.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

### gui.lobby_state_machine.states.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

### gui.lobby_state_machine.states.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

### gui.lobby_state_machine.states.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

### gui.lobby_state_machine.states.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### gui.lobby_state_machine.states.LoadGuiImplViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.lobby_state_machine.states.LoadViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.lobby_state_machine.states.LobbyState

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

### gui.lobby_state_machine.states.LobbyState._LobbyState__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueWindowId, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState._LobbyState__shouldDisposeView

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState._LobbyState__subscribeToWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState._onViewExternallyDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState.addGuardTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState.addNavigationTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState.goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState.goTo

- Kind: method
- Signature: (cls, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState.makeTransition

- Kind: method
- Signature: (self, transitionType, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState.parentOf

- Kind: method
- Signature: (cls, childStateCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.LobbyState", 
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

### gui.lobby_state_machine.states.LobbyStateDescription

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

### gui.lobby_state_machine.states.LobbyStateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "HANGAR", 
    "MAX", 
    "POST_BATTLE_RESULTS"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.StateFlags"
  ]
}

### gui.lobby_state_machine.states.NavigationEvent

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

### gui.lobby_state_machine.states.NavigationTransition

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

### gui.lobby_state_machine.states.NavigationTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.NavigationTransition", 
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

### gui.lobby_state_machine.states.NavigationTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.NavigationTransition", 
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

### gui.lobby_state_machine.states.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.lobby_state_machine.states.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.SFViewLoadParams"
}

### gui.lobby_state_machine.states.SFViewLobbyState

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

### gui.lobby_state_machine.states.SFViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.SFViewLobbyState", 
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

### gui.lobby_state_machine.states.SFViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.SFViewLobbyState", 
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

### gui.lobby_state_machine.states.SimpleScope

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

### gui.lobby_state_machine.states.SimpleScope._setParentScope

- Kind: method
- Signature: (self, parentScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.SimpleScope", 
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

### gui.lobby_state_machine.states.SimpleScope.addDependencedScope

- Kind: method
- Signature: (self, simpleScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.SimpleScope", 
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

### gui.lobby_state_machine.states.SimpleScope.getRecommendedScopeData

- Kind: method
- Signature: (self, currentScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.SimpleScope", 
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

### gui.lobby_state_machine.states.SimpleScope.getScopeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.SimpleScope", 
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

### gui.lobby_state_machine.states.SimpleScope.isInScope

- Kind: method
- Signature: (self, scopeType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.SimpleScope", 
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

### gui.lobby_state_machine.states.SimpleScope.isOwnerFor

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.SimpleScope", 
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

### gui.lobby_state_machine.states.SimpleScope.searchOwnersFor

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.SimpleScope", 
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

### gui.lobby_state_machine.states.State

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

### gui.lobby_state_machine.states.State._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.addChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.addChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.addTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.enter

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.getChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.getEnteredChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.getHistoryStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.getInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.getRecursiveChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.getTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.isAtomic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.isEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.isFinal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.isHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.isParallel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.isSingular

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.removeChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.removeChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.State.removeTransition

- Kind: method
- Signature: (self, transition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.State", 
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

### gui.lobby_state_machine.states.StateFlags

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

### gui.lobby_state_machine.states.SubScopeSubLayerState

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

### gui.lobby_state_machine.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.SubScopeSubLayerState", 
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

### gui.lobby_state_machine.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.SubScopeSubLayerState", 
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

### gui.lobby_state_machine.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.SubScopeSubLayerState", 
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

### gui.lobby_state_machine.states.SubScopeTopLayerState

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

### gui.lobby_state_machine.states.SubScopeTopLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.SubScopeTopLayerState", 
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

### gui.lobby_state_machine.states.SubScopeTopLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.SubScopeTopLayerState", 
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

### gui.lobby_state_machine.states.TopScopeTopLayerState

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

### gui.lobby_state_machine.states.TopScopeTopLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.TopScopeTopLayerState", 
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

### gui.lobby_state_machine.states.TopScopeTopLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.TopScopeTopLayerState", 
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

### gui.lobby_state_machine.states.TransitionType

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

### gui.lobby_state_machine.states.UNTRACKED_STATE_ID_ENDING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.lobby_state_machine.states.UntrackedState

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

### gui.lobby_state_machine.states.UntrackedState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.UntrackedState", 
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

### gui.lobby_state_machine.states.UntrackedState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.UntrackedState", 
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

### gui.lobby_state_machine.states.UntrackedState.getParamsExitedWith

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.UntrackedState", 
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

### gui.lobby_state_machine.states.UntrackedState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.UntrackedState", 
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

### gui.lobby_state_machine.states.UntrackedState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.UntrackedState", 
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

### gui.lobby_state_machine.states.View

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__tutorialLoader", 
    "_destroy", 
    "_populate", 
    "alias", 
    "canBeClosed", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "getUniqueName", 
    "initSoundManager", 
    "isViewModal", 
    "isVisible", 
    "key", 
    "layer", 
    "onFocusIn", 
    "setCurrentScope", 
    "setParentWindow", 
    "setSettings", 
    "setUniqueName", 
    "settings", 
    "setupContextHints", 
    "soundManager", 
    "uiImpl", 
    "uniqueName", 
    "viewScope"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta", 
    "gui.Scaleform.framework.entities.view_interface.ViewInterface"
  ]
}

### gui.lobby_state_machine.states.View._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.View._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.View.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.View"
}

### gui.lobby_state_machine.states.View.canBeClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.View.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.View.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.View.getSubContainersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.View.getUniqueName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.View.initSoundManager

- Kind: method
- Signature: (self, soundSpace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundSpace"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.View.isViewModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.View.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.View", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.View.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.View"
}

### gui.lobby_state_machine.states.View.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.View"
}

### gui.lobby_state_machine.states.View.onFocusIn

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.View.setCurrentScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.View.setParentWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.View.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.View.setUniqueName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.View", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.View.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.View"
}

### gui.lobby_state_machine.states.View.setupContextHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.View", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hintID", 
      "hintsArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/View.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.View.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.View"
}

### gui.lobby_state_machine.states.View.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.View"
}

### gui.lobby_state_machine.states.View.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.View"
}

### gui.lobby_state_machine.states.View.viewScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.View"
}

### gui.lobby_state_machine.states.ViewLobbyState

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

### gui.lobby_state_machine.states.ViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.ViewLobbyState", 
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

### gui.lobby_state_machine.states.ViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.ViewLobbyState", 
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

### gui.lobby_state_machine.states.WeakMethodProxy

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

### gui.lobby_state_machine.states.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter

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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onShowingStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onStatusChanged

- Kind: method
- Signature: (self, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onViewLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__windowLoad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.getSubContainersSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.initWindow

- Kind: method
- Signature: (self, windowClass, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.isCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.isDisposed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.isViewModal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.layer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.setEnvironment

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.setParentWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.setUniqueName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.shoudBeWrapped

- Kind: method
- Signature: (cls, windowClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.validate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter", 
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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.viewScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

### gui.lobby_state_machine.states._BackNavigationEvent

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

### gui.lobby_state_machine.states._NonViewClosingBackNavigationEvent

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

### gui.lobby_state_machine.states._StopTransition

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
    "gui.lobby_state_machine.transitions.NavigationTransition"
  ]
}

### gui.lobby_state_machine.states._StopTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states._StopTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/transitions.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states._StopTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states._StopTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/transitions.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states._SubScopeState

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

### gui.lobby_state_machine.states._SubScopeSubLayerEmptyState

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

### gui.lobby_state_machine.states._SubScopeSubLayerEmptyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states._SubScopeSubLayerEmptyState", 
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

### gui.lobby_state_machine.states._SubScopeSubLayerFinalState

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

### gui.lobby_state_machine.states._SubScopeSubLayerFinalState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states._SubScopeSubLayerFinalState", 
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

### gui.lobby_state_machine.states._SubScopeSubLayerFinalState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states._SubScopeSubLayerFinalState", 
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

### gui.lobby_state_machine.states._SubScopeSubLayerFinalState._onViewExternallyDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states._SubScopeSubLayerFinalState", 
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

### gui.lobby_state_machine.states._SubScopeSubLayerUntrackedState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.UntrackedState"
  ]
}

### gui.lobby_state_machine.states._SubScopeSubLayerUntrackedState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.states._SubScopeSubLayerUntrackedState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states._SubScopeTopLayerEmptyState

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

### gui.lobby_state_machine.states._SubScopeTopLayerUntrackedState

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
    "gui.lobby_state_machine.states.UntrackedState"
  ]
}

### gui.lobby_state_machine.states._TopScopeState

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

### gui.lobby_state_machine.states._TopScopeTopLayerEmptyState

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

### gui.lobby_state_machine.states._TopScopeTopLayerUntrackedState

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
    "gui.lobby_state_machine.states.UntrackedState"
  ]
}

### gui.lobby_state_machine.states._logger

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

### gui.lobby_state_machine.states.compareViewKeys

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

### gui.lobby_state_machine.states.getLCA

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nodes", 
      "upper"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/visitor.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.getNavigationDescriptionSafe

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

### gui.lobby_state_machine.states.isDescendantOf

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

### gui.lobby_state_machine.states.isHangarState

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
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lobby_state_machine.states.isInHangarState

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
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 46, 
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

- gui.lobby_state_machine.states.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.states.EmptyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states.GuardTransition — DECLARES_METHOD → gui.lobby_state_machine.states.GuardTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.states.GuardTransition — DECLARES_METHOD → gui.lobby_state_machine.states.GuardTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.states.GuardTransition — INHERITS → gui.lobby_state_machine.transitions.ConditionalTransition (Runtime class __bases__)
- gui.lobby_state_machine.states.GuiImplViewLoadParams — DECLARES_PROPERTY → gui.lobby_state_machine.states.GuiImplViewLoadParams.scope (Runtime property descriptor)
- gui.lobby_state_machine.states.GuiImplViewLoadParams — DECLARES_PROPERTY → gui.lobby_state_machine.states.GuiImplViewLoadParams.uiImpl (Runtime property descriptor)
- gui.lobby_state_machine.states.GuiImplViewLoadParams — DECLARES_PROPERTY → gui.lobby_state_machine.states.GuiImplViewLoadParams.viewClass (Runtime property descriptor)
- gui.lobby_state_machine.states.GuiImplViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.lobby_state_machine.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.lobby_state_machine.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.lobby_state_machine.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.lobby_state_machine.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.states.GuiImplViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states.IGuiLoader — DECLARES_METHOD → gui.lobby_state_machine.states.IGuiLoader.fini (Runtime class dictionary)
- gui.lobby_state_machine.states.IGuiLoader — DECLARES_METHOD → gui.lobby_state_machine.states.IGuiLoader.init (Runtime class dictionary)
- gui.lobby_state_machine.states.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.states.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.lobby_state_machine.states.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.states.IGuiLoader.formatters (Runtime property descriptor)
- gui.lobby_state_machine.states.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.states.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.lobby_state_machine.states.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.states.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.lobby_state_machine.states.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.states.IGuiLoader.scale (Runtime property descriptor)
- gui.lobby_state_machine.states.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.states.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.lobby_state_machine.states.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.states.IGuiLoader.tutorial (Runtime property descriptor)
- gui.lobby_state_machine.states.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.states.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.lobby_state_machine.states.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.states.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.lobby_state_machine.states.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.states.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.lobby_state_machine.states.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.lobby_state_machine.states.LoadGuiImplViewEvent — INHERITS → gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.lobby_state_machine.states.LoadViewEvent — INHERITS → gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.lobby_state_machine.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.states.LobbyStateFlags — INHERITS → frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState.compareParams (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState.getMachine (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState.getViewKey (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState.goBack (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState.goTo (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState.makeTransition (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState.parentOf (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.LobbyState.serializeParams (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.lobby_state_machine.states.NavigationEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.lobby_state_machine.states.NavigationEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.states.NavigationTransition — DECLARES_METHOD → gui.lobby_state_machine.states.NavigationTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.states.NavigationTransition — DECLARES_METHOD → gui.lobby_state_machine.states.NavigationTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.states.NavigationTransition — INHERITS → frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gui.lobby_state_machine.states.SFViewLoadParams — DECLARES_PROPERTY → gui.lobby_state_machine.states.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.lobby_state_machine.states.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.lobby_state_machine.states.SFViewLobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.lobby_state_machine.states.SFViewLobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.states.SFViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states.SimpleScope — DECLARES_METHOD → gui.lobby_state_machine.states.SimpleScope._setParentScope (Runtime class dictionary)
- gui.lobby_state_machine.states.SimpleScope — DECLARES_METHOD → gui.lobby_state_machine.states.SimpleScope.addDependencedScope (Runtime class dictionary)
- gui.lobby_state_machine.states.SimpleScope — DECLARES_METHOD → gui.lobby_state_machine.states.SimpleScope.getRecommendedScopeData (Runtime class dictionary)
- gui.lobby_state_machine.states.SimpleScope — DECLARES_METHOD → gui.lobby_state_machine.states.SimpleScope.getScopeType (Runtime class dictionary)
- gui.lobby_state_machine.states.SimpleScope — DECLARES_METHOD → gui.lobby_state_machine.states.SimpleScope.isInScope (Runtime class dictionary)
- gui.lobby_state_machine.states.SimpleScope — DECLARES_METHOD → gui.lobby_state_machine.states.SimpleScope.isOwnerFor (Runtime class dictionary)
- gui.lobby_state_machine.states.SimpleScope — DECLARES_METHOD → gui.lobby_state_machine.states.SimpleScope.searchOwnersFor (Runtime class dictionary)
- gui.lobby_state_machine.states.SimpleScope — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.states.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State._onExited (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.addChild (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.addChildState (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.addTransition (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.clear (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.configure (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.enter (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.exit (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.getChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.getEnteredChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.getFlags (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.getHistoryStates (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.getInitial (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.getMachine (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.getRecursiveChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.getStateID (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.getTransitions (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.isAtomic (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.isCompound (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.isEntered (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.isFinal (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.isHistory (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.isInitial (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.isMachine (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.isParallel (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.isSingular (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.removeChild (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.removeChildState (Runtime class dictionary)
- gui.lobby_state_machine.states.State — DECLARES_METHOD → gui.lobby_state_machine.states.State.removeTransition (Runtime class dictionary)
- gui.lobby_state_machine.states.State — INHERITS → frameworks_common.state_machine.node.Node (Runtime class __bases__)
- gui.lobby_state_machine.states.SubScopeSubLayerState — DECLARES_METHOD → gui.lobby_state_machine.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.states.SubScopeSubLayerState — DECLARES_METHOD → gui.lobby_state_machine.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.states.SubScopeSubLayerState — DECLARES_METHOD → gui.lobby_state_machine.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states.SubScopeTopLayerState — DECLARES_METHOD → gui.lobby_state_machine.states.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.states.SubScopeTopLayerState — DECLARES_METHOD → gui.lobby_state_machine.states.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.states.SubScopeTopLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states.TopScopeTopLayerState — DECLARES_METHOD → gui.lobby_state_machine.states.TopScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.states.TopScopeTopLayerState — DECLARES_METHOD → gui.lobby_state_machine.states.TopScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.states.TopScopeTopLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states.TransitionType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.lobby_state_machine.states.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.states.UntrackedState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.states.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.states.UntrackedState._onExited (Runtime class dictionary)
- gui.lobby_state_machine.states.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.states.UntrackedState.getParamsExitedWith (Runtime class dictionary)
- gui.lobby_state_machine.states.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.states.UntrackedState.getViewKey (Runtime class dictionary)
- gui.lobby_state_machine.states.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.states.UntrackedState.serializeParams (Runtime class dictionary)
- gui.lobby_state_machine.states.UntrackedState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states.ViewLobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.ViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.lobby_state_machine.states.ViewLobbyState — DECLARES_METHOD → gui.lobby_state_machine.states.ViewLobbyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.states.ViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states.View — DECLARES_METHOD → gui.lobby_state_machine.states.View._destroy (Runtime class dictionary)
- gui.lobby_state_machine.states.View — DECLARES_METHOD → gui.lobby_state_machine.states.View._populate (Runtime class dictionary)
- gui.lobby_state_machine.states.View — DECLARES_METHOD → gui.lobby_state_machine.states.View.canBeClosed (Runtime class dictionary)
- gui.lobby_state_machine.states.View — DECLARES_METHOD → gui.lobby_state_machine.states.View.getCurrentScope (Runtime class dictionary)
- gui.lobby_state_machine.states.View — DECLARES_METHOD → gui.lobby_state_machine.states.View.getParentWindow (Runtime class dictionary)
- gui.lobby_state_machine.states.View — DECLARES_METHOD → gui.lobby_state_machine.states.View.getSubContainersSettings (Runtime class dictionary)
- gui.lobby_state_machine.states.View — DECLARES_METHOD → gui.lobby_state_machine.states.View.getUniqueName (Runtime class dictionary)
- gui.lobby_state_machine.states.View — DECLARES_METHOD → gui.lobby_state_machine.states.View.initSoundManager (Runtime class dictionary)
- gui.lobby_state_machine.states.View — DECLARES_METHOD → gui.lobby_state_machine.states.View.isViewModal (Runtime class dictionary)
- gui.lobby_state_machine.states.View — DECLARES_METHOD → gui.lobby_state_machine.states.View.isVisible (Runtime class dictionary)
- gui.lobby_state_machine.states.View — DECLARES_METHOD → gui.lobby_state_machine.states.View.onFocusIn (Runtime class dictionary)
- gui.lobby_state_machine.states.View — DECLARES_METHOD → gui.lobby_state_machine.states.View.setCurrentScope (Runtime class dictionary)
- gui.lobby_state_machine.states.View — DECLARES_METHOD → gui.lobby_state_machine.states.View.setParentWindow (Runtime class dictionary)
- gui.lobby_state_machine.states.View — DECLARES_METHOD → gui.lobby_state_machine.states.View.setSettings (Runtime class dictionary)
- gui.lobby_state_machine.states.View — DECLARES_METHOD → gui.lobby_state_machine.states.View.setUniqueName (Runtime class dictionary)
- gui.lobby_state_machine.states.View — DECLARES_METHOD → gui.lobby_state_machine.states.View.setupContextHints (Runtime class dictionary)
- gui.lobby_state_machine.states.View — DECLARES_PROPERTY → gui.lobby_state_machine.states.View.alias (Runtime property descriptor)
- gui.lobby_state_machine.states.View — DECLARES_PROPERTY → gui.lobby_state_machine.states.View.key (Runtime property descriptor)
- gui.lobby_state_machine.states.View — DECLARES_PROPERTY → gui.lobby_state_machine.states.View.layer (Runtime property descriptor)
- gui.lobby_state_machine.states.View — DECLARES_PROPERTY → gui.lobby_state_machine.states.View.settings (Runtime property descriptor)
- gui.lobby_state_machine.states.View — DECLARES_PROPERTY → gui.lobby_state_machine.states.View.soundManager (Runtime property descriptor)
- gui.lobby_state_machine.states.View — DECLARES_PROPERTY → gui.lobby_state_machine.states.View.uiImpl (Runtime property descriptor)
- gui.lobby_state_machine.states.View — DECLARES_PROPERTY → gui.lobby_state_machine.states.View.uniqueName (Runtime property descriptor)
- gui.lobby_state_machine.states.View — DECLARES_PROPERTY → gui.lobby_state_machine.states.View.viewScope (Runtime property descriptor)
- gui.lobby_state_machine.states.View — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta (Runtime class __bases__)
- gui.lobby_state_machine.states.View — INHERITS → gui.Scaleform.framework.entities.view_interface.ViewInterface (Runtime class __bases__)
- gui.lobby_state_machine.states.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.states.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onShowingStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onViewLoaded (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__windowLoad (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.create (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.destroy (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.getAlias (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.getCurrentScope (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.getParentWindow (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.getSubContainersSettings (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.initWindow (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.isCreated (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.isDisposed (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.isViewModal (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.load (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.setEnvironment (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.setParentWindow (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.setSettings (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.setUniqueName (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.shoudBeWrapped (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_METHOD → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.validate (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.alias (Runtime property descriptor)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.content (Runtime property descriptor)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.key (Runtime property descriptor)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.layer (Runtime property descriptor)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.settings (Runtime property descriptor)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.uiImpl (Runtime property descriptor)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.uniqueName (Runtime property descriptor)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — DECLARES_PROPERTY → gui.lobby_state_machine.states.WulfPackageLayoutAdapter.viewScope (Runtime property descriptor)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.states._BackNavigationEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.states._NonViewClosingBackNavigationEvent — INHERITS → gui.lobby_state_machine.events._BackNavigationEvent (Runtime class __bases__)
- gui.lobby_state_machine.states._StopTransition — DECLARES_METHOD → gui.lobby_state_machine.states._StopTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.states._StopTransition — DECLARES_METHOD → gui.lobby_state_machine.states._StopTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.states._StopTransition — INHERITS → gui.lobby_state_machine.transitions.NavigationTransition (Runtime class __bases__)
- gui.lobby_state_machine.states._SubScopeState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states._SubScopeSubLayerEmptyState — DECLARES_METHOD → gui.lobby_state_machine.states._SubScopeSubLayerEmptyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.states._SubScopeSubLayerEmptyState — INHERITS → gui.lobby_state_machine.states.EmptyState (Runtime class __bases__)
- gui.lobby_state_machine.states._SubScopeSubLayerFinalState — DECLARES_METHOD → gui.lobby_state_machine.states._SubScopeSubLayerFinalState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.states._SubScopeSubLayerFinalState — DECLARES_METHOD → gui.lobby_state_machine.states._SubScopeSubLayerFinalState._onExited (Runtime class dictionary)
- gui.lobby_state_machine.states._SubScopeSubLayerFinalState — DECLARES_METHOD → gui.lobby_state_machine.states._SubScopeSubLayerFinalState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.lobby_state_machine.states._SubScopeSubLayerFinalState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states._SubScopeSubLayerUntrackedState — DECLARES_METHOD → gui.lobby_state_machine.states._SubScopeSubLayerUntrackedState.getNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.states._SubScopeSubLayerUntrackedState — INHERITS → gui.lobby_state_machine.states.UntrackedState (Runtime class __bases__)
- gui.lobby_state_machine.states._SubScopeTopLayerEmptyState — INHERITS → gui.lobby_state_machine.states.EmptyState (Runtime class __bases__)
- gui.lobby_state_machine.states._SubScopeTopLayerUntrackedState — INHERITS → gui.lobby_state_machine.states.UntrackedState (Runtime class __bases__)
- gui.lobby_state_machine.states._TopScopeState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states._TopScopeTopLayerEmptyState — INHERITS → gui.lobby_state_machine.states.EmptyState (Runtime class __bases__)
- gui.lobby_state_machine.states._TopScopeTopLayerUntrackedState — INHERITS → gui.lobby_state_machine.states.UntrackedState (Runtime class __bases__)
- gui.lobby_state_machine.states — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.lobby_state_machine.states — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.lobby_state_machine.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.lobby_state_machine.states — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.lobby_state_machine.states — IMPORTS → itertools (Runtime module namespace reference)
- gui.lobby_state_machine.states — IMPORTS → logging (Runtime module namespace reference)
- gui.lobby_state_machine.states — IMPORTS → typing (Runtime module namespace reference)
- gui.lobby_state_machine.states — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:33Z | runtime_introspection | Read-only REPL inventory: 207 symbols and 208 relationships.

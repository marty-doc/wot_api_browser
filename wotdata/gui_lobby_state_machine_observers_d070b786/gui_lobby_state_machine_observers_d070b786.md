# gui.lobby_state_machine.observers runtime API

- Module: gui.lobby_state_machine.observers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:20Z
- Symbols: 122
- Resources: 0

## Runtime symbols

### gui.lobby_state_machine.observers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BaseStateObserver", 
    "CallableDelayer", 
    "IGuiLoader", 
    "LobbyState", 
    "NavigationEvent", 
    "State", 
    "SubScopeSubLayerState", 
    "SubScopeTopLayerState", 
    "UntrackedState", 
    "WindowStatus", 
    "_BackNavigationGeneratedNavigationEvent", 
    "_RecordedStates", 
    "_StateClosingObserver", 
    "_SubScopeTopLayerEmptyState", 
    "_TopScopeTopLayerEmptyState", 
    "_ViewKillingObserver", 
    "_logger", 
    "absolute_import", 
    "compareViewKeys", 
    "delayUntilParentWindowReady", 
    "dependency", 
    "first", 
    "isDescendantOf", 
    "logging", 
    "partial", 
    "typing", 
    "weakref"
  ]
}

### gui.lobby_state_machine.observers.BaseStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.lobby_state_machine.observers.BaseStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.BaseStateObserver"
}

### gui.lobby_state_machine.observers.BaseStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.BaseStateObserver"
}

### gui.lobby_state_machine.observers.BaseStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.BaseStateObserver"
}

### gui.lobby_state_machine.observers.BaseStateObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.BaseStateObserver"
}

### gui.lobby_state_machine.observers.BaseStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.BaseStateObserver"
}

### gui.lobby_state_machine.observers.CallableDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_CallableDelayer__removeWrapper", 
    "_CleanupWrapper", 
    "clear", 
    "delayUntilEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lobby_state_machine.observers.CallableDelayer._CallableDelayer__removeWrapper

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.CallableDelayer"
}

### gui.lobby_state_machine.observers.CallableDelayer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.CallableDelayer"
}

### gui.lobby_state_machine.observers.CallableDelayer.delayUntilEvent

- Kind: method
- Signature: (self, event, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.CallableDelayer"
}

### gui.lobby_state_machine.observers.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### gui.lobby_state_machine.observers.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

### gui.lobby_state_machine.observers.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

### gui.lobby_state_machine.observers.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

### gui.lobby_state_machine.observers.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

### gui.lobby_state_machine.observers.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

### gui.lobby_state_machine.observers.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

### gui.lobby_state_machine.observers.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

### gui.lobby_state_machine.observers.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

### gui.lobby_state_machine.observers.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

### gui.lobby_state_machine.observers.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

### gui.lobby_state_machine.observers.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

### gui.lobby_state_machine.observers.LobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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

### gui.lobby_state_machine.observers.LobbyState._LobbyState__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueWindowId, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState._LobbyState__shouldDisposeView

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState._LobbyState__subscribeToWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState._onViewExternallyDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState.addGuardTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState.addNavigationTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState.goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState.goTo

- Kind: method
- Signature: (cls, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState.makeTransition

- Kind: method
- Signature: (self, transitionType, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState.parentOf

- Kind: method
- Signature: (cls, childStateCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.LobbyState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

### gui.lobby_state_machine.observers.NavigationEvent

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

### gui.lobby_state_machine.observers.State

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

### gui.lobby_state_machine.observers.State._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.addChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.addChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.addTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.enter

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.getChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.getEnteredChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.getHistoryStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.getInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.getRecursiveChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.getTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.isAtomic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.isEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.isFinal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.isHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.isParallel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.isSingular

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.removeChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.removeChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.State.removeTransition

- Kind: method
- Signature: (self, transition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

### gui.lobby_state_machine.observers.SubScopeSubLayerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.lobby_state_machine.observers.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.SubScopeSubLayerState"
}

### gui.lobby_state_machine.observers.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.SubScopeSubLayerState"
}

### gui.lobby_state_machine.observers.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.SubScopeSubLayerState"
}

### gui.lobby_state_machine.observers.SubScopeTopLayerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.lobby_state_machine.observers.SubScopeTopLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.SubScopeTopLayerState"
}

### gui.lobby_state_machine.observers.SubScopeTopLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.SubScopeTopLayerState"
}

### gui.lobby_state_machine.observers.UntrackedState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.lobby_state_machine.observers.UntrackedState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.UntrackedState"
}

### gui.lobby_state_machine.observers.UntrackedState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.UntrackedState"
}

### gui.lobby_state_machine.observers.UntrackedState.getParamsExitedWith

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.UntrackedState"
}

### gui.lobby_state_machine.observers.UntrackedState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.UntrackedState"
}

### gui.lobby_state_machine.observers.UntrackedState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers.UntrackedState"
}

### gui.lobby_state_machine.observers.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.lobby_state_machine.observers._BackNavigationGeneratedNavigationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events.NavigationEvent"
  ]
}

### gui.lobby_state_machine.observers._RecordedStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### gui.lobby_state_machine.observers._RecordedStates._RecordedStates__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueWindowId, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

### gui.lobby_state_machine.observers._RecordedStates._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

### gui.lobby_state_machine.observers._RecordedStates.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

### gui.lobby_state_machine.observers._RecordedStates.clearCycles

- Kind: method
- Signature: (self, lsm, state, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

### gui.lobby_state_machine.observers._RecordedStates.contains

- Kind: method
- Signature: (self, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

### gui.lobby_state_machine.observers._RecordedStates.getStateWithParamStack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

### gui.lobby_state_machine.observers._RecordedStates.hasEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

### gui.lobby_state_machine.observers._RecordedStates.peek

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

### gui.lobby_state_machine.observers._RecordedStates.pop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

### gui.lobby_state_machine.observers._RecordedStates.push

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

### gui.lobby_state_machine.observers._RecordedStates.pushRecordedTransitionSource

- Kind: method
- Signature: (self, transition, isTransitioningByBackNavigation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

### gui.lobby_state_machine.observers._StateClosingObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onStateChanged"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.lobby_state_machine.observers._StateClosingObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._StateClosingObserver"
}

### gui.lobby_state_machine.observers._StateClosingObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._StateClosingObserver"
}

### gui.lobby_state_machine.observers._StateClosingObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._StateClosingObserver"
}

### gui.lobby_state_machine.observers._SubScopeTopLayerEmptyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.EmptyState"
  ]
}

### gui.lobby_state_machine.observers._TopScopeTopLayerEmptyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.EmptyState"
  ]
}

### gui.lobby_state_machine.observers._ViewKillingObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.lobby_state_machine.observers._ViewKillingObserver._ViewKillingObserver__visibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._ViewKillingObserver"
}

### gui.lobby_state_machine.observers._ViewKillingObserver._ViewKillingObserver__windowsWithViewKeys

- Kind: method
- Signature: (self, viewKeys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._ViewKillingObserver"
}

### gui.lobby_state_machine.observers._ViewKillingObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._ViewKillingObserver"
}

### gui.lobby_state_machine.observers._ViewKillingObserver.destroyViewsOfExitedStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._ViewKillingObserver"
}

### gui.lobby_state_machine.observers._ViewKillingObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._ViewKillingObserver"
}

### gui.lobby_state_machine.observers._ViewKillingObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lobby_state_machine.observers._ViewKillingObserver"
}

### gui.lobby_state_machine.observers._logger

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

### gui.lobby_state_machine.observers.compareViewKeys

- Kind: function
- Signature: (view, stateViewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lobby_state_machine.observers.delayUntilParentWindowReady

- Kind: function
- Signature: (delayer, view, fn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lobby_state_machine.observers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lobby_state_machine.observers.isDescendantOf

- Kind: function
- Signature: (node, ancestor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lobby_state_machine.observers.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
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

- gui.lobby_state_machine.observers.BaseStateObserver — DECLARES_METHOD → gui.lobby_state_machine.observers.BaseStateObserver.clear (Runtime class dictionary)
- gui.lobby_state_machine.observers.BaseStateObserver — DECLARES_METHOD → gui.lobby_state_machine.observers.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.lobby_state_machine.observers.BaseStateObserver — DECLARES_METHOD → gui.lobby_state_machine.observers.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.lobby_state_machine.observers.BaseStateObserver — DECLARES_METHOD → gui.lobby_state_machine.observers.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.lobby_state_machine.observers.BaseStateObserver — DECLARES_METHOD → gui.lobby_state_machine.observers.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.lobby_state_machine.observers.BaseStateObserver — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.observers.CallableDelayer — DECLARES_METHOD → gui.lobby_state_machine.observers.CallableDelayer._CallableDelayer__removeWrapper (Runtime class dictionary)
- gui.lobby_state_machine.observers.CallableDelayer — DECLARES_METHOD → gui.lobby_state_machine.observers.CallableDelayer.clear (Runtime class dictionary)
- gui.lobby_state_machine.observers.CallableDelayer — DECLARES_METHOD → gui.lobby_state_machine.observers.CallableDelayer.delayUntilEvent (Runtime class dictionary)
- gui.lobby_state_machine.observers.CallableDelayer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.observers.IGuiLoader — DECLARES_METHOD → gui.lobby_state_machine.observers.IGuiLoader.fini (Runtime class dictionary)
- gui.lobby_state_machine.observers.IGuiLoader — DECLARES_METHOD → gui.lobby_state_machine.observers.IGuiLoader.init (Runtime class dictionary)
- gui.lobby_state_machine.observers.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.observers.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.lobby_state_machine.observers.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.observers.IGuiLoader.formatters (Runtime property descriptor)
- gui.lobby_state_machine.observers.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.observers.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.lobby_state_machine.observers.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.observers.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.lobby_state_machine.observers.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.observers.IGuiLoader.scale (Runtime property descriptor)
- gui.lobby_state_machine.observers.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.observers.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.lobby_state_machine.observers.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.observers.IGuiLoader.tutorial (Runtime property descriptor)
- gui.lobby_state_machine.observers.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.observers.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.lobby_state_machine.observers.IGuiLoader — DECLARES_PROPERTY → gui.lobby_state_machine.observers.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.lobby_state_machine.observers.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState.compareParams (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState.getMachine (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState.getViewKey (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState.goBack (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState.goTo (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState.makeTransition (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState.parentOf (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — DECLARES_METHOD → gui.lobby_state_machine.observers.LobbyState.serializeParams (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.lobby_state_machine.observers.NavigationEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.lobby_state_machine.observers.NavigationEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State._onExited (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.addChild (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.addChildState (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.addTransition (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.clear (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.configure (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.enter (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.exit (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.getChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.getEnteredChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.getFlags (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.getHistoryStates (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.getInitial (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.getMachine (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.getRecursiveChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.getStateID (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.getTransitions (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.isAtomic (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.isCompound (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.isEntered (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.isFinal (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.isHistory (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.isInitial (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.isMachine (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.isParallel (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.isSingular (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.removeChild (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.removeChildState (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — DECLARES_METHOD → gui.lobby_state_machine.observers.State.removeTransition (Runtime class dictionary)
- gui.lobby_state_machine.observers.State — INHERITS → frameworks_common.state_machine.node.Node (Runtime class __bases__)
- gui.lobby_state_machine.observers.SubScopeSubLayerState — DECLARES_METHOD → gui.lobby_state_machine.observers.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.observers.SubScopeSubLayerState — DECLARES_METHOD → gui.lobby_state_machine.observers.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.observers.SubScopeSubLayerState — DECLARES_METHOD → gui.lobby_state_machine.observers.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.observers.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.observers.SubScopeTopLayerState — DECLARES_METHOD → gui.lobby_state_machine.observers.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.observers.SubScopeTopLayerState — DECLARES_METHOD → gui.lobby_state_machine.observers.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.observers.SubScopeTopLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.observers.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.observers.UntrackedState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.observers.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.observers.UntrackedState._onExited (Runtime class dictionary)
- gui.lobby_state_machine.observers.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.observers.UntrackedState.getParamsExitedWith (Runtime class dictionary)
- gui.lobby_state_machine.observers.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.observers.UntrackedState.getViewKey (Runtime class dictionary)
- gui.lobby_state_machine.observers.UntrackedState — DECLARES_METHOD → gui.lobby_state_machine.observers.UntrackedState.serializeParams (Runtime class dictionary)
- gui.lobby_state_machine.observers.UntrackedState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.observers.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.lobby_state_machine.observers._BackNavigationGeneratedNavigationEvent — INHERITS → gui.shared.events.NavigationEvent (Runtime class __bases__)
- gui.lobby_state_machine.observers._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.observers._RecordedStates._RecordedStates__onWindowStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.observers._RecordedStates._getEvents (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.observers._RecordedStates.clear (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.observers._RecordedStates.clearCycles (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.observers._RecordedStates.contains (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.observers._RecordedStates.getStateWithParamStack (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.observers._RecordedStates.hasEntries (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.observers._RecordedStates.peek (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.observers._RecordedStates.pop (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.observers._RecordedStates.push (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates — DECLARES_METHOD → gui.lobby_state_machine.observers._RecordedStates.pushRecordedTransitionSource (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.lobby_state_machine.observers._StateClosingObserver — DECLARES_METHOD → gui.lobby_state_machine.observers._StateClosingObserver.clear (Runtime class dictionary)
- gui.lobby_state_machine.observers._StateClosingObserver — DECLARES_METHOD → gui.lobby_state_machine.observers._StateClosingObserver.isObservingState (Runtime class dictionary)
- gui.lobby_state_machine.observers._StateClosingObserver — DECLARES_METHOD → gui.lobby_state_machine.observers._StateClosingObserver.onStateChanged (Runtime class dictionary)
- gui.lobby_state_machine.observers._StateClosingObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.lobby_state_machine.observers._SubScopeTopLayerEmptyState — INHERITS → gui.lobby_state_machine.states.EmptyState (Runtime class __bases__)
- gui.lobby_state_machine.observers._TopScopeTopLayerEmptyState — INHERITS → gui.lobby_state_machine.states.EmptyState (Runtime class __bases__)
- gui.lobby_state_machine.observers._ViewKillingObserver — DECLARES_METHOD → gui.lobby_state_machine.observers._ViewKillingObserver._ViewKillingObserver__visibleRouteChanged (Runtime class dictionary)
- gui.lobby_state_machine.observers._ViewKillingObserver — DECLARES_METHOD → gui.lobby_state_machine.observers._ViewKillingObserver._ViewKillingObserver__windowsWithViewKeys (Runtime class dictionary)
- gui.lobby_state_machine.observers._ViewKillingObserver — DECLARES_METHOD → gui.lobby_state_machine.observers._ViewKillingObserver.clear (Runtime class dictionary)
- gui.lobby_state_machine.observers._ViewKillingObserver — DECLARES_METHOD → gui.lobby_state_machine.observers._ViewKillingObserver.destroyViewsOfExitedStates (Runtime class dictionary)
- gui.lobby_state_machine.observers._ViewKillingObserver — DECLARES_METHOD → gui.lobby_state_machine.observers._ViewKillingObserver.isObservingState (Runtime class dictionary)
- gui.lobby_state_machine.observers._ViewKillingObserver — DECLARES_METHOD → gui.lobby_state_machine.observers._ViewKillingObserver.onExitState (Runtime class dictionary)
- gui.lobby_state_machine.observers._ViewKillingObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.lobby_state_machine.observers.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.observers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.lobby_state_machine.observers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.lobby_state_machine.observers — IMPORTS → logging (Runtime module namespace reference)
- gui.lobby_state_machine.observers — IMPORTS → typing (Runtime module namespace reference)
- gui.lobby_state_machine.observers — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:20Z | runtime_introspection | Read-only REPL inventory: 122 symbols and 122 relationships.

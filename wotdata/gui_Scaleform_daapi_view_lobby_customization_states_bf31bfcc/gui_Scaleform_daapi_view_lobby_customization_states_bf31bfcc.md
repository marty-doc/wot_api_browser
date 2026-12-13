# gui.Scaleform.daapi.view.lobby.customization.states runtime API

- Module: gui.Scaleform.daapi.view.lobby.customization.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:55Z
- Symbols: 338
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.customization.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 77, 
  "attribute_names": [
    "AsyncReturn", 
    "BigWorld", 
    "BrokenPromiseError", 
    "ClientSelectableCameraObject", 
    "CustomizationCartState", 
    "CustomizationState", 
    "DialogButtons", 
    "EVENT_BUS_SCOPE", 
    "EventsHandler", 
    "GuardTransition", 
    "GuiImplViewLoadParams", 
    "GuiImplViewLobbyState", 
    "IAppLoader", 
    "ICustomizationService", 
    "IGuiLoader", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "LoadGuiImplViewEvent", 
    "LobbyState", 
    "LobbyStateDescription", 
    "NavigationEvent", 
    "NavigationTransition", 
    "ProgressiveItemsState", 
    "R", 
    "ResPureDialogBuilder", 
    "SFViewLobbyState", 
    "ScopeTemplates", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "SubScopeTopLayerState", 
    "SubhangarStateGroupConfig", 
    "SubhangarStateGroupConfigProvider", 
    "SubhangarStateGroups", 
    "TopScopeTopLayerState", 
    "UntrackedState", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "ViewKeyDynamic", 
    "Waiting", 
    "WeakMethodProxy", 
    "_ConfirmLeaveState", 
    "_CustomizationEditState", 
    "_CustomizationMidState", 
    "_CustomizationTopState", 
    "_CustomizationTransition", 
    "_ExitState", 
    "_ExitTransition", 
    "_LoadingState", 
    "_MainState", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "backport", 
    "dependency", 
    "dialogs", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "logging", 
    "makeCallbackWeak", 
    "math", 
    "partial", 
    "registerStates", 
    "registerTransitions", 
    "showHangar", 
    "typing", 
    "visitor", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.BrokenPromiseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.deselectAll

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onDeselect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onSelect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.switchCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "STATE_ID", 
    "_CustomizationState__CAMERA_NAME", 
    "_CustomizationState__ENVIRONMENT_NAME", 
    "_CustomizationState__c11n", 
    "_CustomizationState__hangarSpace", 
    "_CustomizationState__onSpaceChanged", 
    "_CustomizationState__showHangar", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getEvents", 
    "_getListeners", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "getSubhangarStateGroupConfig", 
    "goTo", 
    "makeTransition", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "helpers.events_handler.EventsHandler", 
    "gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._CustomizationState__onSpaceChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._CustomizationState__showHangar

- Kind: method
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.goTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.makeTransition

- Kind: method
- Signature: (self, transitionType, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler"
}

### gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition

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

### gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition"
}

### gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition"
}

### gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams.scope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams.viewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState._getViewLoadParams

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader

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

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LoadGuiImplViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState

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

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._LobbyState__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueWindowId, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._LobbyState__shouldDisposeView

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._LobbyState__subscribeToWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._onViewExternallyDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.addGuardTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.addNavigationTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.goTo

- Kind: method
- Signature: (cls, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.makeTransition

- Kind: method
- Signature: (self, transitionType, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.parentOf

- Kind: method
- Signature: (cls, childStateCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyStateDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.NavigationEvent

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

### gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition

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

### gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition"
}

### gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onExited", 
    "getNavigationDescription", 
    "goTo"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState._getViewLoadCtx

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState.goTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ResPureDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "setMessagesAndButtons"
  ], 
  "bases": [
    "gui.impl.dialogs.builders.PureDialogBuilder"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.ResPureDialogBuilder.setMessagesAndButtons

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ResPureDialogBuilder"
}

### gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.StateFlags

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

### gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState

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

### gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState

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

### gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroupConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroupConfigProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroupConfigProvider"
}

### gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "Comp7PostBattleCommon", 
    "Comp7PostBattleDefeat", 
    "Comp7PostBattleLarge", 
    "Comp7PostBattleMedium", 
    "Comp7PostBattleSmall", 
    "Comp7PostBattleVictory", 
    "Customization", 
    "PersonalMissions", 
    "PetDenStorage", 
    "PostBattleCommon", 
    "PostBattleDefeat", 
    "PostBattleLarge", 
    "PostBattleMedium", 
    "PostBattleSmall", 
    "PostBattleVictory", 
    "VehicleHub", 
    "VehicleHubArmorLargeTank", 
    "VehicleHubArmorMediumTank", 
    "VehicleHubArmorSmallTank", 
    "VehicleHubModulesLargeTank", 
    "VehicleHubModulesMediumTank", 
    "VehicleHubModulesSmallTank", 
    "VehicleHubOverviewLargeTank", 
    "VehicleHubOverviewMediumTank", 
    "VehicleHubOverviewSmallTank", 
    "VehicleHubStatsLargeTank", 
    "VehicleHubStatsMediumTank", 
    "VehicleHubStatsSmallTank", 
    "VehicleHubUpgradesLargeTank", 
    "VehicleHubUpgradesMediumTank", 
    "VehicleHubUpgradesSmallTank", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState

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

### gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState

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

### gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState.getParamsExitedWith

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 234, 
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

### gui.Scaleform.daapi.view.lobby.customization.states.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.ViewKeyDynamic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View.ViewKey"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.WeakMethodProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "_ConfirmLeaveState__c11n", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "waitForResult"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState._onEntered

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState.waitForResult

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationEditState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationEditState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationEditState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "_CustomizationMidState__shouldRedirectToExit", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "mustConfirmExit", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState._CustomizationMidState__shouldRedirectToExit

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState.mustConfirmExit

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTopState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTopState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTopState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CustomizationTransition__itemsCache", 
    "_CustomizationTransition__lobbyContext", 
    "_Node__counter", 
    "execute"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.NavigationTransition"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTransition"
}

### gui.Scaleform.daapi.view.lobby.customization.states._ExitState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._ExitState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._ExitState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._ExitTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Node__counter", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.GuardTransition"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._ExitTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._ExitTransition"
}

### gui.Scaleform.daapi.view.lobby.customization.states._LoadingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "STATE_ID", 
    "_LoadingState__goToMain", 
    "_LoadingState__hangarSpace", 
    "_LoadingState__onSpaceChanged", 
    "_LoadingState__onVehicleChanged", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getEvents", 
    "_onEntered", 
    "_onExited"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._LoadingState__goToMain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._LoadingState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._LoadingState__onSpaceChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._LoadingState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._LoadingState__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._LoadingState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._LoadingState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._LoadingState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._LoadingState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_MainState__CAMERA_NAME", 
    "_MainState__GUN_PITCH_ANGLE", 
    "_MainState__RESTRICTED_EVENTS", 
    "_MainState__TURRET_YAW_ANGLE", 
    "_MainState__c11n", 
    "_MainState__cleanup", 
    "_MainState__confirmatorWrapper", 
    "_MainState__handleRestrictedEvent", 
    "_MainState__hangarSpace", 
    "_MainState__lobbyContext", 
    "_MainState__setupTankTransformation", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getRestrictions", 
    "_onEntered", 
    "_onExited", 
    "_onViewExternallyDestroyed", 
    "getBackNavigationDescription", 
    "getNavigationDescription", 
    "mustConfirmExit", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState._MainState__cleanup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState._MainState__confirmatorWrapper

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState._MainState__handleRestrictedEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState._MainState__setupTankTransformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState._onViewExternallyDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState.mustConfirmExit

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._logger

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

### gui.Scaleform.daapi.view.lobby.customization.states.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.Scaleform.daapi.view.lobby.customization.states.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.customization.states.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.states.partial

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

### gui.Scaleform.daapi.view.lobby.customization.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.states.registerTransitions

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.states.showHangar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.states.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.states.wg_await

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

- gui.Scaleform.daapi.view.lobby.customization.states.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.state (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._CustomizationState__onSpaceChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._CustomizationState__showHangar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._getListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.goTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.makeTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.serializeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState — INHERITS → gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._getListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._subscribe (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition.execute (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition.getPriority (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition — INHERITS → gui.lobby_state_machine.transitions.ConditionalTransition (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams.scope (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams.viewClass (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.attachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.changeSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.createBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.createLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.detachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.handleKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.showLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.syncCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.LoadGuiImplViewEvent — INHERITS → gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.compareParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.getMachine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.getViewKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.goBack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.goTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.makeTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.parentOf (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.serializeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.NavigationEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.NavigationEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition.execute (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition.getPriority (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition — INHERITS → frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState.goTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.ResPureDialogBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.ResPureDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ResPureDialogBuilder — INHERITS → gui.impl.dialogs.builders.PureDialogBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroupConfigProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroupConfigProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroupConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroups — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState.getParamsExitedWith (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState.getViewKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState.serializeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.ViewKeyDynamic — INHERITS → gui.Scaleform.framework.entities.View.ViewKey (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.Waiting.cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.Waiting.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.Waiting.getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.Waiting.getWaitingView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.Waiting.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.Waiting.isOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.Waiting.isResumeLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.Waiting.isSuspended (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.Waiting.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.Waiting.resume (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.Waiting.rollback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.Waiting.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.Waiting.snapshort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states.Waiting.suspend (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState.waitForResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationEditState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._CustomizationEditState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationEditState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState._CustomizationMidState__shouldRedirectToExit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState.mustConfirmExit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTopState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTopState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTopState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTransition — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTransition.execute (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTransition — INHERITS → gui.lobby_state_machine.transitions.NavigationTransition (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._ExitState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._ExitState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._ExitState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._ExitTransition — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._ExitTransition.getPriority (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._ExitTransition — INHERITS → gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._LoadingState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._LoadingState__goToMain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._LoadingState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._LoadingState__onSpaceChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._LoadingState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._LoadingState__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._LoadingState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._LoadingState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._LoadingState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._LoadingState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._LoadingState — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._MainState._MainState__cleanup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._MainState._MainState__confirmatorWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._MainState._MainState__handleRestrictedEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._MainState._MainState__setupTankTransformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._MainState._getRestrictions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._MainState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._MainState._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._MainState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._MainState.getBackNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._MainState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._MainState.mustConfirmExit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.states._MainState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.states — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.states — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.states — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states — IMPORTS → adisp (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states — IMPORTS → frameworks_common.state_machine.visitor (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states — IMPORTS → gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states — IMPORTS → math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:55Z | runtime_introspection | Read-only REPL inventory: 338 symbols and 347 relationships.

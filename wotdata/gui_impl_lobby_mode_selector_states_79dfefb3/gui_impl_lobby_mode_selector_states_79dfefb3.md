# gui.impl.lobby.mode_selector.states runtime API

- Module: gui.impl.lobby.mode_selector.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:24Z
- Symbols: 85
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mode_selector.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BattleSessionState", 
    "BattleSessionView", 
    "EntryState", 
    "GuiImplViewLobbyState", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "ModeSelectorState", 
    "ModeSelectorView", 
    "R", 
    "ScopeTemplates", 
    "StateFlags", 
    "SubScopeTopLayerState", 
    "ViewKey", 
    "backport", 
    "g_eventDispatcher", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

### gui.impl.lobby.mode_selector.states.BattleSessionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

### gui.impl.lobby.mode_selector.states.BattleSessionState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionState"
}

### gui.impl.lobby.mode_selector.states.BattleSessionState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionState"
}

### gui.impl.lobby.mode_selector.states.BattleSessionState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionState"
}

### gui.impl.lobby.mode_selector.states.BattleSessionView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_BattleSessionView__clanClickedHandler", 
    "_BattleSessionView__externalLinks", 
    "_BattleSessionView__globalMapClickedHandler", 
    "_BattleSessionView__lobbyContext", 
    "_BattleSessionView__onServerSettingsChanged", 
    "_BattleSessionView__openUrl", 
    "_BattleSessionView__tournamentsClickedHandler", 
    "_BattleSessionView__updateMenuItems", 
    "_BattleSessionView__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__clanClickedHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

### gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__globalMapClickedHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

### gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

### gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__openUrl

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

### gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__tournamentsClickedHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

### gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__updateMenuItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

### gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

### gui.impl.lobby.mode_selector.states.BattleSessionView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

### gui.impl.lobby.mode_selector.states.BattleSessionView._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

### gui.impl.lobby.mode_selector.states.BattleSessionView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

### gui.impl.lobby.mode_selector.states.EntryState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "getBackNavigationDescription", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

### gui.impl.lobby.mode_selector.states.EntryState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.EntryState"
}

### gui.impl.lobby.mode_selector.states.EntryState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.EntryState"
}

### gui.impl.lobby.mode_selector.states.EntryState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.EntryState"
}

### gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState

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

### gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState._getViewLoadParams

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState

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

### gui.impl.lobby.mode_selector.states.LobbyState._LobbyState__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueWindowId, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState._LobbyState__shouldDisposeView

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState._LobbyState__subscribeToWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState._onViewExternallyDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState.addGuardTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState.addNavigationTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState.goBack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState.goTo

- Kind: method
- Signature: (cls, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState.makeTransition

- Kind: method
- Signature: (self, transitionType, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState.parentOf

- Kind: method
- Signature: (cls, childStateCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyState.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

### gui.impl.lobby.mode_selector.states.LobbyStateDescription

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

### gui.impl.lobby.mode_selector.states.LobbyStateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HANGAR", 
    "MAX", 
    "POST_BATTLE_RESULTS"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.StateFlags"
  ]
}

### gui.impl.lobby.mode_selector.states.ModeSelectorState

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
    "goTo", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.mode_selector.states.ModeSelectorState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorState"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorState.goTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorState"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorState"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorState"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_ModeSelectorView__appLoader", 
    "_ModeSelectorView__dataProviderListChangeHandler", 
    "_ModeSelectorView__gui", 
    "_ModeSelectorView__handleEscape", 
    "_ModeSelectorView__handleHeaderNavigation", 
    "_ModeSelectorView__infoClickHandler", 
    "_ModeSelectorView__itemClickHandler", 
    "_ModeSelectorView__lobbyContext", 
    "_ModeSelectorView__onExternalBackgroundAlphaChange", 
    "_ModeSelectorView__restoreGraphics", 
    "_ModeSelectorView__showMapSelectionClickHandler", 
    "_ModeSelectorView__showWidgetsClickHandler", 
    "_ModeSelectorView__updateClickProcessing", 
    "_ModeSelectorView__updateContentVisibility", 
    "_ModeSelectorView__updateViewModel", 
    "_ModeSelectorView__winbackController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_areWidgetsVisible", 
    "_finalize", 
    "_initialize", 
    "_onLoaded", 
    "_onLoading", 
    "close", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "inputManager", 
    "layoutID", 
    "refresh", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__dataProviderListChangeHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__handleEscape

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__handleHeaderNavigation

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__infoClickHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__itemClickHandler

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__onExternalBackgroundAlphaChange

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__restoreGraphics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__showMapSelectionClickHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__showWidgetsClickHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__updateClickProcessing

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__updateContentVisibility

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__updateViewModel

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView._onLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView.inputManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.StateFlags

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

### gui.impl.lobby.mode_selector.states.SubScopeTopLayerState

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

### gui.impl.lobby.mode_selector.states.SubScopeTopLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.SubScopeTopLayerState"
}

### gui.impl.lobby.mode_selector.states.SubScopeTopLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.states.SubScopeTopLayerState"
}

### gui.impl.lobby.mode_selector.states.ViewKey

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

### gui.impl.lobby.mode_selector.states.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### gui.impl.lobby.mode_selector.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.mode_selector.states.registerTransitions

- Kind: function
- Signature: (machine)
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

- gui.impl.lobby.mode_selector.states.BattleSessionState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.BattleSessionState._onEntered (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.BattleSessionState._onExited (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.BattleSessionState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.BattleSessionView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__clanClickedHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__globalMapClickedHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__openUrl (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__tournamentsClickedHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__updateMenuItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__updateModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.BattleSessionView._getEvents (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.BattleSessionView._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionView — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.states.BattleSessionView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.states.BattleSessionView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.EntryState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.EntryState._onEntered (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.EntryState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.EntryState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.EntryState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.EntryState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.EntryState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.LobbyStateFlags — INHERITS → frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState.compareParams (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState.getMachine (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState.getViewKey (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState.goBack (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState.goTo (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState.makeTransition (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState.parentOf (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState.registerStates (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.LobbyState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.ModeSelectorState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorState.goTo (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorState.registerStates (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__dataProviderListChangeHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__handleEscape (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__handleHeaderNavigation (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__infoClickHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__itemClickHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__onExternalBackgroundAlphaChange (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__restoreGraphics (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__showMapSelectionClickHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__showWidgetsClickHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__updateClickProcessing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__updateContentVisibility (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__updateViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView._finalize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView.close (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.ModeSelectorView.refresh (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.states.ModeSelectorView.inputManager (Runtime property descriptor)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.states.ModeSelectorView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.states.ModeSelectorView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.SubScopeTopLayerState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.SubScopeTopLayerState — DECLARES_METHOD → gui.impl.lobby.mode_selector.states.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.SubScopeTopLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.impl.lobby.mode_selector.states — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:38Z | runtime_introspection | Read-only REPL inventory: 85 symbols and 85 relationships.
- 2026-12-13T12:24:24Z | runtime_introspection | Read-only REPL inventory: 85 symbols and 85 relationships.

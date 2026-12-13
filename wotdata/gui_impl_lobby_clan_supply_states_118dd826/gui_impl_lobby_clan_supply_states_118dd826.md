# gui.impl.lobby.clan_supply.states runtime API

- Module: gui.impl.lobby.clan_supply.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:54:58Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### gui.impl.lobby.clan_supply.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ClanSupplyState", 
    "GuiImplViewLobbyState", 
    "MainView", 
    "R", 
    "ScopeTemplates", 
    "SubScopeSubLayerState", 
    "ViewKey", 
    "registerStates", 
    "registerTransitions"
  ]
}

### gui.impl.lobby.clan_supply.states.ClanSupplyState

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
    "goTo", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

### gui.impl.lobby.clan_supply.states.ClanSupplyState.goTo

- Kind: method
- Signature: (cls, tabId, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.ClanSupplyState"
}

### gui.impl.lobby.clan_supply.states.ClanSupplyState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.ClanSupplyState"
}

### gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState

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

### gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState._getViewLoadParams

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.clan_supply.states.MainView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MainView__clearPages", 
    "_MainView__currentPage", 
    "_MainView__initPages", 
    "_MainView__isClosingBySelf", 
    "_MainView__itemsCache", 
    "_MainView__onClose", 
    "_MainView__onInfoPageOpen", 
    "_MainView__onSideBarTabChanged", 
    "_MainView__openInfoPage", 
    "_MainView__presenterLoader", 
    "_MainView__settingsCore", 
    "_MainView__tabID2ScreenEventLog", 
    "_MainView__tabID2SidebarLog", 
    "_MainView__tabId", 
    "_MainView__tryShowInfoPage", 
    "_MainView__uiLogger", 
    "_MainView__updateBalance", 
    "_MainView__updateTabs", 
    "_MainView__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_initialize", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "switchPage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.clan_supply.states.MainView._MainView__clearPages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.MainView._MainView__currentPage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.MainView._MainView__initPages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.MainView._MainView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.MainView._MainView__onInfoPageOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.MainView._MainView__onSideBarTabChanged

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.MainView._MainView__openInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.MainView._MainView__tryShowInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.MainView._MainView__updateBalance

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.MainView._MainView__updateTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.MainView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.MainView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.MainView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.MainView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.MainView._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.MainView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.MainView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.MainView.switchPage

- Kind: method
- Signature: (self, tabId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.MainView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

### gui.impl.lobby.clan_supply.states.SubScopeSubLayerState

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

### gui.impl.lobby.clan_supply.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.SubScopeSubLayerState"
}

### gui.impl.lobby.clan_supply.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.SubScopeSubLayerState"
}

### gui.impl.lobby.clan_supply.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.states.SubScopeSubLayerState"
}

### gui.impl.lobby.clan_supply.states.ViewKey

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

### gui.impl.lobby.clan_supply.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.clan_supply.states.registerTransitions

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

- gui.impl.lobby.clan_supply.states.ClanSupplyState — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.ClanSupplyState.goTo (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.ClanSupplyState — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.ClanSupplyState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.ClanSupplyState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.MainView._MainView__clearPages (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.MainView._MainView__initPages (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.MainView._MainView__onClose (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.MainView._MainView__onInfoPageOpen (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.MainView._MainView__onSideBarTabChanged (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.MainView._MainView__openInfoPage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.MainView._MainView__tryShowInfoPage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.MainView._MainView__updateBalance (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.MainView._MainView__updateTabs (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.MainView._finalize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.MainView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.MainView._getEvents (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.MainView._initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.MainView._onLoading (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.MainView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.MainView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.MainView.switchPage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.states.MainView._MainView__currentPage (Runtime property descriptor)
- gui.impl.lobby.clan_supply.states.MainView — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.states.MainView.viewModel (Runtime property descriptor)
- gui.impl.lobby.clan_supply.states.MainView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.clan_supply.states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.clan_supply.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.clan_supply.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.clan_supply.states — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:58Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 34 relationships.

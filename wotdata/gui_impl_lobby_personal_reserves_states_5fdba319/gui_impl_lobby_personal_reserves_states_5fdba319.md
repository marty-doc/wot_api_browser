# gui.impl.lobby.personal_reserves.states runtime API

- Module: gui.impl.lobby.personal_reserves.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:33Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### gui.impl.lobby.personal_reserves.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "GuiImplViewLobbyState", 
    "LobbyStateDescription", 
    "PersonalReservesState", 
    "R", 
    "ReservesActivationView", 
    "ScopeTemplates", 
    "SubScopeTopLayerState", 
    "TransitionType", 
    "ViewKey", 
    "backport", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

### gui.impl.lobby.personal_reserves.states.GuiImplViewLobbyState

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

### gui.impl.lobby.personal_reserves.states.GuiImplViewLobbyState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.personal_reserves.states.GuiImplViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.personal_reserves.states.GuiImplViewLobbyState._getViewLoadParams

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.personal_reserves.states.GuiImplViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.GuiImplViewLobbyState"
}

### gui.impl.lobby.personal_reserves.states.LobbyStateDescription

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

### gui.impl.lobby.personal_reserves.states.PersonalReservesState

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
    "getNavigationDescription", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

### gui.impl.lobby.personal_reserves.states.PersonalReservesState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.PersonalReservesState"
}

### gui.impl.lobby.personal_reserves.states.PersonalReservesState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.PersonalReservesState"
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_ReservesActivationView__onCurrencyBalanceChanged", 
    "_ReservesActivationView__onEpicUpdate", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_boosters", 
    "_epicController", 
    "_getCallbacks", 
    "_getEvents", 
    "_goodiesCache", 
    "_initialize", 
    "_itemsCache", 
    "_onLoading", 
    "_webController", 
    "addClanGroup", 
    "createToolTipContent", 
    "fillViewModel", 
    "getClanBoostersByType", 
    "onBoosterActivate", 
    "onBoostersDataUpdate", 
    "onCardHover", 
    "onClose", 
    "onNavigateToDepot", 
    "onNavigateToStore", 
    "onPersonalReserveTick", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView._ReservesActivationView__onCurrencyBalanceChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView._ReservesActivationView__onEpicUpdate

- Kind: method
- Signature: (self, diff, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView.addClanGroup

- Kind: method
- Signature: (self, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView.fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView.getClanBoostersByType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView.onBoosterActivate

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView.onBoostersDataUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView.onCardHover

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView.onClose

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView.onNavigateToDepot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView.onNavigateToStore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView.onPersonalReserveTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.states.ReservesActivationView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.states.ReservesActivationView"
}

### gui.impl.lobby.personal_reserves.states.SubScopeTopLayerState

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

### gui.impl.lobby.personal_reserves.states.SubScopeTopLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.SubScopeTopLayerState"
}

### gui.impl.lobby.personal_reserves.states.SubScopeTopLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.states.SubScopeTopLayerState"
}

### gui.impl.lobby.personal_reserves.states.TransitionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### gui.impl.lobby.personal_reserves.states.ViewKey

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

### gui.impl.lobby.personal_reserves.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.states.registerTransitions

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

- gui.impl.lobby.personal_reserves.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.GuiImplViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.states.PersonalReservesState — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.PersonalReservesState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.PersonalReservesState — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.PersonalReservesState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.PersonalReservesState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.ReservesActivationView._ReservesActivationView__onCurrencyBalanceChanged (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.ReservesActivationView._ReservesActivationView__onEpicUpdate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.ReservesActivationView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.ReservesActivationView._getEvents (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.ReservesActivationView._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.ReservesActivationView._onLoading (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.ReservesActivationView.addClanGroup (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.ReservesActivationView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.ReservesActivationView.fillViewModel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.ReservesActivationView.getClanBoostersByType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.ReservesActivationView.onBoosterActivate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.ReservesActivationView.onBoostersDataUpdate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.ReservesActivationView.onCardHover (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.ReservesActivationView.onClose (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.ReservesActivationView.onNavigateToDepot (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.ReservesActivationView.onNavigateToStore (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.ReservesActivationView.onPersonalReserveTick (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.states.ReservesActivationView.viewModel (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.states.ReservesActivationView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.states.SubScopeTopLayerState — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.SubScopeTopLayerState — DECLARES_METHOD → gui.impl.lobby.personal_reserves.states.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.states.SubScopeTopLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.states.TransitionType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.states — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:01:03Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 37 relationships.

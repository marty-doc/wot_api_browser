# last_stand.gui.impl.lobby.page.ls_lobby_header runtime API

- Module: last_stand.gui.impl.lobby.page.ls_lobby_header
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:15Z
- Symbols: 124
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.page.ls_lobby_header

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "CreditsProvider", 
    "CrystalProvider", 
    "FightStartPresenter", 
    "FreeXpProvider", 
    "GoldProvider", 
    "HeaderStatePresenter", 
    "LSLobbyHeader", 
    "LobbyHeader", 
    "NavigationPresenter", 
    "PrebattlePresenter", 
    "PremShopPresenter", 
    "R", 
    "UserAccountPresenter", 
    "VehiclesInfoPresenter", 
    "WalletPresenter", 
    "absolute_import"
  ]
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.CreditsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_exchangeRates", 
    "_getEvents", 
    "doAction", 
    "fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider"
  ]
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.CreditsProvider._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.CreditsProvider"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.CreditsProvider.doAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.CreditsProvider"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.CreditsProvider.fillModel

- Kind: method
- Signature: (self, currencyModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.CreditsProvider"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.CrystalProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getEvents", 
    "doAction", 
    "fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider"
  ]
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.CrystalProvider._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.CrystalProvider"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.CrystalProvider.doAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.CrystalProvider"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.CrystalProvider.fillModel

- Kind: method
- Signature: (self, currencyModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.CrystalProvider"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_FightStartPresenter__createTooltipText", 
    "_FightStartPresenter__hangarGuiCtrl", 
    "_FightStartPresenter__lobbyContext", 
    "_FightStartPresenter__onUpdatePrbControls", 
    "_FightStartPresenter__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onFightButtonUpdate", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter._FightStartPresenter__createTooltipText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter._FightStartPresenter__onUpdatePrbControls

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter._onFightButtonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.FreeXpProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_exchangeRates", 
    "_getEvents", 
    "doAction", 
    "fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider"
  ]
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.FreeXpProvider._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.FreeXpProvider"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.FreeXpProvider.doAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.FreeXpProvider"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.FreeXpProvider.fillModel

- Kind: method
- Signature: (self, currencyModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.FreeXpProvider"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.GoldProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getEvents", 
    "_lobbyContext", 
    "doAction", 
    "fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider"
  ]
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.GoldProvider._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.GoldProvider"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.GoldProvider.doAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.GoldProvider"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.GoldProvider.fillModel

- Kind: method
- Signature: (self, currencyModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.GoldProvider"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_HeaderStatePresenter__onStateChanged", 
    "_HeaderStatePresenter__processRouteChange", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "getRouterModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter._HeaderStatePresenter__onStateChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter._HeaderStatePresenter__processRouteChange

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.LSLobbyHeader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents"
  ], 
  "bases": [
    "gui.impl.lobby.page.lobby_header.LobbyHeader"
  ]
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.LSLobbyHeader._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.LSLobbyHeader"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_getPopOverLayer", 
    "_onLoading", 
    "setOldStyleViewFlag", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader.setOldStyleViewFlag

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_NavigationPresenter__DESC_TO_BUTTON_TYPE", 
    "_NavigationPresenter__onInfoAction", 
    "_NavigationPresenter__onNavigate", 
    "_NavigationPresenter__processRouteChange", 
    "_NavigationPresenter__routeChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "helpers.events_handler.EventsHandler"
  ]
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter._NavigationPresenter__onInfoAction

- Kind: method
- Signature: (self, infoAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter._NavigationPresenter__onNavigate

- Kind: method
- Signature: (self, navigationAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter._NavigationPresenter__processRouteChange

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter._NavigationPresenter__routeChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "_PrebattlePresenter__connectionMgr", 
    "_PrebattlePresenter__getBattleStatus", 
    "_PrebattlePresenter__lobbyContext", 
    "_PrebattlePresenter__onControlsDisable", 
    "_PrebattlePresenter__onControlsEnable", 
    "_PrebattlePresenter__onSetPrebattleCoolDown", 
    "_PrebattlePresenter__onUpdatePrbControls", 
    "_PrebattlePresenter__platoonCtrl", 
    "_PrebattlePresenter__processMMActiveTestConfirm", 
    "_PrebattlePresenter__setBattleButtonAlwaysOn", 
    "_PrebattlePresenter__setStates", 
    "_PrebattlePresenter__setVehicleInfo", 
    "_PrebattlePresenter__startBattleHandler", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onAction", 
    "_onArenaCreated", 
    "_onLoading", 
    "_onPlatoonMembersUpdate", 
    "_onPrebattleUpdate", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__getBattleStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__onControlsDisable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__onControlsEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__onSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__onUpdatePrbControls

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__processMMActiveTestConfirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__setBattleButtonAlwaysOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__setStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__setVehicleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__startBattleHandler

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._onAction

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._onArenaCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._onPlatoonMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._onPrebattleUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter.onArenaJoinFailure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter.onDequeued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter.onEnqueueError

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter.onEnqueued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter.onKickedFromArena

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter.onKickedFromQueue

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PremShopPresenter__loginManager", 
    "_PremShopPresenter__onOpenExternalPremiumShop", 
    "_PremShopPresenter__onPremShopUpdate", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter._PremShopPresenter__onOpenExternalPremiumShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter._PremShopPresenter__onPremShopUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_UserAccountPresenter__anonymizerController", 
    "_UserAccountPresenter__badgesController", 
    "_UserAccountPresenter__gameSession", 
    "_UserAccountPresenter__itemsCache", 
    "_UserAccountPresenter__lobbyContext", 
    "_UserAccountPresenter__onOpenAccountDashboard", 
    "_UserAccountPresenter__onOpenPremium", 
    "_UserAccountPresenter__onOpenWotPlus", 
    "_UserAccountPresenter__onPremiumChanged", 
    "_UserAccountPresenter__onUserInfoUpdate", 
    "_UserAccountPresenter__onWotPlusStatusChanged", 
    "_UserAccountPresenter__setBadge", 
    "_UserAccountPresenter__setModelBenefits", 
    "_UserAccountPresenter__setModelBenefitsList", 
    "_UserAccountPresenter__steamRegistrationCtrl", 
    "_UserAccountPresenter__updateAnonymizedState", 
    "_UserAccountPresenter__updateBadgeInfo", 
    "_UserAccountPresenter__updateClanInfo", 
    "_UserAccountPresenter__updatePremiumInfo", 
    "_UserAccountPresenter__updateSteamEmailStatus", 
    "_UserAccountPresenter__updateUserInfo", 
    "_UserAccountPresenter__updateWotPlusInfo", 
    "_UserAccountPresenter__wgnpSteamAccCtrl", 
    "_UserAccountPresenter__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_onConfigModelUpdated", 
    "_onLoading", 
    "_subscribe", 
    "_unsubscribe", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenAccountDashboard

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenPremium

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenWotPlus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__onPremiumChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__onUserInfoUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__onWotPlusStatusChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__setBadge

- Kind: method
- Signature: (setter, badge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__setModelBenefits

- Kind: method
- Signature: (self, getEnabledBonuses, getBenefits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__setModelBenefitsList

- Kind: method
- Signature: (self, enabledBonuses, benefitsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__updateAnonymizedState

- Kind: method
- Signature: (self, **_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__updateBadgeInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__updateClanInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__updatePremiumInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__updateSteamEmailStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__updateUserInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__updateWotPlusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehiclesInfoPresenter__customizationService", 
    "_VehiclesInfoPresenter__fillVehicles", 
    "_VehiclesInfoPresenter__onUpdateVehicles", 
    "_VehiclesInfoPresenter__rentalsCtrl", 
    "_VehiclesInfoPresenter__setItem", 
    "_VehiclesInfoPresenter__setupVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem

- Kind: method
- Signature: (self, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter._toModelItem

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_WalletPresenter__onCurrenciesUpdate", 
    "_WalletPresenter__onCurrencyAction", 
    "_WalletPresenter__onCurrencyChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter._WalletPresenter__onCurrenciesUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter._WalletPresenter__onCurrencyAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter._WalletPresenter__onCurrencyChanged

- Kind: method
- Signature: (self, currencyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter"
}

### last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.lobby.page.ls_lobby_header.CreditsProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.CreditsProvider._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.CreditsProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.CreditsProvider.doAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.CreditsProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.CreditsProvider.fillModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.CreditsProvider — INHERITS → gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- last_stand.gui.impl.lobby.page.ls_lobby_header.CrystalProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.CrystalProvider._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.CrystalProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.CrystalProvider.doAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.CrystalProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.CrystalProvider.fillModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.CrystalProvider — INHERITS → gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter._FightStartPresenter__createTooltipText (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter._FightStartPresenter__onUpdatePrbControls (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter._getListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter._onFightButtonUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.page.ls_lobby_header.FightStartPresenter — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.page.ls_lobby_header.FreeXpProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.FreeXpProvider._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.FreeXpProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.FreeXpProvider.doAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.FreeXpProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.FreeXpProvider.fillModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.FreeXpProvider — INHERITS → gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- last_stand.gui.impl.lobby.page.ls_lobby_header.GoldProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.GoldProvider._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.GoldProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.GoldProvider.doAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.GoldProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.GoldProvider.fillModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.GoldProvider — INHERITS → gui.impl.lobby.page.wallet_presenter.CurrencyStatusProvider (Runtime class __bases__)
- last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter._HeaderStatePresenter__onStateChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter._HeaderStatePresenter__processRouteChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter.getRouterModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.page.ls_lobby_header.HeaderStatePresenter — INHERITS → gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- last_stand.gui.impl.lobby.page.ls_lobby_header.LSLobbyHeader — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.LSLobbyHeader._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.LSLobbyHeader — INHERITS → gui.impl.lobby.page.lobby_header.LobbyHeader (Runtime class __bases__)
- last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader.setOldStyleViewFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.page.ls_lobby_header.LobbyHeader — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter._NavigationPresenter__onInfoAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter._NavigationPresenter__onNavigate (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter._NavigationPresenter__processRouteChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter._NavigationPresenter__routeChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.page.ls_lobby_header.NavigationPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__getBattleStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__onControlsDisable (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__onControlsEnable (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__onSetPrebattleCoolDown (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__onUpdatePrbControls (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__processMMActiveTestConfirm (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__setBattleButtonAlwaysOn (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__setStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__setVehicleInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._PrebattlePresenter__startBattleHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._getListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._onAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._onArenaCreated (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._onPlatoonMembersUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter._onPrebattleUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter.onArenaJoinFailure (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter.onDequeued (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter.onEnqueueError (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter.onEnqueued (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter.onKickedFromArena (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter.onKickedFromQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PrebattlePresenter — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter._PremShopPresenter__onOpenExternalPremiumShop (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter._PremShopPresenter__onPremShopUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.page.ls_lobby_header.PremShopPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenAccountDashboard (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenPremium (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__onOpenWotPlus (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__onPremiumChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__onUserInfoUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__setBadge (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__setModelBenefits (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__setModelBenefitsList (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__updateAnonymizedState (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__updateBadgeInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__updateClanInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__updatePremiumInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__updateSteamEmailStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__updateUserInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._UserAccountPresenter__updateWotPlusInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._onConfigModelUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.page.ls_lobby_header.UserAccountPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.page.ls_lobby_header.VehiclesInfoPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter._WalletPresenter__onCurrenciesUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter._WalletPresenter__onCurrencyAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter._WalletPresenter__onCurrencyChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.page.ls_lobby_header.WalletPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:15Z | runtime_introspection | Read-only REPL inventory: 124 symbols and 128 relationships.

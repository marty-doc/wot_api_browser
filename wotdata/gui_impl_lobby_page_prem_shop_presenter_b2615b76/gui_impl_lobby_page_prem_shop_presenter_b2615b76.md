# gui.impl.lobby.page.prem_shop_presenter runtime API

- Module: gui.impl.lobby.page.prem_shop_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:27Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### gui.impl.lobby.page.prem_shop_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "ILoginManager", 
    "OpenLinkEvent", 
    "PremShopPresenter", 
    "PremiumShopModel", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "g_eventBus"
  ]
}

### gui.impl.lobby.page.prem_shop_presenter.EVENT_BUS_SCOPE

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

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.addOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.checkWgcCouldRetry

- Kind: method
- Signature: (self, loginStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.clearPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.clearToken2Preference

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.getPreference

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.getWgcPublication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.initiateLogin

- Kind: method
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.initiateRelogin

- Kind: method
- Signature: (self, login, token2, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.isWgcSteam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.removeOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.servers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.stopWgc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.tryPrepareWGCLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.tryWgcLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.wgcAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.writePeripheryLifetime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.ILoginManager.writePreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ILoginManager"
}

### gui.impl.lobby.page.prem_shop_presenter.OpenLinkEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "CLAN_CREATE", 
    "CLAN_RULES", 
    "CLAN_SEARCH", 
    "FIRE_EXTINGUISHERHELP_HELP", 
    "FORT_DESC", 
    "FRONTLINE_CHANGES", 
    "GLOBAL_MAP_CAP", 
    "GLOBAL_MAP_PROMO", 
    "GLOBAL_MAP_PROMO_SUMMARY", 
    "GLOBAL_MAP_SUMMARY", 
    "INVIETES_MANAGEMENT", 
    "LOOT_BOXES_LIST", 
    "MEDKIT_HELP", 
    "MIGRATION", 
    "OPEN_BUNDLE_STEPS", 
    "PARSED", 
    "PAYMENT", 
    "PREM_SHOP", 
    "RECOVERY_PASSWORD", 
    "REGISTRATION", 
    "REPAIRKITHELP_HELP", 
    "REPORT_CONTENT", 
    "SECURITY_SETTINGS", 
    "SPECIFIED", 
    "STEAM_SUBSCRIPTION_MANAGEMENT", 
    "SUPPORT", 
    "TOKEN_SHOP", 
    "WOT_PLUS_SHOP", 
    "WOT_PLUS_STEAM_SHOP"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter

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

### gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter._PremShopPresenter__onOpenExternalPremiumShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter"
}

### gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter._PremShopPresenter__onPremShopUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter"
}

### gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter"
}

### gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter"
}

### gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter"
}

### gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getIsPremiumShop", 
    "onOpenExternalPremiumShop", 
    "setIsPremiumShop"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel"
}

### gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel.getIsPremiumShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel"
}

### gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel.setIsPremiumShop

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

### gui.impl.lobby.page.prem_shop_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.prem_shop_presenter.ViewComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.page.prem_shop_presenter.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.fini (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.getPreference (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.init (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.stopWgc (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.writePreferences (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_PROPERTY → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_PROPERTY → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.servers (Runtime property descriptor)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — DECLARES_PROPERTY → gui.impl.lobby.page.prem_shop_presenter.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.impl.lobby.page.prem_shop_presenter.ILoginManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.prem_shop_presenter.OpenLinkEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter._PremShopPresenter__onOpenExternalPremiumShop (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter._PremShopPresenter__onPremShopUpdate (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter — DECLARES_PROPERTY → gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.prem_shop_presenter.PremShopPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel.getIsPremiumShop (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel.setIsPremiumShop (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.PremiumShopModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.prem_shop_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.prem_shop_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.prem_shop_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.prem_shop_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.prem_shop_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:52Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 57 relationships.

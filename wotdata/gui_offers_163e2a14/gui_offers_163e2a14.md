# gui.offers runtime API

- Module: gui.offers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:31Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### gui.offers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "IOffersBannerController", 
    "IOffersDataProvider", 
    "IOffersNovelty", 
    "OffersBannerController", 
    "OffersDataProvider", 
    "OffersNovelty", 
    "data_provider", 
    "getOffersConfig", 
    "offers_banner_controller", 
    "offers_novelty"
  ]
}

### gui.offers.IOffersBannerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "fini", 
    "hideBanners", 
    "init", 
    "isEnabled", 
    "onHideBanners", 
    "onShowBanners", 
    "showBanners"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.offers.IOffersBannerController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersBannerController"
}

### gui.offers.IOffersBannerController.hideBanners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersBannerController"
}

### gui.offers.IOffersBannerController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersBannerController"
}

### gui.offers.IOffersBannerController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersBannerController"
}

### gui.offers.IOffersBannerController.showBanners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersBannerController"
}

### gui.offers.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.offers.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersDataProvider"
}

### gui.offers.IOffersNovelty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "saveAsSeen"
  ], 
  "bases": [
    "skeletons.gui.INovelty"
  ]
}

### gui.offers.IOffersNovelty.saveAsSeen

- Kind: method
- Signature: (self, offerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.IOffersNovelty"
}

### gui.offers.OffersBannerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_OffersBannerController__hasNotSeenOffers", 
    "_OffersBannerController__iNotSeenOffers", 
    "_OffersBannerController__isHangarViewLoaded", 
    "_OffersBannerController__limitedUIController", 
    "_OffersBannerController__subscribeLui", 
    "_OffersBannerController__unsubscribeLui", 
    "_appLoader", 
    "_connMgr", 
    "_loadBanners", 
    "_lobbyContext", 
    "_offersProvider", 
    "_onConnected", 
    "_onServerSettingsChanged", 
    "_serverSettings", 
    "fini", 
    "hideBanners", 
    "init", 
    "isEnabled", 
    "showBanners"
  ], 
  "bases": [
    "skeletons.gui.offers.IOffersBannerController"
  ]
}

### gui.offers.OffersBannerController._OffersBannerController__hasNotSeenOffers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersBannerController"
}

### gui.offers.OffersBannerController._OffersBannerController__iNotSeenOffers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersBannerController"
}

### gui.offers.OffersBannerController._OffersBannerController__isHangarViewLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.OffersBannerController"
}

### gui.offers.OffersBannerController._OffersBannerController__subscribeLui

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersBannerController"
}

### gui.offers.OffersBannerController._OffersBannerController__unsubscribeLui

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersBannerController"
}

### gui.offers.OffersBannerController._loadBanners

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersBannerController"
}

### gui.offers.OffersBannerController._onConnected

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersBannerController"
}

### gui.offers.OffersBannerController._onServerSettingsChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersBannerController"
}

### gui.offers.OffersBannerController._serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.OffersBannerController"
}

### gui.offers.OffersBannerController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersBannerController"
}

### gui.offers.OffersBannerController.hideBanners

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersBannerController"
}

### gui.offers.OffersBannerController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersBannerController"
}

### gui.offers.OffersBannerController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersBannerController"
}

### gui.offers.OffersBannerController.showBanners

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersBannerController"
}

### gui.offers.OffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_OffersDataProvider__iAvailableOffersByToken", 
    "_checkAvailableOffersChanged", 
    "_connMgr", 
    "_ioffers", 
    "_itemsCache", 
    "_lobbyContext", 
    "_makeOffer", 
    "_notify", 
    "_onConnected", 
    "_onDisconnected", 
    "_onServerSettingsChange", 
    "_onServerSettingsChanged", 
    "_readyToNotify", 
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "skeletons.gui.offers.IOffersDataProvider"
  ]
}

### gui.offers.OffersDataProvider._OffersDataProvider__iAvailableOffersByToken

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider._checkAvailableOffersChanged

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider._ioffers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider._makeOffer

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider._notify

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider._onConnected

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider._onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider._onServerSettingsChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider._onServerSettingsChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider._readyToNotify

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.getOffer

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.getOfferByToken

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.iAvailableOffers

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.iUnlockedOffers

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.isBannerSeen

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.isCdnResourcesReady

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersDataProvider"
}

### gui.offers.OffersNovelty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_OffersNovelty__clearNotActiveOffers", 
    "_OffersNovelty__getViewedOffers", 
    "_OffersNovelty__setViewedOffers", 
    "_OffersNovelty__updateNewOffers", 
    "_OffersNovelty__updateNovelty", 
    "_connMgr", 
    "_lobbyContext", 
    "_offersProvider", 
    "_onConnected", 
    "_onServerSettingsChanged", 
    "_serverSettings", 
    "fini", 
    "init", 
    "noveltyCount", 
    "saveAsSeen", 
    "setAsSeen", 
    "showNovelty"
  ], 
  "bases": [
    "skeletons.gui.offers.IOffersNovelty"
  ]
}

### gui.offers.OffersNovelty._OffersNovelty__clearNotActiveOffers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersNovelty"
}

### gui.offers.OffersNovelty._OffersNovelty__getViewedOffers

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersNovelty"
}

### gui.offers.OffersNovelty._OffersNovelty__setViewedOffers

- Kind: method
- Signature: (viewedOffers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersNovelty"
}

### gui.offers.OffersNovelty._OffersNovelty__updateNewOffers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersNovelty"
}

### gui.offers.OffersNovelty._OffersNovelty__updateNovelty

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersNovelty"
}

### gui.offers.OffersNovelty._onConnected

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersNovelty"
}

### gui.offers.OffersNovelty._onServerSettingsChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersNovelty"
}

### gui.offers.OffersNovelty._serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.OffersNovelty"
}

### gui.offers.OffersNovelty.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersNovelty"
}

### gui.offers.OffersNovelty.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersNovelty"
}

### gui.offers.OffersNovelty.noveltyCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.OffersNovelty"
}

### gui.offers.OffersNovelty.saveAsSeen

- Kind: method
- Signature: (self, offerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersNovelty"
}

### gui.offers.OffersNovelty.setAsSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.offers.OffersNovelty"
}

### gui.offers.OffersNovelty.showNovelty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.OffersNovelty"
}

### gui.offers.getOffersConfig

- Kind: function
- Signature: (manager)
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

- gui.offers.IOffersBannerController — DECLARES_METHOD → gui.offers.IOffersBannerController.fini (Runtime class dictionary)
- gui.offers.IOffersBannerController — DECLARES_METHOD → gui.offers.IOffersBannerController.hideBanners (Runtime class dictionary)
- gui.offers.IOffersBannerController — DECLARES_METHOD → gui.offers.IOffersBannerController.init (Runtime class dictionary)
- gui.offers.IOffersBannerController — DECLARES_METHOD → gui.offers.IOffersBannerController.isEnabled (Runtime class dictionary)
- gui.offers.IOffersBannerController — DECLARES_METHOD → gui.offers.IOffersBannerController.showBanners (Runtime class dictionary)
- gui.offers.IOffersBannerController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.fini (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.init (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.start (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.stop (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_METHOD → gui.offers.IOffersDataProvider.update (Runtime class dictionary)
- gui.offers.IOffersDataProvider — DECLARES_PROPERTY → gui.offers.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.offers.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.offers.IOffersNovelty — DECLARES_METHOD → gui.offers.IOffersNovelty.saveAsSeen (Runtime class dictionary)
- gui.offers.IOffersNovelty — INHERITS → skeletons.gui.INovelty (Runtime class __bases__)
- gui.offers.OffersBannerController — DECLARES_METHOD → gui.offers.OffersBannerController._OffersBannerController__hasNotSeenOffers (Runtime class dictionary)
- gui.offers.OffersBannerController — DECLARES_METHOD → gui.offers.OffersBannerController._OffersBannerController__iNotSeenOffers (Runtime class dictionary)
- gui.offers.OffersBannerController — DECLARES_METHOD → gui.offers.OffersBannerController._OffersBannerController__subscribeLui (Runtime class dictionary)
- gui.offers.OffersBannerController — DECLARES_METHOD → gui.offers.OffersBannerController._OffersBannerController__unsubscribeLui (Runtime class dictionary)
- gui.offers.OffersBannerController — DECLARES_METHOD → gui.offers.OffersBannerController._loadBanners (Runtime class dictionary)
- gui.offers.OffersBannerController — DECLARES_METHOD → gui.offers.OffersBannerController._onConnected (Runtime class dictionary)
- gui.offers.OffersBannerController — DECLARES_METHOD → gui.offers.OffersBannerController._onServerSettingsChanged (Runtime class dictionary)
- gui.offers.OffersBannerController — DECLARES_METHOD → gui.offers.OffersBannerController.fini (Runtime class dictionary)
- gui.offers.OffersBannerController — DECLARES_METHOD → gui.offers.OffersBannerController.hideBanners (Runtime class dictionary)
- gui.offers.OffersBannerController — DECLARES_METHOD → gui.offers.OffersBannerController.init (Runtime class dictionary)
- gui.offers.OffersBannerController — DECLARES_METHOD → gui.offers.OffersBannerController.isEnabled (Runtime class dictionary)
- gui.offers.OffersBannerController — DECLARES_METHOD → gui.offers.OffersBannerController.showBanners (Runtime class dictionary)
- gui.offers.OffersBannerController — DECLARES_PROPERTY → gui.offers.OffersBannerController._OffersBannerController__isHangarViewLoaded (Runtime property descriptor)
- gui.offers.OffersBannerController — DECLARES_PROPERTY → gui.offers.OffersBannerController._serverSettings (Runtime property descriptor)
- gui.offers.OffersBannerController — INHERITS → skeletons.gui.offers.IOffersBannerController (Runtime class __bases__)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider._OffersDataProvider__iAvailableOffersByToken (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider._checkAvailableOffersChanged (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider._ioffers (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider._makeOffer (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider._notify (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider._onConnected (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider._onDisconnected (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider._onServerSettingsChange (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider._onServerSettingsChanged (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.fini (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.getOffer (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.init (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.start (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.stop (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_METHOD → gui.offers.OffersDataProvider.update (Runtime class dictionary)
- gui.offers.OffersDataProvider — DECLARES_PROPERTY → gui.offers.OffersDataProvider._readyToNotify (Runtime property descriptor)
- gui.offers.OffersDataProvider — DECLARES_PROPERTY → gui.offers.OffersDataProvider.isSynced (Runtime property descriptor)
- gui.offers.OffersDataProvider — INHERITS → skeletons.gui.offers.IOffersDataProvider (Runtime class __bases__)
- gui.offers.OffersNovelty — DECLARES_METHOD → gui.offers.OffersNovelty._OffersNovelty__clearNotActiveOffers (Runtime class dictionary)
- gui.offers.OffersNovelty — DECLARES_METHOD → gui.offers.OffersNovelty._OffersNovelty__getViewedOffers (Runtime class dictionary)
- gui.offers.OffersNovelty — DECLARES_METHOD → gui.offers.OffersNovelty._OffersNovelty__setViewedOffers (Runtime class dictionary)
- gui.offers.OffersNovelty — DECLARES_METHOD → gui.offers.OffersNovelty._OffersNovelty__updateNewOffers (Runtime class dictionary)
- gui.offers.OffersNovelty — DECLARES_METHOD → gui.offers.OffersNovelty._OffersNovelty__updateNovelty (Runtime class dictionary)
- gui.offers.OffersNovelty — DECLARES_METHOD → gui.offers.OffersNovelty._onConnected (Runtime class dictionary)
- gui.offers.OffersNovelty — DECLARES_METHOD → gui.offers.OffersNovelty._onServerSettingsChanged (Runtime class dictionary)
- gui.offers.OffersNovelty — DECLARES_METHOD → gui.offers.OffersNovelty.fini (Runtime class dictionary)
- gui.offers.OffersNovelty — DECLARES_METHOD → gui.offers.OffersNovelty.init (Runtime class dictionary)
- gui.offers.OffersNovelty — DECLARES_METHOD → gui.offers.OffersNovelty.saveAsSeen (Runtime class dictionary)
- gui.offers.OffersNovelty — DECLARES_METHOD → gui.offers.OffersNovelty.setAsSeen (Runtime class dictionary)
- gui.offers.OffersNovelty — DECLARES_PROPERTY → gui.offers.OffersNovelty._serverSettings (Runtime property descriptor)
- gui.offers.OffersNovelty — DECLARES_PROPERTY → gui.offers.OffersNovelty.noveltyCount (Runtime property descriptor)
- gui.offers.OffersNovelty — DECLARES_PROPERTY → gui.offers.OffersNovelty.showNovelty (Runtime property descriptor)
- gui.offers.OffersNovelty — INHERITS → skeletons.gui.offers.IOffersNovelty (Runtime class __bases__)
- gui.offers — IMPORTS → gui.offers.data_provider (Runtime module namespace reference)
- gui.offers — IMPORTS → gui.offers.offers_banner_controller (Runtime module namespace reference)
- gui.offers — IMPORTS → gui.offers.offers_novelty (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:31Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 93 relationships.

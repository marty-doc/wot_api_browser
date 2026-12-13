# skeletons.gui.offers runtime API

- Module: skeletons.gui.offers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:02Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### skeletons.gui.offers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "INovelty", 
    "IOffersBannerController", 
    "IOffersDataProvider", 
    "IOffersNovelty", 
    "absolute_import", 
    "typing"
  ]
}

### skeletons.gui.offers.INovelty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "fini", 
    "init", 
    "noveltyCount", 
    "onUpdated", 
    "setAsSeen", 
    "showNovelty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.offers.INovelty.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.INovelty"
}

### skeletons.gui.offers.INovelty.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.INovelty"
}

### skeletons.gui.offers.INovelty.noveltyCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.offers.INovelty"
}

### skeletons.gui.offers.INovelty.setAsSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.INovelty"
}

### skeletons.gui.offers.INovelty.showNovelty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.offers.INovelty"
}

### skeletons.gui.offers.IOffersBannerController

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

### skeletons.gui.offers.IOffersBannerController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersBannerController"
}

### skeletons.gui.offers.IOffersBannerController.hideBanners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersBannerController"
}

### skeletons.gui.offers.IOffersBannerController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersBannerController"
}

### skeletons.gui.offers.IOffersBannerController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersBannerController"
}

### skeletons.gui.offers.IOffersBannerController.showBanners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersBannerController"
}

### skeletons.gui.offers.IOffersDataProvider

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

### skeletons.gui.offers.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

### skeletons.gui.offers.IOffersNovelty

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

### skeletons.gui.offers.IOffersNovelty.saveAsSeen

- Kind: method
- Signature: (self, offerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.offers.IOffersNovelty"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.offers.INovelty — DECLARES_METHOD → skeletons.gui.offers.INovelty.fini (Runtime class dictionary)
- skeletons.gui.offers.INovelty — DECLARES_METHOD → skeletons.gui.offers.INovelty.init (Runtime class dictionary)
- skeletons.gui.offers.INovelty — DECLARES_METHOD → skeletons.gui.offers.INovelty.setAsSeen (Runtime class dictionary)
- skeletons.gui.offers.INovelty — DECLARES_PROPERTY → skeletons.gui.offers.INovelty.noveltyCount (Runtime property descriptor)
- skeletons.gui.offers.INovelty — DECLARES_PROPERTY → skeletons.gui.offers.INovelty.showNovelty (Runtime property descriptor)
- skeletons.gui.offers.INovelty — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.offers.IOffersBannerController — DECLARES_METHOD → skeletons.gui.offers.IOffersBannerController.fini (Runtime class dictionary)
- skeletons.gui.offers.IOffersBannerController — DECLARES_METHOD → skeletons.gui.offers.IOffersBannerController.hideBanners (Runtime class dictionary)
- skeletons.gui.offers.IOffersBannerController — DECLARES_METHOD → skeletons.gui.offers.IOffersBannerController.init (Runtime class dictionary)
- skeletons.gui.offers.IOffersBannerController — DECLARES_METHOD → skeletons.gui.offers.IOffersBannerController.isEnabled (Runtime class dictionary)
- skeletons.gui.offers.IOffersBannerController — DECLARES_METHOD → skeletons.gui.offers.IOffersBannerController.showBanners (Runtime class dictionary)
- skeletons.gui.offers.IOffersBannerController — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.fini (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.getOffer (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.init (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.start (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.stop (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_METHOD → skeletons.gui.offers.IOffersDataProvider.update (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider — DECLARES_PROPERTY → skeletons.gui.offers.IOffersDataProvider.isSynced (Runtime property descriptor)
- skeletons.gui.offers.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.offers.IOffersNovelty — DECLARES_METHOD → skeletons.gui.offers.IOffersNovelty.saveAsSeen (Runtime class dictionary)
- skeletons.gui.offers.IOffersNovelty — INHERITS → skeletons.gui.INovelty (Runtime class __bases__)
- skeletons.gui.offers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:02Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 36 relationships.

# account_helpers.offers.events_data runtime API

- Module: account_helpers.offers.events_data
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:15Z
- Symbols: 126
- Resources: 0

## Runtime symbols

### account_helpers.offers.events_data

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "CDN_KEY", 
    "Currency", 
    "DEFAULT_PRIORITY", 
    "IItemsCache", 
    "IOffersDataProvider", 
    "OFFER_BONUSES_PRIORITY", 
    "OfferEventData", 
    "OfferGift", 
    "PREMIUM_ENTITLEMENTS", 
    "R", 
    "RentType", 
    "VehiclesBonus", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getClientLanguage", 
    "getGfImagePath", 
    "getOfferBonuses", 
    "logging", 
    "time", 
    "time_utils", 
    "typing", 
    "viewitems"
  ]
}

### account_helpers.offers.events_data.CDN_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.offers.events_data.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### account_helpers.offers.events_data.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### account_helpers.offers.events_data.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.DEFAULT_PRIORITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.offers.events_data.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### account_helpers.offers.events_data.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.IItemsCache"
}

### account_helpers.offers.events_data.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.IItemsCache"
}

### account_helpers.offers.events_data.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.IItemsCache"
}

### account_helpers.offers.events_data.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### account_helpers.offers.events_data.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "mainTokenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cdnRelativePath", 
      "relative"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

### account_helpers.offers.events_data.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.OfferEventData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_data", 
    "_id", 
    "_itemsCache", 
    "_langCode", 
    "_offersProvider", 
    "_receivedGifts", 
    "_tokensCache", 
    "availableGifts", 
    "availableGiftsCount", 
    "availableTokens", 
    "cdnBannerLogoPath", 
    "cdnGiftsBackgroundPath", 
    "cdnGiftsTokenImgPath", 
    "cdnLocFilePath", 
    "cdnLogoPath", 
    "cdnSignBigImgPath", 
    "cdnSignSmallImgPath", 
    "clicksCount", 
    "expiration", 
    "getAllGifts", 
    "getFinishTime", 
    "getFinishTimeLeft", 
    "getFirstGift", 
    "getGift", 
    "getGiftAvailableCount", 
    "giftToken", 
    "giftTokenCount", 
    "id", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isOutOfDate", 
    "isOutOfLimit", 
    "priority", 
    "showBanner", 
    "showInGUI", 
    "showPrice", 
    "showWhenZeroCurrency", 
    "token"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.offers.events_data.OfferEventData._receivedGifts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData._tokensCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.availableGifts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.availableGiftsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.availableTokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.cdnBannerLogoPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.cdnGiftsBackgroundPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.cdnGiftsTokenImgPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.cdnLocFilePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.cdnLogoPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.cdnSignBigImgPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.cdnSignSmallImgPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.clicksCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.expiration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.getAllGifts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.OfferEventData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.OfferEventData.getFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.OfferEventData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.OfferEventData.getFinishTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.OfferEventData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.OfferEventData.getFirstGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.OfferEventData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.OfferEventData.getGift

- Kind: method
- Signature: (self, giftID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.OfferEventData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "giftID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.OfferEventData.getGiftAvailableCount

- Kind: method
- Signature: (self, giftID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.OfferEventData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "giftID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.OfferEventData.giftToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.giftTokenCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.isOfferAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.isOfferUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.isOutOfDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.isOutOfLimit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.priority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.showBanner

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.showInGUI

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.showPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.showWhenZeroCurrency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferEventData.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

### account_helpers.offers.events_data.OfferGift

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_langCode", 
    "bonus", 
    "bonusType", 
    "bonuses", 
    "buttonLabel", 
    "cdnIconPath", 
    "cdnImagePath", 
    "cdnLocFilePath", 
    "description", 
    "fromCdn", 
    "giftCount", 
    "highlight", 
    "icon", 
    "id", 
    "inventoryCount", 
    "isDisabled", 
    "isVehicle", 
    "isWithSlotBonus", 
    "limit", 
    "nationFlag", 
    "price", 
    "rawBonuses", 
    "rentType", 
    "rentValue", 
    "title"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.offers.events_data.OfferGift.bonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.bonusType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.buttonLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.cdnIconPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.cdnImagePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.cdnLocFilePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.fromCdn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.giftCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.highlight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.isVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.isWithSlotBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.limit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.OfferGift", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.OfferGift.nationFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.rawBonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.rentType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.rentValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.OfferGift.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

### account_helpers.offers.events_data.PREMIUM_ENTITLEMENTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL_TYPES", 
    "BASIC", 
    "PLUS", 
    "VIP"
  ], 
  "bases": []
}

### account_helpers.offers.events_data.RentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.offers.events_data.VehiclesBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### account_helpers.offers.events_data.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicle", 
      "vehInfo", 
      "iconSize", 
      "align", 
      "withCounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small", 
      "right", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus._VehiclesBonus__getVehicleVO

- Kind: method
- Signature: (self, vehicle, vehicleInfo, iconGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "vehicleInfo", 
      "iconGetter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.checkIsCompensatedVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.compensation

- Kind: method
- Signature: (self, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.getRentBattles

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.getRentCycle

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.getRentDays

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.getRentInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.getRentSeason

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.getRentWins

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.getTmanRoleLevel

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2088, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.getVehiclesCrewBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.isNonZeroCompensation

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.isRentVehicle

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.VehiclesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### account_helpers.offers.events_data.getClientLanguage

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.getGfImagePath

- Kind: function
- Signature: (imgPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "imgPath"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/__init__.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.getOfferBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "value", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.offers.events_data.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- account_helpers.offers.events_data.Currency — DECLARES_METHOD → account_helpers.offers.events_data.Currency.convertExternal (Runtime class dictionary)
- account_helpers.offers.events_data.Currency — DECLARES_METHOD → account_helpers.offers.events_data.Currency.currencyExternalName (Runtime class dictionary)
- account_helpers.offers.events_data.Currency — DECLARES_METHOD → account_helpers.offers.events_data.Currency.currencyInternalName (Runtime class dictionary)
- account_helpers.offers.events_data.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.offers.events_data.IItemsCache — DECLARES_METHOD → account_helpers.offers.events_data.IItemsCache.fini (Runtime class dictionary)
- account_helpers.offers.events_data.IItemsCache — DECLARES_METHOD → account_helpers.offers.events_data.IItemsCache.init (Runtime class dictionary)
- account_helpers.offers.events_data.IItemsCache — DECLARES_METHOD → account_helpers.offers.events_data.IItemsCache.onDisconnected (Runtime class dictionary)
- account_helpers.offers.events_data.IItemsCache — DECLARES_METHOD → account_helpers.offers.events_data.IItemsCache.update (Runtime class dictionary)
- account_helpers.offers.events_data.IItemsCache — DECLARES_PROPERTY → account_helpers.offers.events_data.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- account_helpers.offers.events_data.IItemsCache — DECLARES_PROPERTY → account_helpers.offers.events_data.IItemsCache.items (Runtime property descriptor)
- account_helpers.offers.events_data.IItemsCache — DECLARES_PROPERTY → account_helpers.offers.events_data.IItemsCache.waitForSync (Runtime property descriptor)
- account_helpers.offers.events_data.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.fini (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.getOffer (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.init (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.start (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.stop (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_METHOD → account_helpers.offers.events_data.IOffersDataProvider.update (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider — DECLARES_PROPERTY → account_helpers.offers.events_data.IOffersDataProvider.isSynced (Runtime property descriptor)
- account_helpers.offers.events_data.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.offers.events_data.OfferEventData — DECLARES_METHOD → account_helpers.offers.events_data.OfferEventData.getAllGifts (Runtime class dictionary)
- account_helpers.offers.events_data.OfferEventData — DECLARES_METHOD → account_helpers.offers.events_data.OfferEventData.getFinishTime (Runtime class dictionary)
- account_helpers.offers.events_data.OfferEventData — DECLARES_METHOD → account_helpers.offers.events_data.OfferEventData.getFinishTimeLeft (Runtime class dictionary)
- account_helpers.offers.events_data.OfferEventData — DECLARES_METHOD → account_helpers.offers.events_data.OfferEventData.getFirstGift (Runtime class dictionary)
- account_helpers.offers.events_data.OfferEventData — DECLARES_METHOD → account_helpers.offers.events_data.OfferEventData.getGift (Runtime class dictionary)
- account_helpers.offers.events_data.OfferEventData — DECLARES_METHOD → account_helpers.offers.events_data.OfferEventData.getGiftAvailableCount (Runtime class dictionary)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData._receivedGifts (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData._tokensCache (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.availableGifts (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.availableGiftsCount (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.availableTokens (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.cdnBannerLogoPath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.cdnGiftsBackgroundPath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.cdnGiftsTokenImgPath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.cdnLocFilePath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.cdnLogoPath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.cdnSignBigImgPath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.cdnSignSmallImgPath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.clicksCount (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.expiration (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.giftToken (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.giftTokenCount (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.id (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.isOfferAvailable (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.isOfferUnlocked (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.isOutOfDate (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.isOutOfLimit (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.priority (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.showBanner (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.showInGUI (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.showPrice (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.showWhenZeroCurrency (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferEventData.token (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.offers.events_data.OfferGift — DECLARES_METHOD → account_helpers.offers.events_data.OfferGift.limit (Runtime class dictionary)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.bonus (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.bonusType (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.bonuses (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.buttonLabel (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.cdnIconPath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.cdnImagePath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.cdnLocFilePath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.description (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.fromCdn (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.giftCount (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.highlight (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.icon (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.id (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.inventoryCount (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.isDisabled (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.isVehicle (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.isWithSlotBonus (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.nationFlag (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.price (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.rawBonuses (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.rentType (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.rentValue (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — DECLARES_PROPERTY → account_helpers.offers.events_data.OfferGift.title (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.offers.events_data.RentType — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.compensation (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.format (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.formatValue (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.formattedList (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.getIcon (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.getIconLabel (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.getRentBattles (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.getRentCycle (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.getRentDays (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.getRentInfo (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.getRentSeason (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.getRentWins (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.getVehicles (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — DECLARES_METHOD → account_helpers.offers.events_data.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.events_data — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.offers.events_data — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- account_helpers.offers.events_data — IMPORTS → helpers.dependency (Runtime module namespace reference)
- account_helpers.offers.events_data — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- account_helpers.offers.events_data — IMPORTS → logging (Runtime module namespace reference)
- account_helpers.offers.events_data — IMPORTS → time (Runtime module namespace reference)
- account_helpers.offers.events_data — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:15Z | runtime_introspection | Read-only REPL inventory: 126 symbols and 124 relationships.

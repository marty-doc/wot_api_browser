# gui.impl.lobby.offers.offer_gifts_window runtime API

- Module: gui.impl.lobby.offers.offer_gifts_window
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:26Z
- Symbols: 276
- Resources: 0

## Runtime symbols

### gui.impl.lobby.offers.offer_gifts_window

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BONUSES_WITHOUT_COUNTER", 
    "CachePrefetchResult", 
    "Currency", 
    "GiftModel", 
    "IEventsCache", 
    "IExternalLinksController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "IOffersNovelty", 
    "OfferGiftsView", 
    "OfferGiftsWindow", 
    "OfferModel", 
    "PREMIUM_ENTITLEMENTS", 
    "R", 
    "RENT_TYPE_TO_MODEL_CONSTANT", 
    "ReceiveOfferGiftProcessor", 
    "RentType", 
    "ResMgr", 
    "STORAGE_CONSTANTS", 
    "SystemMessages", 
    "ViewImpl", 
    "ViewSettings", 
    "Waiting", 
    "WindowFlags", 
    "WindowImpl", 
    "_logger", 
    "adisp_async", 
    "adisp_process", 
    "awaitNextFrame", 
    "backport", 
    "dependency", 
    "event_dispatcher", 
    "g_playerEvents", 
    "getGfImagePath", 
    "logging", 
    "partial", 
    "time_utils"
  ]
}

### gui.impl.lobby.offers.offer_gifts_window.CachePrefetchResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "BUSY", 
    "CACHE_SYNC_TIMEOUT", 
    "CLOSED", 
    "FAIL", 
    "MGR_SYNC_TIMEOUT", 
    "RESTART", 
    "SUCCESS", 
    "WRONG_CONFIG"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.offers.offer_gifts_window.Currency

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

### gui.impl.lobby.offers.offer_gifts_window.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Currency", 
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

### gui.impl.lobby.offers.offer_gifts_window.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Currency", 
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

### gui.impl.lobby.offers.offer_gifts_window.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Currency", 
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

### gui.impl.lobby.offers.offer_gifts_window.GiftModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "RENT_TYPE_BATTLES", 
    "RENT_TYPE_NO", 
    "RENT_TYPE_TIME", 
    "RENT_TYPE_WINS", 
    "_initialize", 
    "getAvailableCount", 
    "getButtonLabel", 
    "getCount", 
    "getDescription", 
    "getHighlight", 
    "getIcon", 
    "getId", 
    "getInventoryCount", 
    "getIsDisabled", 
    "getIsNotEnoughMoney", 
    "getNationFlag", 
    "getPrice", 
    "getRentType", 
    "getRentValue", 
    "getTitle", 
    "setAvailableCount", 
    "setButtonLabel", 
    "setCount", 
    "setDescription", 
    "setHighlight", 
    "setIcon", 
    "setId", 
    "setInventoryCount", 
    "setIsDisabled", 
    "setIsNotEnoughMoney", 
    "setNationFlag", 
    "setPrice", 
    "setRentType", 
    "setRentValue", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getAvailableCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getButtonLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getInventoryCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getIsNotEnoughMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getNationFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getRentType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getRentValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setAvailableCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setButtonLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setHighlight

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setInventoryCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setIsNotEnoughMoney

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setNationFlag

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setRentType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setRentValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/gift_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

### gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "externalAllowed", 
    "getURL", 
    "open"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController.externalAllowed

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController.getURL

- Kind: method
- Signature: (self, name, params, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "params", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController.open

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IItemsCache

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

### gui.impl.lobby.offers.offer_gifts_window.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IItemsCache"
}

### gui.impl.lobby.offers.offer_gifts_window.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IItemsCache", 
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

### gui.impl.lobby.offers.offer_gifts_window.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IItemsCache", 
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

### gui.impl.lobby.offers.offer_gifts_window.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IItemsCache"
}

### gui.impl.lobby.offers.offer_gifts_window.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IItemsCache", 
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

### gui.impl.lobby.offers.offer_gifts_window.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IItemsCache", 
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

### gui.impl.lobby.offers.offer_gifts_window.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IItemsCache"
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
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

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider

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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider", 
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

### gui.impl.lobby.offers.offer_gifts_window.IOffersNovelty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "saveAsSeen"
  ], 
  "bases": [
    "skeletons.gui.INovelty"
  ]
}

### gui.impl.lobby.offers.offer_gifts_window.IOffersNovelty.saveAsSeen

- Kind: method
- Signature: (self, offerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersNovelty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_eventsCache", 
    "_externalBrowser", 
    "_finalize", 
    "_generateGifts", 
    "_getGiftResources", 
    "_initialize", 
    "_itemsCache", 
    "_lobbyContext", 
    "_offerItem", 
    "_offersNovelty", 
    "_offersProvider", 
    "_onBack", 
    "_onBecomeNonPlayer", 
    "_onGiftClicked", 
    "_onGiftConfirm", 
    "_onItemsCacheResync", 
    "_onLearnMore", 
    "_onLoading", 
    "_onOffersUpdated", 
    "_onServerSettingsRecync", 
    "_serverSettings", 
    "_setDynamicInfo", 
    "_viewModel", 
    "syncOfferResources"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gifts_window.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._generateGifts

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gifts_window.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._getGiftResources

- Kind: method
- Signature: (self, gift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gift"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gifts_window.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gifts_window.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._offerItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onBack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gifts_window.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onBecomeNonPlayer

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gifts_window.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onGiftClicked

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gifts_window.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onGiftConfirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onItemsCacheResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gifts_window.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onLearnMore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gifts_window.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onLoading

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onOffersUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gifts_window.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onServerSettingsRecync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gifts_window.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._setDynamicInfo

- Kind: method
- Signature: (self, offerModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/offer_gifts_window.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView.syncOfferResources

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_initialize", 
    "getBackground", 
    "getClicksCount", 
    "getDescription", 
    "getExpiration", 
    "getGiftsType", 
    "getId", 
    "getLearnMore", 
    "getName", 
    "getShowPrice", 
    "getSignImageLarge", 
    "getSignImageSmall", 
    "getTokens", 
    "getTokensIcon", 
    "gifts", 
    "onBack", 
    "onLearnMore", 
    "setBackground", 
    "setClicksCount", 
    "setDescription", 
    "setExpiration", 
    "setId", 
    "setLearnMore", 
    "setName", 
    "setShowPrice", 
    "setSignImageLarge", 
    "setSignImageSmall", 
    "setTokens", 
    "setTokensIcon"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getBackground

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getClicksCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getExpiration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getGiftsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getLearnMore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getShowPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getSignImageLarge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getSignImageSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getTokensIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.gifts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setBackground

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setClicksCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setExpiration

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setLearnMore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setShowPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setSignImageLarge

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setSignImageSmall

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setTokens

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setTokensIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/offers/offer_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.PREMIUM_ENTITLEMENTS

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

### gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.RentType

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

### gui.impl.lobby.offers.offer_gifts_window.STORAGE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.offers.offer_gifts_window.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewSettings"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewSettings"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewSettings"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewSettings"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewSettings"
}

### gui.impl.lobby.offers.offer_gifts_window.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### gui.impl.lobby.offers.offer_gifts_window.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.WindowImpl"
}

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.WindowImpl"
}

### gui.impl.lobby.offers.offer_gifts_window._logger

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

### gui.impl.lobby.offers.offer_gifts_window.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.offers.offer_gifts_window.awaitNextFrame

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.offers.offer_gifts_window.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.impl.lobby.offers.offer_gifts_window.getGfImagePath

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

### gui.impl.lobby.offers.offer_gifts_window.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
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

- gui.impl.lobby.offers.offer_gifts_window.CachePrefetchResult — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.Currency — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Currency — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Currency — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel._initialize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.getAvailableCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.getButtonLabel (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.getCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.getHighlight (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.getId (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.getInventoryCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.getIsNotEnoughMoney (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.getNationFlag (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.getPrice (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.getRentType (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.getRentValue (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.setAvailableCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.setButtonLabel (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.setCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.setHighlight (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.setId (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.setInventoryCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.setIsNotEnoughMoney (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.setNationFlag (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.setPrice (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.setRentType (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.setRentValue (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.GiftModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController.externalAllowed (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController.getURL (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController.open (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.IItemsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IItemsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IItemsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IItemsCache — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.fini (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.init (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.start (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.stop (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.IOffersNovelty — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.IOffersNovelty.saveAsSeen (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersNovelty — INHERITS → skeletons.gui.INovelty (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._finalize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._generateGifts (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._getGiftResources (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._initialize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onBack (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onBecomeNonPlayer (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onGiftClicked (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onGiftConfirm (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onItemsCacheResync (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onLearnMore (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onLoading (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onOffersUpdated (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onServerSettingsRecync (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._setDynamicInfo (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView.syncOfferResources (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._offerItem (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._serverSettings (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._viewModel (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel._initialize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.getBackground (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.getClicksCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.getExpiration (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.getGiftsType (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.getId (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.getLearnMore (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.getName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.getShowPrice (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.getSignImageLarge (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.getSignImageSmall (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.getTokens (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.getTokensIcon (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.setBackground (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.setClicksCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.setExpiration (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.setId (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.setLearnMore (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.setName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.setShowPrice (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.setSignImageLarge (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.setSignImageSmall (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.setTokens (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.OfferModel.setTokensIcon (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.OfferModel.gifts (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor._errorHandler (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor._request (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor._successHandler (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.RentType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.STORAGE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.ViewSettings — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.Waiting — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl — DECLARES_METHOD → gui.impl.lobby.offers.offer_gifts_window.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.offers.offer_gifts_window.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.offers.offer_gifts_window — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.offers.offer_gifts_window — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gifts_window — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gifts_window — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gifts_window — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gifts_window — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gifts_window — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gifts_window — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:26Z | runtime_introspection | Read-only REPL inventory: 276 symbols and 279 relationships.

# web.web_client_api.promo runtime API

- Module: web.web_client_api.promo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:15Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### web.web_client_api.promo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Field", 
    "IPromoController", 
    "PromoWebApi", 
    "W2CSchema", 
    "_PromoCountSchema", 
    "absolute_import", 
    "dependency", 
    "w2c", 
    "w2capi"
  ]
}

### web.web_client_api.promo.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.promo.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.Field"
}

### web.web_client_api.promo.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.Field"
}

### web.web_client_api.promo.IPromoController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "getPromoCount", 
    "getUrlWithAuthParams", 
    "isActive", 
    "isPromoOpen", 
    "isTeaserOpen", 
    "onNewTeaserReceived", 
    "onPromoCountChanged", 
    "onTeaserClosed", 
    "onTeaserShown", 
    "setNewTeaserData", 
    "setUnreadPromoCount", 
    "showFieldPost", 
    "showLastTeaserPromo", 
    "showPromo", 
    "subscribePresenter", 
    "unsubscribePresenter"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### web.web_client_api.promo.IPromoController.getPromoCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

### web.web_client_api.promo.IPromoController.getUrlWithAuthParams

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

### web.web_client_api.promo.IPromoController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

### web.web_client_api.promo.IPromoController.isPromoOpen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.promo.IPromoController"
}

### web.web_client_api.promo.IPromoController.isTeaserOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

### web.web_client_api.promo.IPromoController.setNewTeaserData

- Kind: method
- Signature: (self, teaserData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

### web.web_client_api.promo.IPromoController.setUnreadPromoCount

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

### web.web_client_api.promo.IPromoController.showFieldPost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

### web.web_client_api.promo.IPromoController.showLastTeaserPromo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

### web.web_client_api.promo.IPromoController.showPromo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

### web.web_client_api.promo.IPromoController.subscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

### web.web_client_api.promo.IPromoController.unsubscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController"
}

### web.web_client_api.promo.PromoWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_promoCtrl", 
    "getHandlers", 
    "promoCount", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.promo.PromoWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.PromoWebApi"
}

### web.web_client_api.promo.PromoWebApi.promoCount

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.PromoWebApi"
}

### web.web_client_api.promo.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.promo._PromoCountSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "count"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.promo.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.promo.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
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

- web.web_client_api.promo.Field — DECLARES_METHOD → web.web_client_api.promo.Field.hasType (Runtime class dictionary)
- web.web_client_api.promo.Field — DECLARES_METHOD → web.web_client_api.promo.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.promo.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.promo.IPromoController — DECLARES_METHOD → web.web_client_api.promo.IPromoController.getPromoCount (Runtime class dictionary)
- web.web_client_api.promo.IPromoController — DECLARES_METHOD → web.web_client_api.promo.IPromoController.getUrlWithAuthParams (Runtime class dictionary)
- web.web_client_api.promo.IPromoController — DECLARES_METHOD → web.web_client_api.promo.IPromoController.isActive (Runtime class dictionary)
- web.web_client_api.promo.IPromoController — DECLARES_METHOD → web.web_client_api.promo.IPromoController.isTeaserOpen (Runtime class dictionary)
- web.web_client_api.promo.IPromoController — DECLARES_METHOD → web.web_client_api.promo.IPromoController.setNewTeaserData (Runtime class dictionary)
- web.web_client_api.promo.IPromoController — DECLARES_METHOD → web.web_client_api.promo.IPromoController.setUnreadPromoCount (Runtime class dictionary)
- web.web_client_api.promo.IPromoController — DECLARES_METHOD → web.web_client_api.promo.IPromoController.showFieldPost (Runtime class dictionary)
- web.web_client_api.promo.IPromoController — DECLARES_METHOD → web.web_client_api.promo.IPromoController.showLastTeaserPromo (Runtime class dictionary)
- web.web_client_api.promo.IPromoController — DECLARES_METHOD → web.web_client_api.promo.IPromoController.showPromo (Runtime class dictionary)
- web.web_client_api.promo.IPromoController — DECLARES_METHOD → web.web_client_api.promo.IPromoController.subscribePresenter (Runtime class dictionary)
- web.web_client_api.promo.IPromoController — DECLARES_METHOD → web.web_client_api.promo.IPromoController.unsubscribePresenter (Runtime class dictionary)
- web.web_client_api.promo.IPromoController — DECLARES_PROPERTY → web.web_client_api.promo.IPromoController.isPromoOpen (Runtime property descriptor)
- web.web_client_api.promo.IPromoController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.promo.PromoWebApi — DECLARES_METHOD → web.web_client_api.promo.PromoWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.promo.PromoWebApi — DECLARES_METHOD → web.web_client_api.promo.PromoWebApi.promoCount (Runtime class dictionary)
- web.web_client_api.promo.PromoWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.promo.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.promo._PromoCountSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.promo — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:15Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 22 relationships.

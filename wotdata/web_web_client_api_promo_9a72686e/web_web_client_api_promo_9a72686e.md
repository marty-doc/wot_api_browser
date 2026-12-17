# web.web_client_api.promo runtime API

- Module: web.web_client_api.promo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:33Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### web.web_client_api.promo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 7, 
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
  "owner_class": "web.web_client_api.promo.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.promo.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.promo.IPromoController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "owner_class": "web.web_client_api.promo.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.promo.IPromoController.getUrlWithAuthParams

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.promo.IPromoController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "web.web_client_api.promo.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.promo.IPromoController.setNewTeaserData

- Kind: method
- Signature: (self, teaserData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teaserData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.promo.IPromoController.setUnreadPromoCount

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.promo.IPromoController.showFieldPost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.promo.IPromoController.showLastTeaserPromo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.promo.IPromoController.showPromo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "url", 
      "closeCallback", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.promo.IPromoController.subscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presentCb"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.promo.IPromoController.unsubscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.IPromoController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presentCb"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.promo.PromoWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "web.web_client_api.promo.PromoWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.promo.PromoWebApi.promoCount

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.promo.PromoWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.promo.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "attribute_count": 3, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "schema", 
      "name", 
      "finiHandlerName"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.promo.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "key", 
      "finiHandlerName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T13:15:33Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 22 relationships.

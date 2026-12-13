# web.web_client_api.ui.shop runtime API

- Module: web.web_client_api.ui.shop
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:24Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### web.web_client_api.ui.shop

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "Field", 
    "ShopWebApiMixin", 
    "W2CSchema", 
    "_OpenShopSchema", 
    "absolute_import", 
    "basestring", 
    "event_dispatcher", 
    "events", 
    "g_eventBus", 
    "hideWebBrowserOverlay", 
    "w2c"
  ]
}

### web.web_client_api.ui.shop.Field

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

### web.web_client_api.ui.shop.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.shop.Field"
}

### web.web_client_api.ui.shop.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.shop.Field"
}

### web.web_client_api.ui.shop.ShopWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "openShop", 
    "openShopExternalBrowser"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.shop.ShopWebApiMixin.openShop

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.shop.ShopWebApiMixin"
}

### web.web_client_api.ui.shop.ShopWebApiMixin.openShopExternalBrowser

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.shop.ShopWebApiMixin"
}

### web.web_client_api.ui.shop.W2CSchema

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

### web.web_client_api.ui.shop._OpenShopSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "path"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.shop.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.shop.hideWebBrowserOverlay

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.shop.w2c

- Kind: function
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

- web.web_client_api.ui.shop.Field — DECLARES_METHOD → web.web_client_api.ui.shop.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.shop.Field — DECLARES_METHOD → web.web_client_api.ui.shop.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.shop.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.shop.ShopWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.shop.ShopWebApiMixin.openShop (Runtime class dictionary)
- web.web_client_api.ui.shop.ShopWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.shop.ShopWebApiMixin.openShopExternalBrowser (Runtime class dictionary)
- web.web_client_api.ui.shop.ShopWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.shop.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.shop._OpenShopSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.shop.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.shop — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- web.web_client_api.ui.shop — IMPORTS → gui.shared.events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:24Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.

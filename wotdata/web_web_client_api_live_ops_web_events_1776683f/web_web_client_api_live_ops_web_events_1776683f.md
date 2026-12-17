# web.web_client_api.live_ops_web_events runtime API

- Module: web.web_client_api.live_ops_web_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:30Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### web.web_client_api.live_ops_web_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LiveOpsWebEventsWebApi", 
    "ShopWebApiMixin", 
    "absolute_import", 
    "w2capi"
  ]
}

### web.web_client_api.live_ops_web_events.LiveOpsWebEventsWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.shop.ShopWebApiMixin"
  ]
}

### web.web_client_api.live_ops_web_events.LiveOpsWebEventsWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.live_ops_web_events.LiveOpsWebEventsWebApi", 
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

### web.web_client_api.live_ops_web_events.ShopWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "openShop", 
    "openShopExternalBrowser"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.live_ops_web_events.ShopWebApiMixin.openShop

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.live_ops_web_events.ShopWebApiMixin", 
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

### web.web_client_api.live_ops_web_events.ShopWebApiMixin.openShopExternalBrowser

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.live_ops_web_events.ShopWebApiMixin", 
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

### web.web_client_api.live_ops_web_events.w2capi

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

- web.web_client_api.live_ops_web_events.LiveOpsWebEventsWebApi — DECLARES_METHOD → web.web_client_api.live_ops_web_events.LiveOpsWebEventsWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.live_ops_web_events.LiveOpsWebEventsWebApi — INHERITS → web.web_client_api.ui.shop.ShopWebApiMixin (Runtime class __bases__)
- web.web_client_api.live_ops_web_events.ShopWebApiMixin — DECLARES_METHOD → web.web_client_api.live_ops_web_events.ShopWebApiMixin.openShop (Runtime class dictionary)
- web.web_client_api.live_ops_web_events.ShopWebApiMixin — DECLARES_METHOD → web.web_client_api.live_ops_web_events.ShopWebApiMixin.openShopExternalBrowser (Runtime class dictionary)
- web.web_client_api.live_ops_web_events.ShopWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:30Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 5 relationships.

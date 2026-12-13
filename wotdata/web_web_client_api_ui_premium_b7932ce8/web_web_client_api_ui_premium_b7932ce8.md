# web.web_client_api.ui.premium runtime API

- Module: web.web_client_api.ui.premium
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:23Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### web.web_client_api.ui.premium

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "PremiumViewsWebApiMixin", 
    "W2CSchema", 
    "absolute_import", 
    "shared_events", 
    "w2c"
  ]
}

### web.web_client_api.ui.premium.PremiumViewsWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "openMapsBlacklistView", 
    "openPremiumDashboardWindow"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.premium.PremiumViewsWebApiMixin.openMapsBlacklistView

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.premium.PremiumViewsWebApiMixin"
}

### web.web_client_api.ui.premium.PremiumViewsWebApiMixin.openPremiumDashboardWindow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.premium.PremiumViewsWebApiMixin"
}

### web.web_client_api.ui.premium.W2CSchema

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

### web.web_client_api.ui.premium.w2c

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

- web.web_client_api.ui.premium.PremiumViewsWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.premium.PremiumViewsWebApiMixin.openMapsBlacklistView (Runtime class dictionary)
- web.web_client_api.ui.premium.PremiumViewsWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.premium.PremiumViewsWebApiMixin.openPremiumDashboardWindow (Runtime class dictionary)
- web.web_client_api.ui.premium.PremiumViewsWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.premium.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.premium — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:23Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.

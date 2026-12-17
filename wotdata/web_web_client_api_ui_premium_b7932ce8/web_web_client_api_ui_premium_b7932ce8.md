# web.web_client_api.ui.premium runtime API

- Module: web.web_client_api.ui.premium
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:48Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### web.web_client_api.ui.premium

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "attribute_count": 2, 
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
  "owner_class": "web.web_client_api.ui.premium.PremiumViewsWebApiMixin", 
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

### web.web_client_api.ui.premium.PremiumViewsWebApiMixin.openPremiumDashboardWindow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.premium.PremiumViewsWebApiMixin", 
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

### web.web_client_api.ui.premium.W2CSchema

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

### web.web_client_api.ui.premium.w2c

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

- 2026-12-17T13:15:48Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.

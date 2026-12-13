# web.web_client_api.ui.badges runtime API

- Module: web.web_client_api.ui.badges
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:20Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### web.web_client_api.ui.badges

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BadgesWebApiMixin", 
    "W2CSchema", 
    "absolute_import", 
    "shared_events", 
    "w2c"
  ]
}

### web.web_client_api.ui.badges.BadgesWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "openBadges"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.badges.BadgesWebApiMixin.openBadges

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.badges.BadgesWebApiMixin"
}

### web.web_client_api.ui.badges.W2CSchema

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

### web.web_client_api.ui.badges.w2c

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

- web.web_client_api.ui.badges.BadgesWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.badges.BadgesWebApiMixin.openBadges (Runtime class dictionary)
- web.web_client_api.ui.badges.BadgesWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.badges.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.badges — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:20Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.

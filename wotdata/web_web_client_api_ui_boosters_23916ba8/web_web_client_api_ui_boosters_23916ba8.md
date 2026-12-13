# web.web_client_api.ui.boosters runtime API

- Module: web.web_client_api.ui.boosters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:21Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### web.web_client_api.ui.boosters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BoostersWindowWebApiMixin", 
    "Field", 
    "W2CSchema", 
    "_OpenBoosterActivationWindow", 
    "absolute_import", 
    "shared_events", 
    "w2c"
  ]
}

### web.web_client_api.ui.boosters.BoostersWindowWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "openBoosterActivationWindow"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.boosters.BoostersWindowWebApiMixin.openBoosterActivationWindow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.boosters.BoostersWindowWebApiMixin"
}

### web.web_client_api.ui.boosters.Field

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

### web.web_client_api.ui.boosters.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.boosters.Field"
}

### web.web_client_api.ui.boosters.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.boosters.Field"
}

### web.web_client_api.ui.boosters.W2CSchema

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

### web.web_client_api.ui.boosters._OpenBoosterActivationWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "booster_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.boosters.w2c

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

- web.web_client_api.ui.boosters.BoostersWindowWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.boosters.BoostersWindowWebApiMixin.openBoosterActivationWindow (Runtime class dictionary)
- web.web_client_api.ui.boosters.BoostersWindowWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.boosters.Field — DECLARES_METHOD → web.web_client_api.ui.boosters.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.boosters.Field — DECLARES_METHOD → web.web_client_api.ui.boosters.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.boosters.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.boosters.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.boosters._OpenBoosterActivationWindow — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.boosters — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:21Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.

# web.web_client_api.ui.squad runtime API

- Module: web.web_client_api.ui.squad
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:24Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### web.web_client_api.ui.squad

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Field", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "SPA_ID_TYPES", 
    "SquadWebApiMixin", 
    "W2CSchema", 
    "_CreateSquadSchema", 
    "absolute_import", 
    "prbDispatcherProperty", 
    "w2c"
  ]
}

### web.web_client_api.ui.squad.Field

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

### web.web_client_api.ui.squad.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.squad.Field"
}

### web.web_client_api.ui.squad.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.squad.Field"
}

### web.web_client_api.ui.squad.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.squad.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.squad.SquadWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "createSquad", 
    "prbDispatcher"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.squad.SquadWebApiMixin.createSquad

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.squad.SquadWebApiMixin"
}

### web.web_client_api.ui.squad.SquadWebApiMixin.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.squad.SquadWebApiMixin"
}

### web.web_client_api.ui.squad.W2CSchema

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

### web.web_client_api.ui.squad._CreateSquadSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "spa_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.squad.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### web.web_client_api.ui.squad.w2c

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

- web.web_client_api.ui.squad.Field — DECLARES_METHOD → web.web_client_api.ui.squad.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.squad.Field — DECLARES_METHOD → web.web_client_api.ui.squad.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.squad.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.squad.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.squad.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.squad.SquadWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.squad.SquadWebApiMixin.createSquad (Runtime class dictionary)
- web.web_client_api.ui.squad.SquadWebApiMixin — DECLARES_PROPERTY → web.web_client_api.ui.squad.SquadWebApiMixin.prbDispatcher (Runtime property descriptor)
- web.web_client_api.ui.squad.SquadWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.squad.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.squad._CreateSquadSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.squad.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:24Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 11 relationships.

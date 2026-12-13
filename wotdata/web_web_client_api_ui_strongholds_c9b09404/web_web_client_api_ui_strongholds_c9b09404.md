# web.web_client_api.ui.strongholds runtime API

- Module: web.web_client_api.ui.strongholds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:24Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### web.web_client_api.ui.strongholds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ClanSupplyLogKeys", 
    "StrongholdsWebApiMixin", 
    "W2CSchema", 
    "absolute_import", 
    "getStrongholdUrl", 
    "shared_events", 
    "showClanSupplyView", 
    "w2c"
  ]
}

### web.web_client_api.ui.strongholds.ClanSupplyLogKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BACK_BUTTON", 
    "CLAN_LANDING", 
    "HANGAR_HEADER", 
    "NOTIFICATION", 
    "PROGRESSION_SCREEN", 
    "QUESTS_SCREEN", 
    "SIDEBAR_PROGRESSION", 
    "SIDEBAR_QUEST", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### web.web_client_api.ui.strongholds.StrongholdsWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "openClanSupply", 
    "openStrongholds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.strongholds.StrongholdsWebApiMixin.openClanSupply

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.strongholds.StrongholdsWebApiMixin"
}

### web.web_client_api.ui.strongholds.StrongholdsWebApiMixin.openStrongholds

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.strongholds.StrongholdsWebApiMixin"
}

### web.web_client_api.ui.strongholds.W2CSchema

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

### web.web_client_api.ui.strongholds.getStrongholdUrl

- Kind: function
- Signature: (urlName=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.strongholds.showClanSupplyView

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.strongholds.w2c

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

- web.web_client_api.ui.strongholds.ClanSupplyLogKeys — INHERITS → enum.Enum (Runtime class __bases__)
- web.web_client_api.ui.strongholds.StrongholdsWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.strongholds.StrongholdsWebApiMixin.openClanSupply (Runtime class dictionary)
- web.web_client_api.ui.strongholds.StrongholdsWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.strongholds.StrongholdsWebApiMixin.openStrongholds (Runtime class dictionary)
- web.web_client_api.ui.strongholds.StrongholdsWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.strongholds.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.strongholds — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:24Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 6 relationships.

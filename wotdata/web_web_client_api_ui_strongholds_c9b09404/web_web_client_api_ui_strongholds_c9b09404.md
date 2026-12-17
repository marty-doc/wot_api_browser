# web.web_client_api.ui.strongholds runtime API

- Module: web.web_client_api.ui.strongholds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:49Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### web.web_client_api.ui.strongholds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 12, 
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
  "attribute_count": 2, 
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
  "owner_class": "web.web_client_api.ui.strongholds.StrongholdsWebApiMixin", 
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

### web.web_client_api.ui.strongholds.StrongholdsWebApiMixin.openStrongholds

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.strongholds.StrongholdsWebApiMixin", 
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

### web.web_client_api.ui.strongholds.W2CSchema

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

### web.web_client_api.ui.strongholds.getStrongholdUrl

- Kind: function
- Signature: (urlName=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "urlName"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.strongholds.showClanSupplyView

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tabId"
    ], 
    "code_flags": 79, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/clan_supply_helpers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ui.strongholds.w2c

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

- web.web_client_api.ui.strongholds.ClanSupplyLogKeys — INHERITS → enum.Enum (Runtime class __bases__)
- web.web_client_api.ui.strongholds.StrongholdsWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.strongholds.StrongholdsWebApiMixin.openClanSupply (Runtime class dictionary)
- web.web_client_api.ui.strongholds.StrongholdsWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.strongholds.StrongholdsWebApiMixin.openStrongholds (Runtime class dictionary)
- web.web_client_api.ui.strongholds.StrongholdsWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.strongholds.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.strongholds — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:49Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 6 relationships.

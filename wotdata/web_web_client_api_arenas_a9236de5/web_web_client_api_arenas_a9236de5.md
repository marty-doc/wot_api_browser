# web.web_client_api.arenas runtime API

- Module: web.web_client_api.arenas
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:12Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### web.web_client_api.arenas

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ArenaType", 
    "ArenasWebApi", 
    "Field", 
    "INVALID_DYN_ATTR", 
    "R", 
    "W2CSchema", 
    "_ArenaInfoSchema", 
    "_ArenasInfoSchema", 
    "absolute_import", 
    "backport", 
    "viewitems", 
    "w2c", 
    "w2capi"
  ]
}

### web.web_client_api.arenas.ArenasWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ArenasWebApi__collectArenaInfo", 
    "_ArenasWebApi__getImage", 
    "_ArenasWebApi__getText", 
    "arenaInfo", 
    "arenasInfo", 
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.arenas.ArenasWebApi._ArenasWebApi__collectArenaInfo

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.arenas.ArenasWebApi"
}

### web.web_client_api.arenas.ArenasWebApi._ArenasWebApi__getImage

- Kind: method
- Signature: (self, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.arenas.ArenasWebApi"
}

### web.web_client_api.arenas.ArenasWebApi._ArenasWebApi__getText

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.arenas.ArenasWebApi"
}

### web.web_client_api.arenas.ArenasWebApi.arenaInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.arenas.ArenasWebApi"
}

### web.web_client_api.arenas.ArenasWebApi.arenasInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.arenas.ArenasWebApi"
}

### web.web_client_api.arenas.ArenasWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.arenas.ArenasWebApi"
}

### web.web_client_api.arenas.Field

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

### web.web_client_api.arenas.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.arenas.Field"
}

### web.web_client_api.arenas.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.arenas.Field"
}

### web.web_client_api.arenas.INVALID_DYN_ATTR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### web.web_client_api.arenas.W2CSchema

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

### web.web_client_api.arenas._ArenaInfoSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "arena_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.arenas._ArenasInfoSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "arena_ids"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.arenas.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.arenas.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.arenas.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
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

- web.web_client_api.arenas.ArenasWebApi — DECLARES_METHOD → web.web_client_api.arenas.ArenasWebApi._ArenasWebApi__collectArenaInfo (Runtime class dictionary)
- web.web_client_api.arenas.ArenasWebApi — DECLARES_METHOD → web.web_client_api.arenas.ArenasWebApi._ArenasWebApi__getImage (Runtime class dictionary)
- web.web_client_api.arenas.ArenasWebApi — DECLARES_METHOD → web.web_client_api.arenas.ArenasWebApi._ArenasWebApi__getText (Runtime class dictionary)
- web.web_client_api.arenas.ArenasWebApi — DECLARES_METHOD → web.web_client_api.arenas.ArenasWebApi.arenaInfo (Runtime class dictionary)
- web.web_client_api.arenas.ArenasWebApi — DECLARES_METHOD → web.web_client_api.arenas.ArenasWebApi.arenasInfo (Runtime class dictionary)
- web.web_client_api.arenas.ArenasWebApi — DECLARES_METHOD → web.web_client_api.arenas.ArenasWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.arenas.ArenasWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.arenas.Field — DECLARES_METHOD → web.web_client_api.arenas.Field.hasType (Runtime class dictionary)
- web.web_client_api.arenas.Field — DECLARES_METHOD → web.web_client_api.arenas.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.arenas.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.arenas.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.arenas._ArenaInfoSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.arenas._ArenasInfoSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.arenas — IMPORTS → ArenaType (Runtime module namespace reference)
- web.web_client_api.arenas — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:12Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 15 relationships.

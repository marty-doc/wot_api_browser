# web.web_client_api.request.wgni_token runtime API

- Module: web.web_client_api.request.wgni_token
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:17Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### web.web_client_api.request.wgni_token

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "TOKEN_TYPE", 
    "W2CSchema", 
    "WgniTokenWebApiMixin", 
    "absolute_import", 
    "getTokenRequester", 
    "w2c"
  ]
}

### web.web_client_api.request.wgni_token.TOKEN_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COOLDOWNS", 
    "SERVICE_NAMES", 
    "WGNI", 
    "WGNI_JWT", 
    "WOTB", 
    "WOTG", 
    "XMPPCS"
  ], 
  "bases": []
}

### web.web_client_api.request.wgni_token.W2CSchema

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

### web.web_client_api.request.wgni_token.WgniTokenWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "wgniToken"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.request.wgni_token.WgniTokenWebApiMixin.wgniToken

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.wgni_token.WgniTokenWebApiMixin"
}

### web.web_client_api.request.wgni_token.getTokenRequester

- Kind: function
- Signature: (tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.request.wgni_token.w2c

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

- web.web_client_api.request.wgni_token.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.request.wgni_token.WgniTokenWebApiMixin — DECLARES_METHOD → web.web_client_api.request.wgni_token.WgniTokenWebApiMixin.wgniToken (Runtime class dictionary)
- web.web_client_api.request.wgni_token.WgniTokenWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:17Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 3 relationships.

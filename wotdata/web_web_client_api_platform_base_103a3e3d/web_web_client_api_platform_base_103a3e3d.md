# web.web_client_api.platform.base runtime API

- Module: web.web_client_api.platform.base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:14Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### web.web_client_api.platform.base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IPlatformWebApi"
  ]
}

### web.web_client_api.platform.base.IPlatformWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getType", 
    "isConnected", 
    "isInited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.platform.base.IPlatformWebApi.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.platform.base.IPlatformWebApi"
}

### web.web_client_api.platform.base.IPlatformWebApi.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.platform.base.IPlatformWebApi"
}

### web.web_client_api.platform.base.IPlatformWebApi.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.platform.base.IPlatformWebApi"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- web.web_client_api.platform.base.IPlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.base.IPlatformWebApi.getType (Runtime class dictionary)
- web.web_client_api.platform.base.IPlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.base.IPlatformWebApi.isConnected (Runtime class dictionary)
- web.web_client_api.platform.base.IPlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.base.IPlatformWebApi.isInited (Runtime class dictionary)
- web.web_client_api.platform.base.IPlatformWebApi — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:14Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.

# web.web_client_api.platform.base runtime API

- Module: web.web_client_api.platform.base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:32Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### web.web_client_api.platform.base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "IPlatformWebApi"
  ]
}

### web.web_client_api.platform.base.IPlatformWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "web.web_client_api.platform.base.IPlatformWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/platform/base.py", 
    "first_line": 3, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.platform.base.IPlatformWebApi.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.platform.base.IPlatformWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/platform/base.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.platform.base.IPlatformWebApi.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.platform.base.IPlatformWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/platform/base.py", 
    "first_line": 7, 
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

- web.web_client_api.platform.base.IPlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.base.IPlatformWebApi.getType (Runtime class dictionary)
- web.web_client_api.platform.base.IPlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.base.IPlatformWebApi.isConnected (Runtime class dictionary)
- web.web_client_api.platform.base.IPlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.base.IPlatformWebApi.isInited (Runtime class dictionary)
- web.web_client_api.platform.base.IPlatformWebApi — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:32Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.

# web.web_client_api.platform.china360 runtime API

- Module: web.web_client_api.platform.china360
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:32Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### web.web_client_api.platform.china360

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "China360PlatformWebApi", 
    "DISTRIBUTION_PLATFORM", 
    "IPlatformWebApi", 
    "absolute_import"
  ]
}

### web.web_client_api.platform.china360.China360PlatformWebApi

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
    "web.web_client_api.platform.base.IPlatformWebApi"
  ]
}

### web.web_client_api.platform.china360.China360PlatformWebApi.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.platform.china360.China360PlatformWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/platform/china360.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.platform.china360.China360PlatformWebApi.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.platform.china360.China360PlatformWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/platform/china360.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.platform.china360.China360PlatformWebApi.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.platform.china360.China360PlatformWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/platform/china360.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.platform.china360.DISTRIBUTION_PLATFORM

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CHINA_360", 
    "EPIC", 
    "STEAM", 
    "WG", 
    "WIN_STORE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### web.web_client_api.platform.china360.IPlatformWebApi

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

### web.web_client_api.platform.china360.IPlatformWebApi.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.platform.china360.IPlatformWebApi", 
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

### web.web_client_api.platform.china360.IPlatformWebApi.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.platform.china360.IPlatformWebApi", 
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

### web.web_client_api.platform.china360.IPlatformWebApi.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.platform.china360.IPlatformWebApi", 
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

- web.web_client_api.platform.china360.China360PlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.china360.China360PlatformWebApi.getType (Runtime class dictionary)
- web.web_client_api.platform.china360.China360PlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.china360.China360PlatformWebApi.isConnected (Runtime class dictionary)
- web.web_client_api.platform.china360.China360PlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.china360.China360PlatformWebApi.isInited (Runtime class dictionary)
- web.web_client_api.platform.china360.China360PlatformWebApi — INHERITS → web.web_client_api.platform.base.IPlatformWebApi (Runtime class __bases__)
- web.web_client_api.platform.china360.DISTRIBUTION_PLATFORM — INHERITS → enum.Enum (Runtime class __bases__)
- web.web_client_api.platform.china360.IPlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.china360.IPlatformWebApi.getType (Runtime class dictionary)
- web.web_client_api.platform.china360.IPlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.china360.IPlatformWebApi.isConnected (Runtime class dictionary)
- web.web_client_api.platform.china360.IPlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.china360.IPlatformWebApi.isInited (Runtime class dictionary)
- web.web_client_api.platform.china360.IPlatformWebApi — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:32Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.

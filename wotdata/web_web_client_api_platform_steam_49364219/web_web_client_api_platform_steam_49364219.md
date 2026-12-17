# web.web_client_api.platform.steam runtime API

- Module: web.web_client_api.platform.steam
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:32Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### web.web_client_api.platform.steam

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DISTRIBUTION_PLATFORM", 
    "IPlatformWebApi", 
    "Steam", 
    "SteamPlatformWebApi", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### web.web_client_api.platform.steam.DISTRIBUTION_PLATFORM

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

### web.web_client_api.platform.steam.IPlatformWebApi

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

### web.web_client_api.platform.steam.IPlatformWebApi.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.platform.steam.IPlatformWebApi", 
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

### web.web_client_api.platform.steam.IPlatformWebApi.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.platform.steam.IPlatformWebApi", 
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

### web.web_client_api.platform.steam.IPlatformWebApi.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.platform.steam.IPlatformWebApi", 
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

### web.web_client_api.platform.steam.SteamPlatformWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getType", 
    "isConnected", 
    "isInited", 
    "isOverlayEnabled"
  ], 
  "bases": [
    "web.web_client_api.platform.base.IPlatformWebApi"
  ]
}

### web.web_client_api.platform.steam.SteamPlatformWebApi.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.platform.steam.SteamPlatformWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/platform/steam.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.platform.steam.SteamPlatformWebApi.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.platform.steam.SteamPlatformWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/platform/steam.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.platform.steam.SteamPlatformWebApi.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.platform.steam.SteamPlatformWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/platform/steam.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.platform.steam.SteamPlatformWebApi.isOverlayEnabled

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.platform.steam.SteamPlatformWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/platform/steam.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.platform.steam._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- web.web_client_api.platform.steam.DISTRIBUTION_PLATFORM — INHERITS → enum.Enum (Runtime class __bases__)
- web.web_client_api.platform.steam.IPlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.steam.IPlatformWebApi.getType (Runtime class dictionary)
- web.web_client_api.platform.steam.IPlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.steam.IPlatformWebApi.isConnected (Runtime class dictionary)
- web.web_client_api.platform.steam.IPlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.steam.IPlatformWebApi.isInited (Runtime class dictionary)
- web.web_client_api.platform.steam.IPlatformWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.platform.steam.SteamPlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.steam.SteamPlatformWebApi.getType (Runtime class dictionary)
- web.web_client_api.platform.steam.SteamPlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.steam.SteamPlatformWebApi.isConnected (Runtime class dictionary)
- web.web_client_api.platform.steam.SteamPlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.steam.SteamPlatformWebApi.isInited (Runtime class dictionary)
- web.web_client_api.platform.steam.SteamPlatformWebApi — DECLARES_METHOD → web.web_client_api.platform.steam.SteamPlatformWebApi.isOverlayEnabled (Runtime class dictionary)
- web.web_client_api.platform.steam.SteamPlatformWebApi — INHERITS → web.web_client_api.platform.base.IPlatformWebApi (Runtime class __bases__)
- web.web_client_api.platform.steam — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- web.web_client_api.platform.steam — IMPORTS → Steam (Runtime module namespace reference)
- web.web_client_api.platform.steam — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:32Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 13 relationships.

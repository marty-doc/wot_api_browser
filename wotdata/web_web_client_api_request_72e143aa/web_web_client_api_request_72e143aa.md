# web.web_client_api.request runtime API

- Module: web.web_client_api.request
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:35Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### web.web_client_api.request

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AccessTokenWebApiMixin", 
    "GraphicsSettingsWebApiMixin", 
    "ReactiveCommunicationConfigWebApiMixin", 
    "RequestWebApi", 
    "SettingsWebApiMixin", 
    "SpaIdWebApiMixin", 
    "WgniTokenWebApiMixin", 
    "absolute_import", 
    "access_token", 
    "graphics_settings", 
    "reactive_communication", 
    "settings", 
    "spa_id", 
    "w2capi", 
    "wgni_token"
  ]
}

### web.web_client_api.request.AccessTokenWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_connectionMgr", 
    "_webCtrl", 
    "accessToken"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.request.AccessTokenWebApiMixin.accessToken

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.AccessTokenWebApiMixin", 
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

### web.web_client_api.request.GraphicsSettingsWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "graphicsSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.request.GraphicsSettingsWebApiMixin.graphicsSettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.GraphicsSettingsWebApiMixin", 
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

### web.web_client_api.request.ReactiveCommunicationConfigWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_ReactiveCommunicationConfigWebApiMixin__lobbyContext", 
    "getHermodSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.request.ReactiveCommunicationConfigWebApiMixin.getHermodSettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.ReactiveCommunicationConfigWebApiMixin", 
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

### web.web_client_api.request.RequestWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.request.access_token.AccessTokenWebApiMixin", 
    "web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin", 
    "web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin", 
    "web.web_client_api.request.settings.SettingsWebApiMixin", 
    "web.web_client_api.request.spa_id.SpaIdWebApiMixin", 
    "web.web_client_api.request.wgni_token.WgniTokenWebApiMixin"
  ]
}

### web.web_client_api.request.RequestWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.RequestWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.request.SettingsWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_MODE_HIDE_COUNTERS", 
    "_SettingsWebApiMixin__limitedUIController", 
    "getSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.request.SettingsWebApiMixin.getSettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.SettingsWebApiMixin", 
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

### web.web_client_api.request.SpaIdWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "connectionMgr", 
    "spaId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.request.SpaIdWebApiMixin.spaId

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.SpaIdWebApiMixin", 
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

### web.web_client_api.request.WgniTokenWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "wgniToken"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.request.WgniTokenWebApiMixin.wgniToken

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.WgniTokenWebApiMixin", 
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

### web.web_client_api.request.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "key", 
      "finiHandlerName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 383, 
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

- web.web_client_api.request.AccessTokenWebApiMixin — DECLARES_METHOD → web.web_client_api.request.AccessTokenWebApiMixin.accessToken (Runtime class dictionary)
- web.web_client_api.request.AccessTokenWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.request.GraphicsSettingsWebApiMixin — DECLARES_METHOD → web.web_client_api.request.GraphicsSettingsWebApiMixin.graphicsSettings (Runtime class dictionary)
- web.web_client_api.request.GraphicsSettingsWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.request.ReactiveCommunicationConfigWebApiMixin — DECLARES_METHOD → web.web_client_api.request.ReactiveCommunicationConfigWebApiMixin.getHermodSettings (Runtime class dictionary)
- web.web_client_api.request.ReactiveCommunicationConfigWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.request.RequestWebApi — DECLARES_METHOD → web.web_client_api.request.RequestWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.request.RequestWebApi — INHERITS → web.web_client_api.request.access_token.AccessTokenWebApiMixin (Runtime class __bases__)
- web.web_client_api.request.RequestWebApi — INHERITS → web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin (Runtime class __bases__)
- web.web_client_api.request.RequestWebApi — INHERITS → web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin (Runtime class __bases__)
- web.web_client_api.request.RequestWebApi — INHERITS → web.web_client_api.request.settings.SettingsWebApiMixin (Runtime class __bases__)
- web.web_client_api.request.RequestWebApi — INHERITS → web.web_client_api.request.spa_id.SpaIdWebApiMixin (Runtime class __bases__)
- web.web_client_api.request.RequestWebApi — INHERITS → web.web_client_api.request.wgni_token.WgniTokenWebApiMixin (Runtime class __bases__)
- web.web_client_api.request.SettingsWebApiMixin — DECLARES_METHOD → web.web_client_api.request.SettingsWebApiMixin.getSettings (Runtime class dictionary)
- web.web_client_api.request.SettingsWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.request.SpaIdWebApiMixin — DECLARES_METHOD → web.web_client_api.request.SpaIdWebApiMixin.spaId (Runtime class dictionary)
- web.web_client_api.request.SpaIdWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.request.WgniTokenWebApiMixin — DECLARES_METHOD → web.web_client_api.request.WgniTokenWebApiMixin.wgniToken (Runtime class dictionary)
- web.web_client_api.request.WgniTokenWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.request — IMPORTS → web.web_client_api.request.access_token (Runtime module namespace reference)
- web.web_client_api.request — IMPORTS → web.web_client_api.request.graphics_settings (Runtime module namespace reference)
- web.web_client_api.request — IMPORTS → web.web_client_api.request.reactive_communication (Runtime module namespace reference)
- web.web_client_api.request — IMPORTS → web.web_client_api.request.settings (Runtime module namespace reference)
- web.web_client_api.request — IMPORTS → web.web_client_api.request.spa_id (Runtime module namespace reference)
- web.web_client_api.request — IMPORTS → web.web_client_api.request.wgni_token (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:35Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 25 relationships.

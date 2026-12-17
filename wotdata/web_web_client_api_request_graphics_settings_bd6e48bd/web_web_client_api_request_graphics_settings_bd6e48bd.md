# web.web_client_api.request.graphics_settings runtime API

- Module: web.web_client_api.request.graphics_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:35Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### web.web_client_api.request.graphics_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "GraphicsSettingsWebApiMixin", 
    "LOG_DEBUG", 
    "W2CSchema", 
    "absolute_import", 
    "graphics", 
    "w2c"
  ]
}

### web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin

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

### web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin.graphicsSettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin", 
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

### web.web_client_api.request.graphics_settings.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.request.graphics_settings.W2CSchema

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

### web.web_client_api.request.graphics_settings.w2c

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

- web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin — DECLARES_METHOD → web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin.graphicsSettings (Runtime class dictionary)
- web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.request.graphics_settings.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.request.graphics_settings — IMPORTS → gui.shared.utils.graphics (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:35Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 4 relationships.

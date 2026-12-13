# web.web_client_api.request.graphics_settings runtime API

- Module: web.web_client_api.request.graphics_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:17Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### web.web_client_api.request.graphics_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 5, 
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
  "owner_class": "web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin"
}

### web.web_client_api.request.graphics_settings.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.request.graphics_settings.W2CSchema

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

### web.web_client_api.request.graphics_settings.w2c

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

- web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin — DECLARES_METHOD → web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin.graphicsSettings (Runtime class dictionary)
- web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.request.graphics_settings.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.request.graphics_settings — IMPORTS → gui.shared.utils.graphics (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:17Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 4 relationships.

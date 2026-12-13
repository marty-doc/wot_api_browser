# web.web_client_api.ui.manual runtime API

- Module: web.web_client_api.ui.manual
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:23Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### web.web_client_api.ui.manual

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Field", 
    "IManualController", 
    "ManualPageWebApiMixin", 
    "W2CSchema", 
    "_OpenManualWindowSchema", 
    "_chapterIndexValidator", 
    "absolute_import", 
    "dependency", 
    "getPagesIndexesList", 
    "w2c"
  ]
}

### web.web_client_api.ui.manual.Field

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

### web.web_client_api.ui.manual.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.manual.Field"
}

### web.web_client_api.ui.manual.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.manual.Field"
}

### web.web_client_api.ui.manual.IManualController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "getNewContentCount", 
    "getView", 
    "isActivated", 
    "pageFilter", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### web.web_client_api.ui.manual.IManualController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.manual.IManualController"
}

### web.web_client_api.ui.manual.IManualController.getNewContentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.manual.IManualController"
}

### web.web_client_api.ui.manual.IManualController.getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.manual.IManualController"
}

### web.web_client_api.ui.manual.IManualController.isActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.manual.IManualController"
}

### web.web_client_api.ui.manual.IManualController.pageFilter

- Kind: method
- Signature: (self, pageType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.manual.IManualController"
}

### web.web_client_api.ui.manual.IManualController.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.manual.IManualController"
}

### web.web_client_api.ui.manual.ManualPageWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "manualController", 
    "openManualPage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.manual.ManualPageWebApiMixin.openManualPage

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.manual.ManualPageWebApiMixin"
}

### web.web_client_api.ui.manual.W2CSchema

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

### web.web_client_api.ui.manual._OpenManualWindowSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "chapter_index", 
    "ignore_chapter"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.manual._chapterIndexValidator

- Kind: function
- Signature: (key, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.manual.getPagesIndexesList

- Kind: function
- Signature: (filterFunction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.manual.w2c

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

- web.web_client_api.ui.manual.Field — DECLARES_METHOD → web.web_client_api.ui.manual.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.manual.Field — DECLARES_METHOD → web.web_client_api.ui.manual.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.manual.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.manual.IManualController — DECLARES_METHOD → web.web_client_api.ui.manual.IManualController.clear (Runtime class dictionary)
- web.web_client_api.ui.manual.IManualController — DECLARES_METHOD → web.web_client_api.ui.manual.IManualController.getNewContentCount (Runtime class dictionary)
- web.web_client_api.ui.manual.IManualController — DECLARES_METHOD → web.web_client_api.ui.manual.IManualController.getView (Runtime class dictionary)
- web.web_client_api.ui.manual.IManualController — DECLARES_METHOD → web.web_client_api.ui.manual.IManualController.isActivated (Runtime class dictionary)
- web.web_client_api.ui.manual.IManualController — DECLARES_METHOD → web.web_client_api.ui.manual.IManualController.pageFilter (Runtime class dictionary)
- web.web_client_api.ui.manual.IManualController — DECLARES_METHOD → web.web_client_api.ui.manual.IManualController.show (Runtime class dictionary)
- web.web_client_api.ui.manual.IManualController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.ui.manual.ManualPageWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.manual.ManualPageWebApiMixin.openManualPage (Runtime class dictionary)
- web.web_client_api.ui.manual.ManualPageWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.manual.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.manual._OpenManualWindowSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.manual — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:23Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 15 relationships.

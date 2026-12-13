# web.web_client_api.ui.tankman runtime API

- Module: web.web_client_api.ui.tankman
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:24Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### web.web_client_api.ui.tankman

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Field", 
    "OpenTankmanWebApiMixin", 
    "W2CSchema", 
    "_RecruitIDSchema", 
    "_tankManTokenValidator", 
    "absolute_import", 
    "basestring", 
    "getRecruitInfo", 
    "server_events", 
    "w2c"
  ]
}

### web.web_client_api.ui.tankman.Field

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

### web.web_client_api.ui.tankman.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.tankman.Field"
}

### web.web_client_api.ui.tankman.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.tankman.Field"
}

### web.web_client_api.ui.tankman.OpenTankmanWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "openRecruitingWindow"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.tankman.OpenTankmanWebApiMixin.openRecruitingWindow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.tankman.OpenTankmanWebApiMixin"
}

### web.web_client_api.ui.tankman.W2CSchema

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

### web.web_client_api.ui.tankman._RecruitIDSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "recruit_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.tankman._tankManTokenValidator

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.tankman.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.tankman.getRecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.ui.tankman.w2c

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

- web.web_client_api.ui.tankman.Field — DECLARES_METHOD → web.web_client_api.ui.tankman.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.tankman.Field — DECLARES_METHOD → web.web_client_api.ui.tankman.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.tankman.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.tankman.OpenTankmanWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.tankman.OpenTankmanWebApiMixin.openRecruitingWindow (Runtime class dictionary)
- web.web_client_api.ui.tankman.OpenTankmanWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.tankman.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.tankman._RecruitIDSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.tankman.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.tankman — IMPORTS → gui.server_events.events_dispatcher (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:24Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 9 relationships.

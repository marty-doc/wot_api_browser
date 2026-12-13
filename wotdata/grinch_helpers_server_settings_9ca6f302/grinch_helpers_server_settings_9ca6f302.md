# grinch.helpers.server_settings runtime API

- Module: grinch.helpers.server_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:14Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### grinch.helpers.server_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "GrinchConfig", 
    "absolute_import", 
    "namedtuple"
  ]
}

### grinch.helpers.server_settings.GrinchConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "grinch.helpers.server_settings.GrinchConfig"
  ]
}

### grinch.helpers.server_settings.GrinchConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.helpers.server_settings.GrinchConfig"
}

### grinch.helpers.server_settings.GrinchConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.helpers.server_settings.GrinchConfig"
}

### grinch.helpers.server_settings.GrinchConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.helpers.server_settings.GrinchConfig"
}

### grinch.helpers.server_settings.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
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

- grinch.helpers.server_settings.GrinchConfig — DECLARES_METHOD → grinch.helpers.server_settings.GrinchConfig.asDict (Runtime class dictionary)
- grinch.helpers.server_settings.GrinchConfig — DECLARES_METHOD → grinch.helpers.server_settings.GrinchConfig.defaults (Runtime class dictionary)
- grinch.helpers.server_settings.GrinchConfig — DECLARES_METHOD → grinch.helpers.server_settings.GrinchConfig.replace (Runtime class dictionary)
- grinch.helpers.server_settings.GrinchConfig — INHERITS → grinch.helpers.server_settings.GrinchConfig (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:14Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 4 relationships.

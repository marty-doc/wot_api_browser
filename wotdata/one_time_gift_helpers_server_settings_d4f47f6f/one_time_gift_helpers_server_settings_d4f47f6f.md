# one_time_gift.helpers.server_settings runtime API

- Module: one_time_gift.helpers.server_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:54Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### one_time_gift.helpers.server_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "OneTimeGiftConfig", 
    "absolute_import", 
    "namedtuple"
  ]
}

### one_time_gift.helpers.server_settings.OneTimeGiftConfig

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
    "one_time_gift.helpers.server_settings.OneTimeGiftConfig"
  ]
}

### one_time_gift.helpers.server_settings.OneTimeGiftConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.helpers.server_settings.OneTimeGiftConfig"
}

### one_time_gift.helpers.server_settings.OneTimeGiftConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.helpers.server_settings.OneTimeGiftConfig"
}

### one_time_gift.helpers.server_settings.OneTimeGiftConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.helpers.server_settings.OneTimeGiftConfig"
}

### one_time_gift.helpers.server_settings.namedtuple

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

- one_time_gift.helpers.server_settings.OneTimeGiftConfig — DECLARES_METHOD → one_time_gift.helpers.server_settings.OneTimeGiftConfig.asDict (Runtime class dictionary)
- one_time_gift.helpers.server_settings.OneTimeGiftConfig — DECLARES_METHOD → one_time_gift.helpers.server_settings.OneTimeGiftConfig.defaults (Runtime class dictionary)
- one_time_gift.helpers.server_settings.OneTimeGiftConfig — DECLARES_METHOD → one_time_gift.helpers.server_settings.OneTimeGiftConfig.replace (Runtime class dictionary)
- one_time_gift.helpers.server_settings.OneTimeGiftConfig — INHERITS → one_time_gift.helpers.server_settings.OneTimeGiftConfig (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:54Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 4 relationships.

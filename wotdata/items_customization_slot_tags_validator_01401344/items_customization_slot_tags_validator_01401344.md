# items.customization_slot_tags_validator runtime API

- Module: items.customization_slot_tags_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:46Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### items.customization_slot_tags_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_logger", 
    "absolute_import", 
    "c11n_constants", 
    "customizationSlotTagsValidator", 
    "getDirectionAndFormFactorTags", 
    "logging"
  ]
}

### items.customization_slot_tags_validator._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### items.customization_slot_tags_validator.customizationSlotTagsValidator

- Kind: function
- Signature: (tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.customization_slot_tags_validator.getDirectionAndFormFactorTags

- Kind: function
- Signature: (slotParams)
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

- items.customization_slot_tags_validator — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- items.customization_slot_tags_validator — IMPORTS → items.components.c11n_constants (Runtime module namespace reference)
- items.customization_slot_tags_validator — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:46Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.

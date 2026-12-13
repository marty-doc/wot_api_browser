# SpamProtectionComponent runtime API

- Module: SpamProtectionComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:13Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### SpamProtectionComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "SpamProtectionComponent", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### SpamProtectionComponent.SpamProtectionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### SpamProtectionComponent._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- SpamProtectionComponent.SpamProtectionComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SpamProtectionComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- SpamProtectionComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- SpamProtectionComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:13Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 4 relationships.

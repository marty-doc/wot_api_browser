# AdventCalendarAccountComponent runtime API

- Module: AdventCalendarAccountComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:17Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### AdventCalendarAccountComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AdventCalendarAccountComponent", 
    "BaseAccountExtensionComponent", 
    "absolute_import", 
    "advent_calendar_account_commands", 
    "typing"
  ]
}

### AdventCalendarAccountComponent.AdventCalendarAccountComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "openAdventCalendarDoor"
  ], 
  "bases": [
    "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
  ]
}

### AdventCalendarAccountComponent.AdventCalendarAccountComponent.openAdventCalendarDoor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AdventCalendarAccountComponent.AdventCalendarAccountComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dayID", 
      "currency", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "advent_calendar/scripts/client/AdventCalendarAccountComponent.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AdventCalendarAccountComponent.BaseAccountExtensionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "account", 
    "base", 
    "instance"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

### AdventCalendarAccountComponent.BaseAccountExtensionComponent.account

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AdventCalendarAccountComponent.BaseAccountExtensionComponent"
}

### AdventCalendarAccountComponent.BaseAccountExtensionComponent.base

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AdventCalendarAccountComponent.BaseAccountExtensionComponent"
}

### AdventCalendarAccountComponent.BaseAccountExtensionComponent.instance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AdventCalendarAccountComponent.BaseAccountExtensionComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/BaseAccountExtensionComponent.py", 
    "first_line": 18, 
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

- AdventCalendarAccountComponent.AdventCalendarAccountComponent — DECLARES_METHOD → AdventCalendarAccountComponent.AdventCalendarAccountComponent.openAdventCalendarDoor (Runtime class dictionary)
- AdventCalendarAccountComponent.AdventCalendarAccountComponent — INHERITS → BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)
- AdventCalendarAccountComponent.BaseAccountExtensionComponent — DECLARES_METHOD → AdventCalendarAccountComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- AdventCalendarAccountComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → AdventCalendarAccountComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- AdventCalendarAccountComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → AdventCalendarAccountComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)
- AdventCalendarAccountComponent.BaseAccountExtensionComponent — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)
- AdventCalendarAccountComponent — IMPORTS → advent_calendar_common.advent_calendar_account_commands (Runtime module namespace reference)
- AdventCalendarAccountComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:17Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 8 relationships.

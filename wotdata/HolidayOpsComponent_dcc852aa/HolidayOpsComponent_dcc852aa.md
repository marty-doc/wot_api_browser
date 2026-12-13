# HolidayOpsComponent runtime API

- Module: HolidayOpsComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:33Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### HolidayOpsComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseAccountExtensionComponent", 
    "HolidayOpsComponent", 
    "absolute_import"
  ]
}

### HolidayOpsComponent.BaseAccountExtensionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "account", 
    "base", 
    "instance"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

### HolidayOpsComponent.BaseAccountExtensionComponent.account

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HolidayOpsComponent.BaseAccountExtensionComponent"
}

### HolidayOpsComponent.BaseAccountExtensionComponent.base

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HolidayOpsComponent.BaseAccountExtensionComponent"
}

### HolidayOpsComponent.BaseAccountExtensionComponent.instance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsComponent.BaseAccountExtensionComponent"
}

### HolidayOpsComponent.HolidayOpsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- HolidayOpsComponent.BaseAccountExtensionComponent — DECLARES_METHOD → HolidayOpsComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- HolidayOpsComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → HolidayOpsComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- HolidayOpsComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → HolidayOpsComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)
- HolidayOpsComponent.BaseAccountExtensionComponent — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)
- HolidayOpsComponent.HolidayOpsComponent — INHERITS → BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:33Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.

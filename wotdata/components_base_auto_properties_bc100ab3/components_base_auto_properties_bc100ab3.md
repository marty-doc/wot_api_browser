# components_base.auto_properties runtime API

- Module: components_base.auto_properties
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:54Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### components_base.auto_properties

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AutoProperty", 
    "AutoPropertyInitMetaclass", 
    "LinkDescriptor", 
    "TypedProperty"
  ]
}

### components_base.auto_properties.AutoProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### components_base.auto_properties.AutoPropertyInitMetaclass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

### components_base.auto_properties.LinkDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "components_base.auto_properties.AutoProperty"
  ]
}

### components_base.auto_properties.TypedProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "components_base.auto_properties.AutoProperty"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- components_base.auto_properties.AutoPropertyInitMetaclass — INHERITS → __builtin__.type (Runtime class __bases__)
- components_base.auto_properties.AutoProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- components_base.auto_properties.LinkDescriptor — INHERITS → components_base.auto_properties.AutoProperty (Runtime class __bases__)
- components_base.auto_properties.TypedProperty — INHERITS → components_base.auto_properties.AutoProperty (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:54Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.

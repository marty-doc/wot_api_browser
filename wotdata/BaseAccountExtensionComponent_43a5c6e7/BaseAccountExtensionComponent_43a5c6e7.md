# BaseAccountExtensionComponent runtime API

- Module: BaseAccountExtensionComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:41Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### BaseAccountExtensionComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BaseAccountExtensionComponent", 
    "BigWorld", 
    "absolute_import", 
    "isPlayerAccount"
  ]
}

### BaseAccountExtensionComponent.BaseAccountExtensionComponent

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

### BaseAccountExtensionComponent.BaseAccountExtensionComponent.account

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
}

### BaseAccountExtensionComponent.BaseAccountExtensionComponent.base

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
}

### BaseAccountExtensionComponent.BaseAccountExtensionComponent.instance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
}

### BaseAccountExtensionComponent.isPlayerAccount

- Kind: function
- Signature: ()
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

- BaseAccountExtensionComponent.BaseAccountExtensionComponent — DECLARES_METHOD → BaseAccountExtensionComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- BaseAccountExtensionComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → BaseAccountExtensionComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- BaseAccountExtensionComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → BaseAccountExtensionComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)
- BaseAccountExtensionComponent.BaseAccountExtensionComponent — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)
- BaseAccountExtensionComponent — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:41Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.

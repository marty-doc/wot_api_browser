# FLAccountPrebattleComponent runtime API

- Module: FLAccountPrebattleComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:16Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### FLAccountPrebattleComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseAccountExtensionComponent", 
    "FLAccountPrebattleComponent", 
    "absolute_import"
  ]
}

### FLAccountPrebattleComponent.BaseAccountExtensionComponent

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

### FLAccountPrebattleComponent.BaseAccountExtensionComponent.account

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAccountPrebattleComponent.BaseAccountExtensionComponent"
}

### FLAccountPrebattleComponent.BaseAccountExtensionComponent.base

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAccountPrebattleComponent.BaseAccountExtensionComponent"
}

### FLAccountPrebattleComponent.BaseAccountExtensionComponent.instance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAccountPrebattleComponent.BaseAccountExtensionComponent"
}

### FLAccountPrebattleComponent.FLAccountPrebattleComponent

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

- FLAccountPrebattleComponent.BaseAccountExtensionComponent — DECLARES_METHOD → FLAccountPrebattleComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- FLAccountPrebattleComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → FLAccountPrebattleComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- FLAccountPrebattleComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → FLAccountPrebattleComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)
- FLAccountPrebattleComponent.BaseAccountExtensionComponent — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)
- FLAccountPrebattleComponent.FLAccountPrebattleComponent — INHERITS → BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:29Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.

# FLAccountBattleResultComponent runtime API

- Module: FLAccountBattleResultComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:44Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### FLAccountBattleResultComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BaseAccountExtensionComponent", 
    "FLAccountBattleResultComponent", 
    "absolute_import"
  ]
}

### FLAccountBattleResultComponent.BaseAccountExtensionComponent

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

### FLAccountBattleResultComponent.BaseAccountExtensionComponent.account

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAccountBattleResultComponent.BaseAccountExtensionComponent"
}

### FLAccountBattleResultComponent.BaseAccountExtensionComponent.base

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAccountBattleResultComponent.BaseAccountExtensionComponent"
}

### FLAccountBattleResultComponent.BaseAccountExtensionComponent.instance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAccountBattleResultComponent.BaseAccountExtensionComponent", 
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

### FLAccountBattleResultComponent.FLAccountBattleResultComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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

- FLAccountBattleResultComponent.BaseAccountExtensionComponent — DECLARES_METHOD → FLAccountBattleResultComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- FLAccountBattleResultComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → FLAccountBattleResultComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- FLAccountBattleResultComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → FLAccountBattleResultComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)
- FLAccountBattleResultComponent.BaseAccountExtensionComponent — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)
- FLAccountBattleResultComponent.FLAccountBattleResultComponent — INHERITS → BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:44Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.

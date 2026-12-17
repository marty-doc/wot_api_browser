# FLAccountPrebattleComponent runtime API

- Module: FLAccountPrebattleComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:45Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### FLAccountPrebattleComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "FLAccountPrebattleComponent.BaseAccountExtensionComponent", 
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

### FLAccountPrebattleComponent.FLAccountPrebattleComponent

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

- FLAccountPrebattleComponent.BaseAccountExtensionComponent — DECLARES_METHOD → FLAccountPrebattleComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- FLAccountPrebattleComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → FLAccountPrebattleComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- FLAccountPrebattleComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → FLAccountPrebattleComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)
- FLAccountPrebattleComponent.BaseAccountExtensionComponent — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)
- FLAccountPrebattleComponent.FLAccountPrebattleComponent — INHERITS → BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:45Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.

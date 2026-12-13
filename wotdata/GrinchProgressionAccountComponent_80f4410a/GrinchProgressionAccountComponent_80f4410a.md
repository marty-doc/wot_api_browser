# GrinchProgressionAccountComponent runtime API

- Module: GrinchProgressionAccountComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:31Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### GrinchProgressionAccountComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseAccountExtensionComponent", 
    "CMD_GP_OPEN_STEP", 
    "CMD_GP_RESET_REWARDS", 
    "GrinchProgressionAccountComponent", 
    "absolute_import"
  ]
}

### GrinchProgressionAccountComponent.BaseAccountExtensionComponent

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

### GrinchProgressionAccountComponent.BaseAccountExtensionComponent.account

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchProgressionAccountComponent.BaseAccountExtensionComponent"
}

### GrinchProgressionAccountComponent.BaseAccountExtensionComponent.base

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchProgressionAccountComponent.BaseAccountExtensionComponent"
}

### GrinchProgressionAccountComponent.BaseAccountExtensionComponent.instance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountComponent.BaseAccountExtensionComponent"
}

### GrinchProgressionAccountComponent.CMD_GP_OPEN_STEP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### GrinchProgressionAccountComponent.CMD_GP_RESET_REWARDS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### GrinchProgressionAccountComponent.GrinchProgressionAccountComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "openStep", 
    "resetProgression"
  ], 
  "bases": [
    "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
  ]
}

### GrinchProgressionAccountComponent.GrinchProgressionAccountComponent.openStep

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountComponent.GrinchProgressionAccountComponent"
}

### GrinchProgressionAccountComponent.GrinchProgressionAccountComponent.resetProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountComponent.GrinchProgressionAccountComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- GrinchProgressionAccountComponent.BaseAccountExtensionComponent — DECLARES_METHOD → GrinchProgressionAccountComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- GrinchProgressionAccountComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → GrinchProgressionAccountComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- GrinchProgressionAccountComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → GrinchProgressionAccountComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)
- GrinchProgressionAccountComponent.BaseAccountExtensionComponent — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)
- GrinchProgressionAccountComponent.GrinchProgressionAccountComponent — DECLARES_METHOD → GrinchProgressionAccountComponent.GrinchProgressionAccountComponent.openStep (Runtime class dictionary)
- GrinchProgressionAccountComponent.GrinchProgressionAccountComponent — DECLARES_METHOD → GrinchProgressionAccountComponent.GrinchProgressionAccountComponent.resetProgression (Runtime class dictionary)
- GrinchProgressionAccountComponent.GrinchProgressionAccountComponent — INHERITS → BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:31Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 7 relationships.

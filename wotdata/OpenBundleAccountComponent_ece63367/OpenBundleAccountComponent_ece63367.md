# OpenBundleAccountComponent runtime API

- Module: OpenBundleAccountComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:09Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### OpenBundleAccountComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AccountCommands", 
    "BaseAccountExtensionComponent", 
    "CMD_OPEN_BUNDLE_PROCESS_NEXT_STEP", 
    "OpenBundleAccountComponent", 
    "_getAccountRepository", 
    "absolute_import", 
    "typing"
  ]
}

### OpenBundleAccountComponent.BaseAccountExtensionComponent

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

### OpenBundleAccountComponent.BaseAccountExtensionComponent.account

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OpenBundleAccountComponent.BaseAccountExtensionComponent"
}

### OpenBundleAccountComponent.BaseAccountExtensionComponent.base

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OpenBundleAccountComponent.BaseAccountExtensionComponent"
}

### OpenBundleAccountComponent.BaseAccountExtensionComponent.instance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OpenBundleAccountComponent.BaseAccountExtensionComponent"
}

### OpenBundleAccountComponent.CMD_OPEN_BUNDLE_PROCESS_NEXT_STEP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### OpenBundleAccountComponent.OpenBundleAccountComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "processNextStep"
  ], 
  "bases": [
    "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
  ]
}

### OpenBundleAccountComponent.OpenBundleAccountComponent.processNextStep

- Kind: method
- Signature: (self, bundleID, stepNumber, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OpenBundleAccountComponent.OpenBundleAccountComponent"
}

### OpenBundleAccountComponent._getAccountRepository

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

- OpenBundleAccountComponent.BaseAccountExtensionComponent — DECLARES_METHOD → OpenBundleAccountComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- OpenBundleAccountComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → OpenBundleAccountComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- OpenBundleAccountComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → OpenBundleAccountComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)
- OpenBundleAccountComponent.BaseAccountExtensionComponent — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)
- OpenBundleAccountComponent.OpenBundleAccountComponent — DECLARES_METHOD → OpenBundleAccountComponent.OpenBundleAccountComponent.processNextStep (Runtime class dictionary)
- OpenBundleAccountComponent.OpenBundleAccountComponent — INHERITS → BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)
- OpenBundleAccountComponent — IMPORTS → AccountCommands (Runtime module namespace reference)
- OpenBundleAccountComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:09Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.

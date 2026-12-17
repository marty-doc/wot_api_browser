# OpenBundleAccountComponent runtime API

- Module: OpenBundleAccountComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:07Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### OpenBundleAccountComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "OpenBundleAccountComponent.BaseAccountExtensionComponent", 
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
  "attribute_count": 1, 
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
  "owner_class": "OpenBundleAccountComponent.OpenBundleAccountComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bundleID", 
      "stepNumber", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/OpenBundleAccountComponent.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OpenBundleAccountComponent._getAccountRepository

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/OpenBundleAccountComponent.py", 
    "first_line": 14, 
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

- 2026-12-17T13:11:07Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.

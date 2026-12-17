# ResourceWellAccountComponent runtime API

- Module: ResourceWellAccountComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:04Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### ResourceWellAccountComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AccountCommands", 
    "BaseAccountExtensionComponent", 
    "CMD_RESOURCE_WELL_PUT", 
    "CMD_RESOURCE_WELL_TAKE", 
    "ResourceWellAccountComponent", 
    "_getAccountRepository", 
    "absolute_import", 
    "json", 
    "typing"
  ]
}

### ResourceWellAccountComponent.BaseAccountExtensionComponent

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

### ResourceWellAccountComponent.BaseAccountExtensionComponent.account

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ResourceWellAccountComponent.BaseAccountExtensionComponent"
}

### ResourceWellAccountComponent.BaseAccountExtensionComponent.base

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ResourceWellAccountComponent.BaseAccountExtensionComponent"
}

### ResourceWellAccountComponent.BaseAccountExtensionComponent.instance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ResourceWellAccountComponent.BaseAccountExtensionComponent", 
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

### ResourceWellAccountComponent.CMD_RESOURCE_WELL_PUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### ResourceWellAccountComponent.CMD_RESOURCE_WELL_TAKE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### ResourceWellAccountComponent.ResourceWellAccountComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "putResources", 
    "takeBack"
  ], 
  "bases": [
    "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
  ]
}

### ResourceWellAccountComponent.ResourceWellAccountComponent.putResources

- Kind: method
- Signature: (self, resources, reward, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ResourceWellAccountComponent.ResourceWellAccountComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "resources", 
      "reward", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/ResourceWellAccountComponent.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ResourceWellAccountComponent.ResourceWellAccountComponent.takeBack

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ResourceWellAccountComponent.ResourceWellAccountComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/ResourceWellAccountComponent.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ResourceWellAccountComponent._getAccountRepository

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
    "filename": "resource_well/scripts/client/ResourceWellAccountComponent.py", 
    "first_line": 16, 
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

- ResourceWellAccountComponent.BaseAccountExtensionComponent — DECLARES_METHOD → ResourceWellAccountComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- ResourceWellAccountComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → ResourceWellAccountComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- ResourceWellAccountComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → ResourceWellAccountComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)
- ResourceWellAccountComponent.BaseAccountExtensionComponent — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)
- ResourceWellAccountComponent.ResourceWellAccountComponent — DECLARES_METHOD → ResourceWellAccountComponent.ResourceWellAccountComponent.putResources (Runtime class dictionary)
- ResourceWellAccountComponent.ResourceWellAccountComponent — DECLARES_METHOD → ResourceWellAccountComponent.ResourceWellAccountComponent.takeBack (Runtime class dictionary)
- ResourceWellAccountComponent.ResourceWellAccountComponent — INHERITS → BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)
- ResourceWellAccountComponent — IMPORTS → AccountCommands (Runtime module namespace reference)
- ResourceWellAccountComponent — IMPORTS → json (Runtime module namespace reference)
- ResourceWellAccountComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:04Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.

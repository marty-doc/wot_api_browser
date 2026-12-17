# OneTimeGiftAccountComponent runtime API

- Module: OneTimeGiftAccountComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:09:45Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### OneTimeGiftAccountComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BaseAccountExtensionComponent", 
    "OneTimeGiftAccountComponent", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "one_time_gift_account_commands"
  ]
}

### OneTimeGiftAccountComponent.BaseAccountExtensionComponent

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

### OneTimeGiftAccountComponent.BaseAccountExtensionComponent.account

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OneTimeGiftAccountComponent.BaseAccountExtensionComponent"
}

### OneTimeGiftAccountComponent.BaseAccountExtensionComponent.base

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OneTimeGiftAccountComponent.BaseAccountExtensionComponent"
}

### OneTimeGiftAccountComponent.BaseAccountExtensionComponent.instance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftAccountComponent.BaseAccountExtensionComponent", 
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

### OneTimeGiftAccountComponent.OneTimeGiftAccountComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "requestCollectorsCompensation", 
    "requestOneTimeGift", 
    "requestOneTimeGiftAdditionalReward", 
    "requestWDRBranch", 
    "requestWDRBranchCompensation"
  ], 
  "bases": [
    "BaseAccountExtensionComponent.BaseAccountExtensionComponent"
  ]
}

### OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestCollectorsCompensation

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftAccountComponent.OneTimeGiftAccountComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/OneTimeGiftAccountComponent.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestOneTimeGift

- Kind: method
- Signature: (self, branchToReceive, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftAccountComponent.OneTimeGiftAccountComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "branchToReceive", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/OneTimeGiftAccountComponent.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestOneTimeGiftAdditionalReward

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftAccountComponent.OneTimeGiftAccountComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/OneTimeGiftAccountComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestWDRBranch

- Kind: method
- Signature: (self, branchToReceive, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftAccountComponent.OneTimeGiftAccountComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "branchToReceive", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/OneTimeGiftAccountComponent.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestWDRBranchCompensation

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftAccountComponent.OneTimeGiftAccountComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/OneTimeGiftAccountComponent.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftAccountComponent._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- OneTimeGiftAccountComponent.BaseAccountExtensionComponent — DECLARES_METHOD → OneTimeGiftAccountComponent.BaseAccountExtensionComponent.instance (Runtime class dictionary)
- OneTimeGiftAccountComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → OneTimeGiftAccountComponent.BaseAccountExtensionComponent.account (Runtime property descriptor)
- OneTimeGiftAccountComponent.BaseAccountExtensionComponent — DECLARES_PROPERTY → OneTimeGiftAccountComponent.BaseAccountExtensionComponent.base (Runtime property descriptor)
- OneTimeGiftAccountComponent.BaseAccountExtensionComponent — INHERITS → BigWorld.StaticScriptComponent (Runtime class __bases__)
- OneTimeGiftAccountComponent.OneTimeGiftAccountComponent — DECLARES_METHOD → OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestCollectorsCompensation (Runtime class dictionary)
- OneTimeGiftAccountComponent.OneTimeGiftAccountComponent — DECLARES_METHOD → OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestOneTimeGift (Runtime class dictionary)
- OneTimeGiftAccountComponent.OneTimeGiftAccountComponent — DECLARES_METHOD → OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestOneTimeGiftAdditionalReward (Runtime class dictionary)
- OneTimeGiftAccountComponent.OneTimeGiftAccountComponent — DECLARES_METHOD → OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestWDRBranch (Runtime class dictionary)
- OneTimeGiftAccountComponent.OneTimeGiftAccountComponent — DECLARES_METHOD → OneTimeGiftAccountComponent.OneTimeGiftAccountComponent.requestWDRBranchCompensation (Runtime class dictionary)
- OneTimeGiftAccountComponent.OneTimeGiftAccountComponent — INHERITS → BaseAccountExtensionComponent.BaseAccountExtensionComponent (Runtime class __bases__)
- OneTimeGiftAccountComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- OneTimeGiftAccountComponent — IMPORTS → logging (Runtime module namespace reference)
- OneTimeGiftAccountComponent — IMPORTS → one_time_gift_common.one_time_gift_account_commands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:09:45Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 13 relationships.

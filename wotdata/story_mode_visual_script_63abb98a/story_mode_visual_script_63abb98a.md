# story_mode.visual_script runtime API

- Module: story_mode.visual_script
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:25Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### story_mode.visual_script

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ASPECT", 
    "IS_UE_EDITOR", 
    "VSBlockRegistrar", 
    "absolute_import", 
    "arena_blocks", 
    "enums", 
    "g_blockRegistrar", 
    "registerForGeneral", 
    "ui_blocks", 
    "vehicle_blocks", 
    "voiceover_blocks"
  ]
}

### story_mode.visual_script.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.visual_script.IS_UE_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### story_mode.visual_script.VSBlockRegistrar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "aspects", 
    "getBlocks", 
    "getContexts", 
    "getEnums", 
    "getStructs", 
    "getTypes", 
    "regBlock", 
    "regBlocksFromModule", 
    "regContext", 
    "regType", 
    "regTypesFromModule"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.visual_script.VSBlockRegistrar.aspects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.visual_script.VSBlockRegistrar"
}

### story_mode.visual_script.VSBlockRegistrar.getBlocks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.VSBlockRegistrar.getContexts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.VSBlockRegistrar.getEnums

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.VSBlockRegistrar.getStructs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.VSBlockRegistrar.getTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.VSBlockRegistrar.regBlock

- Kind: method
- Signature: (self, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "block"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.VSBlockRegistrar.regBlocksFromModule

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.VSBlockRegistrar.regContext

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.VSBlockRegistrar.regType

- Kind: method
- Signature: (self, cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.VSBlockRegistrar.regTypesFromModule

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/registrar.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.visual_script.g_blockRegistrar

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "_domainBlocks", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_domainStructs", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_aspects", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_isEngineLoadContexts", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_isEngineLoadBlocks", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_isEngineLoadTypes", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_domainEnums", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_domainContexts", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_domainTypes", 
      "type": "__builtin__.list"
    }
  ], 
  "class": "visual_script.registrar.VSBlockRegistrar"
}

### story_mode.visual_script.registerForGeneral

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
    "filename": "story_mode/scripts/client/story_mode/visual_script/__init__.py", 
    "first_line": 11, 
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

- story_mode.visual_script.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.visual_script.VSBlockRegistrar — DECLARES_METHOD → story_mode.visual_script.VSBlockRegistrar.getBlocks (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar — DECLARES_METHOD → story_mode.visual_script.VSBlockRegistrar.getContexts (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar — DECLARES_METHOD → story_mode.visual_script.VSBlockRegistrar.getEnums (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar — DECLARES_METHOD → story_mode.visual_script.VSBlockRegistrar.getStructs (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar — DECLARES_METHOD → story_mode.visual_script.VSBlockRegistrar.getTypes (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar — DECLARES_METHOD → story_mode.visual_script.VSBlockRegistrar.regBlock (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar — DECLARES_METHOD → story_mode.visual_script.VSBlockRegistrar.regBlocksFromModule (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar — DECLARES_METHOD → story_mode.visual_script.VSBlockRegistrar.regContext (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar — DECLARES_METHOD → story_mode.visual_script.VSBlockRegistrar.regType (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar — DECLARES_METHOD → story_mode.visual_script.VSBlockRegistrar.regTypesFromModule (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar — DECLARES_PROPERTY → story_mode.visual_script.VSBlockRegistrar.aspects (Runtime property descriptor)
- story_mode.visual_script.VSBlockRegistrar — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.visual_script — EXPOSES_RUNTIME_INSTANCE → visual_script.registrar.VSBlockRegistrar (Instance found in module global namespace)
- story_mode.visual_script — IMPORTS → story_mode.visual_script.arena_blocks (Runtime module namespace reference)
- story_mode.visual_script — IMPORTS → story_mode.visual_script.enums (Runtime module namespace reference)
- story_mode.visual_script — IMPORTS → story_mode.visual_script.ui_blocks (Runtime module namespace reference)
- story_mode.visual_script — IMPORTS → story_mode.visual_script.vehicle_blocks (Runtime module namespace reference)
- story_mode.visual_script — IMPORTS → story_mode.visual_script.voiceover_blocks (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:25Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 19 relationships.

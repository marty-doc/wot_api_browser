# grinch_common.visual_script_common runtime API

- Module: grinch_common.visual_script_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:01Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### grinch_common.visual_script_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ASPECT", 
    "VSBlockRegistrar", 
    "absolute_import", 
    "arena_blocks", 
    "cgf_blocks", 
    "g_blockRegistrar", 
    "vehicle_blocks"
  ]
}

### grinch_common.visual_script_common.ASPECT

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

### grinch_common.visual_script_common.VSBlockRegistrar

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

### grinch_common.visual_script_common.VSBlockRegistrar.aspects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar"
}

### grinch_common.visual_script_common.VSBlockRegistrar.getBlocks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar", 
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

### grinch_common.visual_script_common.VSBlockRegistrar.getContexts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar", 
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

### grinch_common.visual_script_common.VSBlockRegistrar.getEnums

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar", 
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

### grinch_common.visual_script_common.VSBlockRegistrar.getStructs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar", 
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

### grinch_common.visual_script_common.VSBlockRegistrar.getTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar", 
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

### grinch_common.visual_script_common.VSBlockRegistrar.regBlock

- Kind: method
- Signature: (self, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar", 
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

### grinch_common.visual_script_common.VSBlockRegistrar.regBlocksFromModule

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar", 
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

### grinch_common.visual_script_common.VSBlockRegistrar.regContext

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar", 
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

### grinch_common.visual_script_common.VSBlockRegistrar.regType

- Kind: method
- Signature: (self, cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar", 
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

### grinch_common.visual_script_common.VSBlockRegistrar.regTypesFromModule

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar", 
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

### grinch_common.visual_script_common.g_blockRegistrar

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch_common.visual_script_common.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.visual_script_common.VSBlockRegistrar — DECLARES_METHOD → grinch_common.visual_script_common.VSBlockRegistrar.getBlocks (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar — DECLARES_METHOD → grinch_common.visual_script_common.VSBlockRegistrar.getContexts (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar — DECLARES_METHOD → grinch_common.visual_script_common.VSBlockRegistrar.getEnums (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar — DECLARES_METHOD → grinch_common.visual_script_common.VSBlockRegistrar.getStructs (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar — DECLARES_METHOD → grinch_common.visual_script_common.VSBlockRegistrar.getTypes (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar — DECLARES_METHOD → grinch_common.visual_script_common.VSBlockRegistrar.regBlock (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar — DECLARES_METHOD → grinch_common.visual_script_common.VSBlockRegistrar.regBlocksFromModule (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar — DECLARES_METHOD → grinch_common.visual_script_common.VSBlockRegistrar.regContext (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar — DECLARES_METHOD → grinch_common.visual_script_common.VSBlockRegistrar.regType (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar — DECLARES_METHOD → grinch_common.visual_script_common.VSBlockRegistrar.regTypesFromModule (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar — DECLARES_PROPERTY → grinch_common.visual_script_common.VSBlockRegistrar.aspects (Runtime property descriptor)
- grinch_common.visual_script_common.VSBlockRegistrar — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.visual_script_common — EXPOSES_RUNTIME_INSTANCE → visual_script.registrar.VSBlockRegistrar (Instance found in module global namespace)
- grinch_common.visual_script_common — IMPORTS → grinch_common.visual_script_common.arena_blocks (Runtime module namespace reference)
- grinch_common.visual_script_common — IMPORTS → grinch_common.visual_script_common.cgf_blocks (Runtime module namespace reference)
- grinch_common.visual_script_common — IMPORTS → grinch_common.visual_script_common.vehicle_blocks (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:01Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 17 relationships.

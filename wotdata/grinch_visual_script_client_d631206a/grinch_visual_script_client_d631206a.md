# grinch.visual_script_client runtime API

- Module: grinch.visual_script_client
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:51Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### grinch.visual_script_client

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ASPECT", 
    "StackableAbilityContextClient", 
    "VSBlockRegistrar", 
    "ability_context", 
    "absolute_import", 
    "arena_blocks", 
    "enum_types", 
    "g_blockRegistrar", 
    "player_blocks", 
    "vehicle_blocks"
  ]
}

### grinch.visual_script_client.ASPECT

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

### grinch.visual_script_client.StackableAbilityContextClient

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getAbilityStacks", 
    "updateStacks"
  ], 
  "bases": [
    "visual_script_client.contexts.ability_context.AbilityContextClient"
  ]
}

### grinch.visual_script_client.StackableAbilityContextClient.getAbilityStacks

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.StackableAbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.visual_script_client.StackableAbilityContextClient.updateStacks

- Kind: method
- Signature: (self, stacks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.StackableAbilityContextClient", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stacks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/ability_context.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.VSBlockRegistrar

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

### grinch.visual_script_client.VSBlockRegistrar.aspects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar"
}

### grinch.visual_script_client.VSBlockRegistrar.getBlocks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar", 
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

### grinch.visual_script_client.VSBlockRegistrar.getContexts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar", 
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

### grinch.visual_script_client.VSBlockRegistrar.getEnums

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar", 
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

### grinch.visual_script_client.VSBlockRegistrar.getStructs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar", 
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

### grinch.visual_script_client.VSBlockRegistrar.getTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar", 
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

### grinch.visual_script_client.VSBlockRegistrar.regBlock

- Kind: method
- Signature: (self, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar", 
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

### grinch.visual_script_client.VSBlockRegistrar.regBlocksFromModule

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar", 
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

### grinch.visual_script_client.VSBlockRegistrar.regContext

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar", 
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

### grinch.visual_script_client.VSBlockRegistrar.regType

- Kind: method
- Signature: (self, cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar", 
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

### grinch.visual_script_client.VSBlockRegistrar.regTypesFromModule

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar", 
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

### grinch.visual_script_client.g_blockRegistrar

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

- grinch.visual_script_client.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.StackableAbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.StackableAbilityContextClient.getAbilityStacks (Runtime class dictionary)
- grinch.visual_script_client.StackableAbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.StackableAbilityContextClient.updateStacks (Runtime class dictionary)
- grinch.visual_script_client.StackableAbilityContextClient — INHERITS → visual_script_client.contexts.ability_context.AbilityContextClient (Runtime class __bases__)
- grinch.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → grinch.visual_script_client.VSBlockRegistrar.getBlocks (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → grinch.visual_script_client.VSBlockRegistrar.getContexts (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → grinch.visual_script_client.VSBlockRegistrar.getEnums (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → grinch.visual_script_client.VSBlockRegistrar.getStructs (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → grinch.visual_script_client.VSBlockRegistrar.getTypes (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → grinch.visual_script_client.VSBlockRegistrar.regBlock (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → grinch.visual_script_client.VSBlockRegistrar.regBlocksFromModule (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → grinch.visual_script_client.VSBlockRegistrar.regContext (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → grinch.visual_script_client.VSBlockRegistrar.regType (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → grinch.visual_script_client.VSBlockRegistrar.regTypesFromModule (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar — DECLARES_PROPERTY → grinch.visual_script_client.VSBlockRegistrar.aspects (Runtime property descriptor)
- grinch.visual_script_client.VSBlockRegistrar — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client — EXPOSES_RUNTIME_INSTANCE → visual_script.registrar.VSBlockRegistrar (Instance found in module global namespace)
- grinch.visual_script_client — IMPORTS → grinch.visual_script_client.ability_context (Runtime module namespace reference)
- grinch.visual_script_client — IMPORTS → grinch.visual_script_client.arena_blocks (Runtime module namespace reference)
- grinch.visual_script_client — IMPORTS → grinch.visual_script_client.enum_types (Runtime module namespace reference)
- grinch.visual_script_client — IMPORTS → grinch.visual_script_client.player_blocks (Runtime module namespace reference)
- grinch.visual_script_client — IMPORTS → grinch.visual_script_client.vehicle_blocks (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:51Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 22 relationships.

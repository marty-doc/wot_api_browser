# holiday_ops.visual_script_client runtime API

- Module: holiday_ops.visual_script_client
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:26Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### holiday_ops.visual_script_client

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ASPECT", 
    "VSBlockRegistrar", 
    "absolute_import", 
    "g_blockRegistrar", 
    "ho_blocks", 
    "winter_raid_entrypoint_blocks"
  ]
}

### holiday_ops.visual_script_client.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### holiday_ops.visual_script_client.VSBlockRegistrar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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

### holiday_ops.visual_script_client.VSBlockRegistrar.aspects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

### holiday_ops.visual_script_client.VSBlockRegistrar.getBlocks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

### holiday_ops.visual_script_client.VSBlockRegistrar.getContexts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

### holiday_ops.visual_script_client.VSBlockRegistrar.getEnums

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

### holiday_ops.visual_script_client.VSBlockRegistrar.getStructs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

### holiday_ops.visual_script_client.VSBlockRegistrar.getTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

### holiday_ops.visual_script_client.VSBlockRegistrar.regBlock

- Kind: method
- Signature: (self, block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

### holiday_ops.visual_script_client.VSBlockRegistrar.regBlocksFromModule

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

### holiday_ops.visual_script_client.VSBlockRegistrar.regContext

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

### holiday_ops.visual_script_client.VSBlockRegistrar.regType

- Kind: method
- Signature: (self, cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

### holiday_ops.visual_script_client.VSBlockRegistrar.regTypesFromModule

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

### holiday_ops.visual_script_client.g_blockRegistrar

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

- holiday_ops.visual_script_client.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → holiday_ops.visual_script_client.VSBlockRegistrar.getBlocks (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → holiday_ops.visual_script_client.VSBlockRegistrar.getContexts (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → holiday_ops.visual_script_client.VSBlockRegistrar.getEnums (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → holiday_ops.visual_script_client.VSBlockRegistrar.getStructs (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → holiday_ops.visual_script_client.VSBlockRegistrar.getTypes (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → holiday_ops.visual_script_client.VSBlockRegistrar.regBlock (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → holiday_ops.visual_script_client.VSBlockRegistrar.regBlocksFromModule (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → holiday_ops.visual_script_client.VSBlockRegistrar.regContext (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → holiday_ops.visual_script_client.VSBlockRegistrar.regType (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar — DECLARES_METHOD → holiday_ops.visual_script_client.VSBlockRegistrar.regTypesFromModule (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar — DECLARES_PROPERTY → holiday_ops.visual_script_client.VSBlockRegistrar.aspects (Runtime property descriptor)
- holiday_ops.visual_script_client.VSBlockRegistrar — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.visual_script_client — EXPOSES_RUNTIME_INSTANCE → visual_script.registrar.VSBlockRegistrar (Instance found in module global namespace)
- holiday_ops.visual_script_client — IMPORTS → holiday_ops.visual_script_client.ho_blocks (Runtime module namespace reference)
- holiday_ops.visual_script_client — IMPORTS → holiday_ops.visual_script_client.winter_raid_entrypoint_blocks (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:26Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 16 relationships.

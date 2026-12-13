# cgf_client_common.entity_dyn_components runtime API

- Module: cgf_client_common.entity_dyn_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:23Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### cgf_client_common.entity_dyn_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponentStub", 
    "IS_EDITOR", 
    "ReplicableDynamicScriptComponent", 
    "absolute_import"
  ]
}

### cgf_client_common.entity_dyn_components.DynamicScriptComponentStub

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_client_common.entity_dyn_components.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_client_common.entity_dyn_components.ReplicableDynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "cell", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.PyDynamicComponent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_client_common.entity_dyn_components.DynamicScriptComponentStub — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_client_common.entity_dyn_components.ReplicableDynamicScriptComponent — INHERITS → __builtin__.PyDynamicComponent (Runtime class __bases__)
- cgf_client_common.entity_dyn_components — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:23Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.

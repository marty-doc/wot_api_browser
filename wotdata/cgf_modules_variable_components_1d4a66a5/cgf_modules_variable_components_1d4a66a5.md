# cgf_modules.variable_components runtime API

- Module: cgf_modules.variable_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:15Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### cgf_modules.variable_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "VariableStorageComponent"
  ]
}

### cgf_modules.variable_components.VariableStorageComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getVarVal", 
    "modify"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_modules.variable_components.VariableStorageComponent.getVarVal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVarVal(self: cgf_modules.variable_components.VariableStorageComponent, arg0: BW::variables::VariableName) -> rttr::variant


Attributes JSON:
{
  "owner_class": "cgf_modules.variable_components.VariableStorageComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVarVal(self: cgf_modules.variable_components.VariableStorageComponent, arg0: BW::variables::VariableName) -> rttr::variant\n", 
    "kind": "native_callable"
  }
}

### cgf_modules.variable_components.VariableStorageComponent.modify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

modify(self: cgf_modules.variable_components.VariableStorageComponent, arg0: cgf::GameObject, arg1: BW::variables::VariableName, arg2: BW::variables::VarValue) -> None


Attributes JSON:
{
  "owner_class": "cgf_modules.variable_components.VariableStorageComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "modify(self: cgf_modules.variable_components.VariableStorageComponent, arg0: cgf::GameObject, arg1: BW::variables::VariableName, arg2: BW::variables::VarValue) -> None\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_modules.variable_components.VariableStorageComponent — DECLARES_METHOD → cgf_modules.variable_components.VariableStorageComponent.getVarVal (Runtime class dictionary)
- cgf_modules.variable_components.VariableStorageComponent — DECLARES_METHOD → cgf_modules.variable_components.VariableStorageComponent.modify (Runtime class dictionary)
- cgf_modules.variable_components.VariableStorageComponent — INHERITS → CGF.IComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:15Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.

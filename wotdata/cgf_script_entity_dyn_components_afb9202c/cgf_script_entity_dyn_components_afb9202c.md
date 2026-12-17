# cgf_script.entity_dyn_components runtime API

- Module: cgf_script.entity_dyn_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:18Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### cgf_script.entity_dyn_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BWEntitiyComponentTracker", 
    "absolute_import", 
    "processCreateDynamicComponent", 
    "processDestroyDynamicComponent"
  ]
}

### cgf_script.entity_dyn_components.BWEntitiyComponentTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_script.entity_dyn_components.BWEntitiyComponentTracker.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_script.entity_dyn_components.BWEntitiyComponentTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/entity_dyn_components.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_script.entity_dyn_components.BWEntitiyComponentTracker.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_script.entity_dyn_components.BWEntitiyComponentTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/entity_dyn_components.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_script.entity_dyn_components.processCreateDynamicComponent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

processCreateDynamicComponent(arg0: cgf::network::ObjectNetworkId, arg1: int, arg2: BW::ScriptObject) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "processCreateDynamicComponent(arg0: cgf::network::ObjectNetworkId, arg1: int, arg2: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_script.entity_dyn_components.processDestroyDynamicComponent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

processDestroyDynamicComponent(arg0: cgf::network::ObjectNetworkId, arg1: int, arg2: BW::ScriptObject) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "processDestroyDynamicComponent(arg0: cgf::network::ObjectNetworkId, arg1: int, arg2: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_script.entity_dyn_components.BWEntitiyComponentTracker — DECLARES_METHOD → cgf_script.entity_dyn_components.BWEntitiyComponentTracker.onDynamicComponentCreated (Runtime class dictionary)
- cgf_script.entity_dyn_components.BWEntitiyComponentTracker — DECLARES_METHOD → cgf_script.entity_dyn_components.BWEntitiyComponentTracker.onDynamicComponentDestroyed (Runtime class dictionary)
- cgf_script.entity_dyn_components.BWEntitiyComponentTracker — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:18Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 3 relationships.

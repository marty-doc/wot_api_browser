# cgf_script.entity_dyn_components runtime API

- Module: cgf_script.entity_dyn_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:20Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### cgf_script.entity_dyn_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "attribute_count": 6, 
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
  "owner_class": "cgf_script.entity_dyn_components.BWEntitiyComponentTracker"
}

### cgf_script.entity_dyn_components.BWEntitiyComponentTracker.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_script.entity_dyn_components.BWEntitiyComponentTracker"
}

### cgf_script.entity_dyn_components.processCreateDynamicComponent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

processCreateDynamicComponent(arg0: cgf::network::ObjectNetworkId, arg1: int, arg2: BW::ScriptObject) -> None


Attributes JSON:
{
  "callable": true
}

### cgf_script.entity_dyn_components.processDestroyDynamicComponent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

processDestroyDynamicComponent(arg0: cgf::network::ObjectNetworkId, arg1: int, arg2: BW::ScriptObject) -> None


Attributes JSON:
{
  "callable": true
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

- 2026-12-12T22:38:31Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 3 relationships.

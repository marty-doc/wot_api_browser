# vehicles.components.component_events runtime API

- Module: vehicles.components.component_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:33Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### vehicles.components.component_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ClientEventsContainerCoreIntegration", 
    "VehicleComponentEventsCoreIntegration", 
    "absolute_import", 
    "typing"
  ]
}

### vehicles.components.component_events.ClientEventsContainerCoreIntegration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_attachToEventsContainer"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener"
  ]
}

### vehicles.components.component_events.ClientEventsContainerCoreIntegration._attachToEventsContainer

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_events.ClientEventsContainerCoreIntegration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.component_events.VehicleComponentEventsCoreIntegration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_attachToEventsContainer"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainerCoreIntegration"
  ]
}

### vehicles.components.component_events.VehicleComponentEventsCoreIntegration._attachToEventsContainer

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_events.VehicleComponentEventsCoreIntegration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_events.py", 
    "first_line": 21, 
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

- vehicles.components.component_events.ClientEventsContainerCoreIntegration — DECLARES_METHOD → vehicles.components.component_events.ClientEventsContainerCoreIntegration._attachToEventsContainer (Runtime class dictionary)
- vehicles.components.component_events.ClientEventsContainerCoreIntegration — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.components.component_events.VehicleComponentEventsCoreIntegration — DECLARES_METHOD → vehicles.components.component_events.VehicleComponentEventsCoreIntegration._attachToEventsContainer (Runtime class dictionary)
- vehicles.components.component_events.VehicleComponentEventsCoreIntegration — INHERITS → events_containers.common.containers.events.ClientEventsContainerCoreIntegration (Runtime class __bases__)
- vehicles.components.component_events — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:33Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 5 relationships.

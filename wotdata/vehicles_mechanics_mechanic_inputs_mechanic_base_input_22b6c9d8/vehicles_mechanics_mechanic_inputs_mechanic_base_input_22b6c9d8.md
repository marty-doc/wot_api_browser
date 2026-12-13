# vehicles.mechanics.mechanic_inputs.mechanic_base_input runtime API

- Module: vehicles.mechanics.mechanic_inputs.mechanic_base_input
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:47Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_inputs.mechanic_base_input

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BaseMechanicInput", 
    "ContainersListener", 
    "IComponentLifeCycleListenerLogic", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "eventHandler"
  ]
}

### vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_register", 
    "onComponentAvatarReady", 
    "onComponentDestroyed"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
  ]
}

### vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput._register

- Kind: method
- Signature: (self, profile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput"
}

### vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput.onComponentAvatarReady

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput"
}

### vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput.onComponentDestroyed

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput"
}

### vehicles.mechanics.mechanic_inputs.mechanic_base_input.ContainersListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

### vehicles.mechanics.mechanic_inputs.mechanic_base_input.ContainersListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_base_input.ContainersListener"
}

### vehicles.mechanics.mechanic_inputs.mechanic_base_input.ContainersListener.subscribeTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_base_input.ContainersListener"
}

### vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "onComponentAppearanceReady", 
    "onComponentAppearanceReset", 
    "onComponentAvatarReady", 
    "onComponentDestroyed", 
    "onComponentParamsCollected"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic.onComponentAppearanceReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic"
}

### vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic.onComponentAppearanceReset

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic"
}

### vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic.onComponentAvatarReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic"
}

### vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic.onComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic"
}

### vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic.onComponentParamsCollected

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic"
}

### vehicles.mechanics.mechanic_inputs.mechanic_base_input.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicles.mechanics.mechanic_inputs.mechanic_base_input.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput._register (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput.onComponentAvatarReady (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput.onComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput — INHERITS → events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_base_input.ContainersListener — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_base_input.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_base_input.ContainersListener — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_base_input.ContainersListener.subscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_base_input.ContainersListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_base_input.ContainersListener — INHERITS → events_handler.EventsHandler (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic.onComponentAppearanceReady (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic.onComponentAppearanceReset (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic.onComponentAvatarReady (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic.onComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic.onComponentParamsCollected (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_base_input.IComponentLifeCycleListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:47Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.

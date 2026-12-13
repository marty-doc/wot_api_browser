# vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models runtime API

- Module: vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:42Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "IMechanicState", 
    "LowChargeShotPublicMechanicState", 
    "LowChargeShotVisualState", 
    "ReprInjector", 
    "absolute_import", 
    "typing"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.IMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.IMechanicState"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "fromComponentStatus", 
    "isTransition"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, state, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotVisualState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FULL_SHOT", 
    "NONE", 
    "QUICK_SHOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.ReprInjector"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.ReprInjector"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.IMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.IMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotVisualState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.ReprInjector — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.ReprInjector — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:42Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 11 relationships.

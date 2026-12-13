# vehicles.mechanics.gun_mechanics.low_charge_shot.private runtime API

- Module: vehicles.mechanics.gun_mechanics.low_charge_shot.private
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:41Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.low_charge_shot.private

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "DEFAULT_MECHANIC_STATE", 
    "LowChargeShotAmmoState", 
    "LowChargeShotMechanicState", 
    "LowChargeShotReloadingState", 
    "LowChargeShotUILogging", 
    "absolute_import", 
    "mechanic_logging", 
    "mechanic_models"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.DEFAULT_MECHANIC_STATE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "canShootValidation", 
    "getAmmoMode", 
    "getShootPossibility"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "calculateTimeLeft", 
    "duration", 
    "fromComponentStatus", 
    "isTransition"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState.calculateTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, status, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotReloadingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALMOST_FINISHED", 
    "EMPTY", 
    "FULL_CHARGE", 
    "INITIAL_RELOAD", 
    "LOW_CHARGE", 
    "NONE", 
    "QUICK_RELOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_LowChargeShotUILogging__onShotBlocked", 
    "_LowChargeShotUILogging__sessionProvider", 
    "onEventsContainerDestroy", 
    "onStatePrepared", 
    "onStateTransition", 
    "subscribe"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging._LowChargeShotUILogging__onShotBlocked

- Kind: method
- Signature: (self, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging.onEventsContainerDestroy

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging.subscribe

- Kind: method
- Signature: (self, mechanicComponent, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState.getShootPossibility (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState.calculateTimeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState.duration (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotReloadingState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging._LowChargeShotUILogging__onShotBlocked (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging.subscribe (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private — IMPORTS → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private — IMPORTS → vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:41Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 21 relationships.

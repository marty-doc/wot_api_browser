# vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher runtime API

- Module: vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:41Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AuxiliaryRocketLauncherAmmoMode", 
    "AuxiliaryRocketLauncherAmmoState", 
    "AuxiliaryRocketLauncherCustomIntegrations", 
    "AuxiliaryRocketLauncherState", 
    "AuxiliaryRocketLauncherStatesEvents", 
    "SERVER_TICK_LENGTH", 
    "absolute_import", 
    "activateEventsContainer", 
    "createAuxiliaryRocketLauncherStatesEvents", 
    "custom_integrations", 
    "mechanic_events", 
    "mechanic_models"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getActiveMode", 
    "getShellMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode.getActiveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/mechanic_models.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellIntCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/mechanic_models.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getAmmoMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/mechanic_models.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_AuxiliaryRocketLauncherCustomIntegrations__sessionProvider", 
    "_AuxiliaryRocketLauncherCustomIntegrations__updateArmorFlashlightVisibility", 
    "isPlayerVehicle", 
    "onEventsContainerDestroy", 
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations._AuxiliaryRocketLauncherCustomIntegrations__updateArmorFlashlightVisibility

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/custom_integrations.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations.onEventsContainerDestroy

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/custom_integrations.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/custom_integrations.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/custom_integrations.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isTransition", 
    "isValidForAimingMode", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/mechanic_models.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState.isValidForAimingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/mechanic_models.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createCoreIntegration"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherStatesEvents._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherStatesEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/mechanic_events.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.activateEventsContainer

- Kind: function
- Signature: (withDebug=True, withCGF=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "withDebug", 
      "withCGF"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.createAuxiliaryRocketLauncherStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode — INHERITS → gui.battle_control.components_states.ammo.shells.DefaultAmmoMode (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations._AuxiliaryRocketLauncherCustomIntegrations__updateArmorFlashlightVisibility (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations.isPlayerVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherStatesEvents — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState.isValidForAimingMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState.progress (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState — INHERITS → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher — IMPORTS → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher — IMPORTS → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher — IMPORTS → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:41Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 23 relationships.

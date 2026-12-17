# vehicles.mechanics.generic_mechanics.bustle_feed runtime API

- Module: vehicles.mechanics.generic_mechanics.bustle_feed
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:37Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### vehicles.mechanics.generic_mechanics.bustle_feed

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BustleFeedAmmoMode", 
    "BustleFeedAmmoState", 
    "BustleFeedComponentParams", 
    "BustleFeedState", 
    "BustleFeedStatesEvents", 
    "DEFAULT_BUSTLE_FEED_PARAMS", 
    "SERVER_TICK_LENGTH", 
    "absolute_import", 
    "activateEventsContainer", 
    "createBustleFeedStatesEvents", 
    "mechanic_events", 
    "mechanic_interfaces", 
    "mechanic_models", 
    "typing"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getActiveMode", 
    "getModifiedShells", 
    "getShellMode", 
    "isActiveBustleFeed", 
    "isBustleFeedReloadModifierActive", 
    "isBustleShotShell"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.getActiveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.getModifiedShells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.getShellMode

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellIntCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.isActiveBustleFeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.isBustleFeedReloadModifierActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.isBustleShotShell

- Kind: method
- Signature: (self, shellIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellIntCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BustleFeedAmmoState__canChangeCurrentShell", 
    "canChangeVehicleSetting", 
    "getAmmoMode", 
    "getShellReloadTimes"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState._BustleFeedAmmoState__canChangeCurrentShell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currShell", 
      "shellChangeTime", 
      "shells"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "activationTime", 
    "fromMechanicParams", 
    "modifiedShells", 
    "shotReloadFactor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams.activationTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "params", 
      "vehDescr"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams.modifiedShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams.shotReloadFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isSwitchState", 
    "isTransition", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState.isSwitchState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_createCoreIntegration", 
    "processReloadTriggered"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents", 
    "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedEventsLogic"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_events.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents.processReloadTriggered

- Kind: method
- Signature: (self, shell, side, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "shell", 
      "side", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_events.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.bustle_feed.DEFAULT_BUSTLE_FEED_PARAMS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_BustleFeedComponentParams__activationTime", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BustleFeedComponentParams__shotReloadFactor", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_BustleFeedComponentParams__modifiedShells", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.activateEventsContainer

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

### vehicles.mechanics.generic_mechanics.bustle_feed.createBustleFeedStatesEvents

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

- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.getModifiedShells (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.isBustleShotShell (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.isActiveBustleFeed (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode.isBustleFeedReloadModifierActive (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoMode — INHERITS → gui.battle_control.components_states.ammo.shells.DefaultAmmoMode (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState._BustleFeedAmmoState__canChangeCurrentShell (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState.getShellReloadTimes (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams.activationTime (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams.modifiedShells (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams.shotReloadFactor (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedComponentParams — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents.processReloadTriggered (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents — INHERITS → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedEventsLogic (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState.isSwitchState (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState.isTransition (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState.progress (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState — INHERITS → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.BustleFeedState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams (Instance found in module global namespace)
- vehicles.mechanics.generic_mechanics.bustle_feed — IMPORTS → typing (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.bustle_feed — IMPORTS → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.bustle_feed — IMPORTS → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.bustle_feed — IMPORTS → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:37Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 32 relationships.

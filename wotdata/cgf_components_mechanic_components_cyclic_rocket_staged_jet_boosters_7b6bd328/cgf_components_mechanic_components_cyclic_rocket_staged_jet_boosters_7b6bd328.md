# cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters runtime API

- Module: cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:40Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CGF", 
    "StagedJetBoostersComponentSystem", 
    "StagedJetBoostersController", 
    "absolute_import"
  ]
}

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Activated", 
    "Deactivated", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/cyclic_rocket/staged_jet_boosters.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_INPUT_ACTION_NAME", 
    "_INPUT_PROFILE_NAME", 
    "_StagedJetBoostersController__updateMechanicState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "attachInput", 
    "commandsEvents", 
    "createInputLogger", 
    "detachInput", 
    "getMechanicLogState", 
    "getMechanicState", 
    "left", 
    "onDestroy", 
    "right", 
    "set_acceleratorStatus", 
    "set_stateStatus", 
    "stateController", 
    "statesEvents", 
    "tryActivate", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "cgf_components_common.vehicle_mechanics.staged_jet_boosters.StagedJetBoostersControllerDescriptor", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent", 
    "vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent"
  ]
}

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController._StagedJetBoostersController__updateMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StagedJetBoostersController.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StagedJetBoostersController.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StagedJetBoostersController.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/StagedJetBoostersController.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.attachInput

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController", 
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

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.createInputLogger

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController", 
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

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.detachInput

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController", 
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

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.getMechanicLogState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StagedJetBoostersController.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StagedJetBoostersController.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StagedJetBoostersController.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.set_acceleratorStatus

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.set_stateStatus

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.tryActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/StagedJetBoostersController.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersComponentSystem — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersComponentSystem.update (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController._StagedJetBoostersController__updateMechanicState (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController._collectComponentParams (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController._onAppearanceReady (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController._onComponentAppearanceUpdate (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.attachInput (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.createInputLogger (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.detachInput (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.getMechanicLogState (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.getMechanicState (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.onDestroy (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.set_acceleratorStatus (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.set_stateStatus (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.tryActivate (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.commandsEvents (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.statesEvents (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.vehicleMechanicKey (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — INHERITS → cgf_components_common.vehicle_mechanics.staged_jet_boosters.StagedJetBoostersControllerDescriptor (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — INHERITS → vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:40Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 25 relationships.

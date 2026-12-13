# cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker runtime API

- Module: cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:13Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AcceleratorStatus", 
    "AcceleratorStatusTrackerComponent", 
    "AcceleratorStatusTrackerComponentSystem", 
    "CGF", 
    "ComponentProperty", 
    "StagedJetBoostersController", 
    "absolute_import", 
    "registerComponent"
  ]
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BOTH", 
    "LEFT", 
    "NONE", 
    "RIGHT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "target", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "Activated", 
    "BoosterAccess", 
    "Deactivated", 
    "Iterate", 
    "Reactions", 
    "_AcceleratorStatusTrackerComponentSystem__update", 
    "commonUpdate", 
    "onAdded", 
    "onProcess", 
    "onRemoved", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem._AcceleratorStatusTrackerComponentSystem__update

- Kind: method
- Signature: (self, tracker, status, flag, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.onAdded

- Kind: method
- Signature: (self, go, tracker, boosterAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.onProcess

- Kind: method
- Signature: (self, tracker, boosterAccess, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.onRemoved

- Kind: method
- Signature: (self, tracker, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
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

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController._StagedJetBoostersController__updateMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.attachInput

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.createInputLogger

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.detachInput

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.getMechanicLogState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.set_acceleratorStatus

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.set_stateStatus

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.tryActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.registerComponent

- Kind: function
- Signature: (cls)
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

- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem._AcceleratorStatusTrackerComponentSystem__update (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.commonUpdate (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.onAdded (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.onProcess (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.onRemoved (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.periodUpdate (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.index (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.name (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController._StagedJetBoostersController__updateMechanicState (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController._collectComponentParams (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController._onAppearanceReady (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController._onComponentAppearanceUpdate (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.attachInput (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.createInputLogger (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.detachInput (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.getMechanicLogState (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.getMechanicState (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.onDestroy (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.set_acceleratorStatus (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.set_stateStatus (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.tryActivate (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.commandsEvents (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.statesEvents (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.vehicleMechanicKey (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — INHERITS → cgf_components_common.vehicle_mechanics.staged_jet_boosters.StagedJetBoostersControllerDescriptor (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — INHERITS → vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:26Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 38 relationships.

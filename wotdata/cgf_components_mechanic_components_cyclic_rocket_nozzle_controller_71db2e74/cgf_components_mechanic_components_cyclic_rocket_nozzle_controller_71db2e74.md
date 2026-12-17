# cgf_components.mechanic_components.cyclic_rocket.nozzle_controller runtime API

- Module: cgf_components.mechanic_components.cyclic_rocket.nozzle_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:39Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AcceleratorStatus", 
    "CGF", 
    "ComponentProperty", 
    "CyclicActivatorComponent", 
    "IS_EDITOR", 
    "NozzleActivationSyncComponent", 
    "NozzleController", 
    "NozzleControllerComponentSystem", 
    "PHASED_MECHANIC_STATE", 
    "StagedJetBoostersController", 
    "absolute_import", 
    "division", 
    "registerComponent"
  ]
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.AcceleratorStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty"
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty"
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty"
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty"
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "duration", 
    "loopCount", 
    "startOffset"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent"
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent.loopCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent"
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent.startOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent"
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleActivationSyncComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "endOffset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "activeStateGameObject", 
    "boosterType", 
    "category", 
    "domain", 
    "editorTitle", 
    "endStateGameObject", 
    "failedStateGameObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Activated", 
    "BoosterAccess", 
    "Deactivated", 
    "NozzleActivated", 
    "NozzleControllerAccess", 
    "NozzleDeactivated", 
    "Reactions", 
    "onAddedNozzle", 
    "onAddedSync", 
    "onRemovedNozzle", 
    "onRemovedSync", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.onAddedNozzle

- Kind: method
- Signature: (self, go, nozzle, queue, boosterAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "go", 
      "nozzle", 
      "queue", 
      "boosterAccess"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/cyclic_rocket/nozzle_controller.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.onAddedSync

- Kind: method
- Signature: (self, go, sync, activator, boosterAccess, nozzleAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "go", 
      "sync", 
      "activator", 
      "boosterAccess", 
      "nozzleAccess"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/cyclic_rocket/nozzle_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.onRemovedNozzle

- Kind: method
- Signature: (self, nozzle, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nozzle", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/cyclic_rocket/nozzle_controller.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.onRemovedSync

- Kind: method
- Signature: (self, sync, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sync", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/cyclic_rocket/nozzle_controller.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/cyclic_rocket/nozzle_controller.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.PHASED_MECHANIC_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "DEPLOYING", 
    "DISABLED", 
    "EMPTY", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.PHASED_MECHANIC_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.PHASED_MECHANIC_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController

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

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController._StagedJetBoostersController__updateMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController", 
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

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController", 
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

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController", 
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

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController", 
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

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.attachInput

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController", 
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

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.createInputLogger

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController", 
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

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.detachInput

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController", 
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

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.getMechanicLogState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController", 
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

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController", 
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

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController", 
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

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.set_acceleratorStatus

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController", 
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

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.set_stateStatus

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController", 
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

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.tryActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController", 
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

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.AcceleratorStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.index (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.name (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent.duration (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent.loopCount (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent.startOffset (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleActivationSyncComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.onAddedNozzle (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.onAddedSync (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.onRemovedNozzle (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.onRemovedSync (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.update (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleController — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.PHASED_MECHANIC_STATE — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.PHASED_MECHANIC_STATE.toString (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController._StagedJetBoostersController__updateMechanicState (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController._collectComponentParams (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController._onAppearanceReady (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController._onComponentAppearanceUpdate (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.attachInput (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.createInputLogger (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.detachInput (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.getMechanicLogState (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.getMechanicState (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.onDestroy (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.set_acceleratorStatus (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.set_stateStatus (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — DECLARES_METHOD → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.tryActivate (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.commandsEvents (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.statesEvents (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — DECLARES_PROPERTY → cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.vehicleMechanicKey (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — INHERITS → cgf_components_common.vehicle_mechanics.staged_jet_boosters.StagedJetBoostersControllerDescriptor (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — INHERITS → vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:39Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 43 relationships.

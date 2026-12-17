# cgf_components.mechanic_components.bustle_feed runtime API

- Module: cgf_components.mechanic_components.bustle_feed
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:37Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### cgf_components.mechanic_components.bustle_feed

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BustleFeedController", 
    "BustleFeedVariableStorageCachingSystem", 
    "CGF", 
    "IS_CLIENT", 
    "VariableStorageComponent", 
    "absolute_import"
  ]
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_BustleFeedController__updateVehicleGunReloadTime", 
    "_INPUT_ACTION_NAME", 
    "_INPUT_PROFILE_NAME", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "commandsEvents", 
    "getComponentParams", 
    "getMechanicState", 
    "getVariableStorageGO", 
    "onCollectAmmoStates", 
    "onCollectShotParams", 
    "onDestroy", 
    "onObserverVehicleDataUpdated", 
    "setVariableStorageGO", 
    "set_reloadStatus", 
    "set_status", 
    "startBustleReload", 
    "statesEvents", 
    "tryActivate", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController._BustleFeedController__updateVehicleGunReloadTime

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.getVariableStorageGO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.onCollectAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoStates"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.onCollectShotParams

- Kind: method
- Signature: (self, shotParamsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotParamsList"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.onObserverVehicleDataUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.setVariableStorageGO

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.set_reloadStatus

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.set_status

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.startBustleReload

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.tryActivate

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController", 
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

### cgf_components.mechanic_components.bustle_feed.BustleFeedController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedController"
}

### cgf_components.mechanic_components.bustle_feed.BustleFeedVariableStorageCachingSystem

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

### cgf_components.mechanic_components.bustle_feed.BustleFeedVariableStorageCachingSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.BustleFeedVariableStorageCachingSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/mechanic_components/bustle_feed.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.mechanic_components.bustle_feed.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.mechanic_components.bustle_feed.VariableStorageComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getVarVal", 
    "modify"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.mechanic_components.bustle_feed.VariableStorageComponent.getVarVal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVarVal(self: cgf_modules.variable_components.VariableStorageComponent, arg0: BW::variables::VariableName) -> rttr::variant


Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.VariableStorageComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVarVal(self: cgf_modules.variable_components.VariableStorageComponent, arg0: BW::variables::VariableName) -> rttr::variant\n", 
    "kind": "native_callable"
  }
}

### cgf_components.mechanic_components.bustle_feed.VariableStorageComponent.modify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

modify(self: cgf_modules.variable_components.VariableStorageComponent, arg0: cgf::GameObject, arg1: BW::variables::VariableName, arg2: BW::variables::VarValue) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.mechanic_components.bustle_feed.VariableStorageComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "modify(self: cgf_modules.variable_components.VariableStorageComponent, arg0: cgf::GameObject, arg1: BW::variables::VariableName, arg2: BW::variables::VarValue) -> None\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedController._BustleFeedController__updateVehicleGunReloadTime (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedController._collectComponentParams (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedController._onAppearanceReady (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedController._onAvatarReady (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedController._onComponentAppearanceUpdate (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedController._onComponentAvatarUpdate (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedController.getComponentParams (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedController.getMechanicState (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedController.getVariableStorageGO (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedController.onCollectAmmoStates (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedController.onCollectShotParams (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedController.onDestroy (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedController.onObserverVehicleDataUpdated (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedController.setVariableStorageGO (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedController.set_reloadStatus (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedController.set_status (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedController.startBustleReload (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedController.tryActivate (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_PROPERTY → cgf_components.mechanic_components.bustle_feed.BustleFeedController.commandsEvents (Runtime property descriptor)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_PROPERTY → cgf_components.mechanic_components.bustle_feed.BustleFeedController.statesEvents (Runtime property descriptor)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — DECLARES_PROPERTY → cgf_components.mechanic_components.bustle_feed.BustleFeedController.vehicleMechanicKey (Runtime property descriptor)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- cgf_components.mechanic_components.bustle_feed.BustleFeedController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- cgf_components.mechanic_components.bustle_feed.BustleFeedVariableStorageCachingSystem — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.BustleFeedVariableStorageCachingSystem.update (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.BustleFeedVariableStorageCachingSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.mechanic_components.bustle_feed.VariableStorageComponent — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.VariableStorageComponent.getVarVal (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.VariableStorageComponent — DECLARES_METHOD → cgf_components.mechanic_components.bustle_feed.VariableStorageComponent.modify (Runtime class dictionary)
- cgf_components.mechanic_components.bustle_feed.VariableStorageComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.mechanic_components.bustle_feed — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:37Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 31 relationships.

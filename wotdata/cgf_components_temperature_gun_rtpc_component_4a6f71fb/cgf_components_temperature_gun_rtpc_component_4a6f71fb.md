# cgf_components.temperature_gun_rtpc_component runtime API

- Module: cgf_components.temperature_gun_rtpc_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:51Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### cgf_components.temperature_gun_rtpc_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "IS_CLIENT", 
    "SoundGroups", 
    "TemperatureGunController", 
    "TemperatureGunMechanicSystem", 
    "TemperatureGunRTPCComponent", 
    "absolute_import", 
    "registerComponent", 
    "typing"
  ]
}

### cgf_components.temperature_gun_rtpc_component.ComponentProperty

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

### cgf_components.temperature_gun_rtpc_component.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.ComponentProperty", 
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

### cgf_components.temperature_gun_rtpc_component.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.temperature_gun_rtpc_component.ComponentProperty"
}

### cgf_components.temperature_gun_rtpc_component.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.temperature_gun_rtpc_component.ComponentProperty"
}

### cgf_components.temperature_gun_rtpc_component.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.temperature_gun_rtpc_component.ComponentProperty"
}

### cgf_components.temperature_gun_rtpc_component.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.temperature_gun_rtpc_component.ComponentProperty"
}

### cgf_components.temperature_gun_rtpc_component.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_TemperatureGunController__updateMechanicState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "getComponentParams", 
    "getMechanicState", 
    "onCollectAmmoStates", 
    "onDestroy", 
    "set_stateStatus", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController._TemperatureGunController__updateMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController.onCollectAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoStates"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController.set_stateStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/TemperatureGunController.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController"
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunController"
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Reactions", 
    "TemperatureControllerAccess", 
    "TemperatureGunActivated", 
    "TemperatureGunDeactivated", 
    "TemperatureGunIterate", 
    "_TemperatureGunMechanicSystem__getTemperatureGunProgress", 
    "_TemperatureGunMechanicSystem__resolveController", 
    "_TemperatureGunMechanicSystem__setGunTemperature", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__getTemperatureGunProgress

- Kind: method
- Signature: (cls, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/temperature_gun_rtpc_component.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__resolveController

- Kind: method
- Signature: (self, rtpc, go, controllerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rtpc", 
      "go", 
      "controllerAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/temperature_gun_rtpc_component.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__setGunTemperature

- Kind: method
- Signature: (cls, rtpc, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "rtpc", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/temperature_gun_rtpc_component.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/temperature_gun_rtpc_component.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/temperature_gun_rtpc_component.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.temperature_gun_rtpc_component.TemperatureGunRTPCComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "RTPCName", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.temperature_gun_rtpc_component.registerComponent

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

- cgf_components.temperature_gun_rtpc_component.ComponentProperty — DECLARES_METHOD → cgf_components.temperature_gun_rtpc_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.temperature_gun_rtpc_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components.temperature_gun_rtpc_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.temperature_gun_rtpc_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.temperature_gun_rtpc_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.temperature_gun_rtpc_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components.temperature_gun_rtpc_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.temperature_gun_rtpc_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.temperature_gun_rtpc_component.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController — DECLARES_METHOD → cgf_components.temperature_gun_rtpc_component.TemperatureGunController._TemperatureGunController__updateMechanicState (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController — DECLARES_METHOD → cgf_components.temperature_gun_rtpc_component.TemperatureGunController._collectComponentParams (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController — DECLARES_METHOD → cgf_components.temperature_gun_rtpc_component.TemperatureGunController._onAppearanceReady (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController — DECLARES_METHOD → cgf_components.temperature_gun_rtpc_component.TemperatureGunController._onComponentAppearanceUpdate (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController — DECLARES_METHOD → cgf_components.temperature_gun_rtpc_component.TemperatureGunController._onComponentAvatarUpdate (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController — DECLARES_METHOD → cgf_components.temperature_gun_rtpc_component.TemperatureGunController.getComponentParams (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController — DECLARES_METHOD → cgf_components.temperature_gun_rtpc_component.TemperatureGunController.getMechanicState (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController — DECLARES_METHOD → cgf_components.temperature_gun_rtpc_component.TemperatureGunController.onCollectAmmoStates (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController — DECLARES_METHOD → cgf_components.temperature_gun_rtpc_component.TemperatureGunController.onDestroy (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController — DECLARES_METHOD → cgf_components.temperature_gun_rtpc_component.TemperatureGunController.set_stateStatus (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController — DECLARES_PROPERTY → cgf_components.temperature_gun_rtpc_component.TemperatureGunController.statesEvents (Runtime property descriptor)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController — DECLARES_PROPERTY → cgf_components.temperature_gun_rtpc_component.TemperatureGunController.vehicleMechanicKey (Runtime property descriptor)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController — INHERITS → vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem — DECLARES_METHOD → cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__getTemperatureGunProgress (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem — DECLARES_METHOD → cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__resolveController (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem — DECLARES_METHOD → cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem._TemperatureGunMechanicSystem__setGunTemperature (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem — DECLARES_METHOD → cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem.commonUpdate (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem — DECLARES_METHOD → cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem.periodUpdate (Runtime class dictionary)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunMechanicSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.temperature_gun_rtpc_component.TemperatureGunRTPCComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.temperature_gun_rtpc_component — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.temperature_gun_rtpc_component — IMPORTS → SoundGroups (Runtime module namespace reference)
- cgf_components.temperature_gun_rtpc_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:51Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 31 relationships.

# cgf_components.rechargeable_nitro_components runtime API

- Module: cgf_components.rechargeable_nitro_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:46Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### cgf_components.rechargeable_nitro_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "IS_CLIENT", 
    "RechargeableNitroController", 
    "RechargeableNitroMechanicSystem", 
    "RechargeableNitroRTPCComponent", 
    "SoundGroups", 
    "absolute_import", 
    "registerComponent"
  ]
}

### cgf_components.rechargeable_nitro_components.ComponentProperty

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

### cgf_components.rechargeable_nitro_components.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rechargeable_nitro_components.ComponentProperty", 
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

### cgf_components.rechargeable_nitro_components.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rechargeable_nitro_components.ComponentProperty"
}

### cgf_components.rechargeable_nitro_components.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rechargeable_nitro_components.ComponentProperty"
}

### cgf_components.rechargeable_nitro_components.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.rechargeable_nitro_components.ComponentProperty"
}

### cgf_components.rechargeable_nitro_components.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.rechargeable_nitro_components.ComponentProperty"
}

### cgf_components.rechargeable_nitro_components.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "alternateOnState", 
    "commandsEvents", 
    "getMechanicState", 
    "onDestroy", 
    "set_stateStatus", 
    "statesEvents", 
    "tryActivate", 
    "tryDeactivate", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rechargeable_nitro_components.RechargeableNitroController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/RechargeableNitroController.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rechargeable_nitro_components.RechargeableNitroController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/RechargeableNitroController.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rechargeable_nitro_components.RechargeableNitroController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/RechargeableNitroController.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroController.alternateOnState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rechargeable_nitro_components.RechargeableNitroController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/RechargeableNitroController.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroController.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rechargeable_nitro_components.RechargeableNitroController"
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rechargeable_nitro_components.RechargeableNitroController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/RechargeableNitroController.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rechargeable_nitro_components.RechargeableNitroController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/RechargeableNitroController.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroController.set_stateStatus

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rechargeable_nitro_components.RechargeableNitroController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/RechargeableNitroController.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rechargeable_nitro_components.RechargeableNitroController"
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroController.tryActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rechargeable_nitro_components.RechargeableNitroController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/RechargeableNitroController.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroController.tryDeactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rechargeable_nitro_components.RechargeableNitroController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/RechargeableNitroController.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rechargeable_nitro_components.RechargeableNitroController"
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroMechanicSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "NitroActivated", 
    "NitroControllerAccess", 
    "NitroDeactivated", 
    "NitroIterate", 
    "Reactions", 
    "_RechargeableNitroMechanicSystem__getRechargeableNitroActiveProgress", 
    "_RechargeableNitroMechanicSystem__setRechargeableNitroRTPC", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroMechanicSystem._RechargeableNitroMechanicSystem__getRechargeableNitroActiveProgress

- Kind: method
- Signature: (self, rechargeableNitroControllerGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rechargeable_nitro_components.RechargeableNitroMechanicSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rechargeableNitroControllerGO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/rechargeable_nitro_components.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroMechanicSystem._RechargeableNitroMechanicSystem__setRechargeableNitroRTPC

- Kind: method
- Signature: (self, rechargeableNitroRTPCComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rechargeable_nitro_components.RechargeableNitroMechanicSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rechargeableNitroRTPCComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/rechargeable_nitro_components.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroMechanicSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rechargeable_nitro_components.RechargeableNitroMechanicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/rechargeable_nitro_components.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroMechanicSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rechargeable_nitro_components.RechargeableNitroMechanicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/rechargeable_nitro_components.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rechargeable_nitro_components.RechargeableNitroRTPCComponent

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

### cgf_components.rechargeable_nitro_components.registerComponent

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

- cgf_components.rechargeable_nitro_components.ComponentProperty — DECLARES_METHOD → cgf_components.rechargeable_nitro_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.rechargeable_nitro_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.rechargeable_nitro_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components.rechargeable_nitro_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.rechargeable_nitro_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.rechargeable_nitro_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.rechargeable_nitro_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components.rechargeable_nitro_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.rechargeable_nitro_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.rechargeable_nitro_components.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.rechargeable_nitro_components.RechargeableNitroController — DECLARES_METHOD → cgf_components.rechargeable_nitro_components.RechargeableNitroController._collectComponentParams (Runtime class dictionary)
- cgf_components.rechargeable_nitro_components.RechargeableNitroController — DECLARES_METHOD → cgf_components.rechargeable_nitro_components.RechargeableNitroController._onAppearanceReady (Runtime class dictionary)
- cgf_components.rechargeable_nitro_components.RechargeableNitroController — DECLARES_METHOD → cgf_components.rechargeable_nitro_components.RechargeableNitroController._onComponentAppearanceUpdate (Runtime class dictionary)
- cgf_components.rechargeable_nitro_components.RechargeableNitroController — DECLARES_METHOD → cgf_components.rechargeable_nitro_components.RechargeableNitroController.alternateOnState (Runtime class dictionary)
- cgf_components.rechargeable_nitro_components.RechargeableNitroController — DECLARES_METHOD → cgf_components.rechargeable_nitro_components.RechargeableNitroController.getMechanicState (Runtime class dictionary)
- cgf_components.rechargeable_nitro_components.RechargeableNitroController — DECLARES_METHOD → cgf_components.rechargeable_nitro_components.RechargeableNitroController.onDestroy (Runtime class dictionary)
- cgf_components.rechargeable_nitro_components.RechargeableNitroController — DECLARES_METHOD → cgf_components.rechargeable_nitro_components.RechargeableNitroController.set_stateStatus (Runtime class dictionary)
- cgf_components.rechargeable_nitro_components.RechargeableNitroController — DECLARES_METHOD → cgf_components.rechargeable_nitro_components.RechargeableNitroController.tryActivate (Runtime class dictionary)
- cgf_components.rechargeable_nitro_components.RechargeableNitroController — DECLARES_METHOD → cgf_components.rechargeable_nitro_components.RechargeableNitroController.tryDeactivate (Runtime class dictionary)
- cgf_components.rechargeable_nitro_components.RechargeableNitroController — DECLARES_PROPERTY → cgf_components.rechargeable_nitro_components.RechargeableNitroController.commandsEvents (Runtime property descriptor)
- cgf_components.rechargeable_nitro_components.RechargeableNitroController — DECLARES_PROPERTY → cgf_components.rechargeable_nitro_components.RechargeableNitroController.statesEvents (Runtime property descriptor)
- cgf_components.rechargeable_nitro_components.RechargeableNitroController — DECLARES_PROPERTY → cgf_components.rechargeable_nitro_components.RechargeableNitroController.vehicleMechanicKey (Runtime property descriptor)
- cgf_components.rechargeable_nitro_components.RechargeableNitroController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- cgf_components.rechargeable_nitro_components.RechargeableNitroController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- cgf_components.rechargeable_nitro_components.RechargeableNitroController — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- cgf_components.rechargeable_nitro_components.RechargeableNitroController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- cgf_components.rechargeable_nitro_components.RechargeableNitroMechanicSystem — DECLARES_METHOD → cgf_components.rechargeable_nitro_components.RechargeableNitroMechanicSystem._RechargeableNitroMechanicSystem__getRechargeableNitroActiveProgress (Runtime class dictionary)
- cgf_components.rechargeable_nitro_components.RechargeableNitroMechanicSystem — DECLARES_METHOD → cgf_components.rechargeable_nitro_components.RechargeableNitroMechanicSystem._RechargeableNitroMechanicSystem__setRechargeableNitroRTPC (Runtime class dictionary)
- cgf_components.rechargeable_nitro_components.RechargeableNitroMechanicSystem — DECLARES_METHOD → cgf_components.rechargeable_nitro_components.RechargeableNitroMechanicSystem.commonUpdate (Runtime class dictionary)
- cgf_components.rechargeable_nitro_components.RechargeableNitroMechanicSystem — DECLARES_METHOD → cgf_components.rechargeable_nitro_components.RechargeableNitroMechanicSystem.periodUpdate (Runtime class dictionary)
- cgf_components.rechargeable_nitro_components.RechargeableNitroMechanicSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.rechargeable_nitro_components.RechargeableNitroRTPCComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.rechargeable_nitro_components — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.rechargeable_nitro_components — IMPORTS → SoundGroups (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:46Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 30 relationships.

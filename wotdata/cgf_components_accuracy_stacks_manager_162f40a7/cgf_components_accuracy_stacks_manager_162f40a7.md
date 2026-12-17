# cgf_components.accuracy_stacks_manager runtime API

- Module: cgf_components.accuracy_stacks_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:22Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### cgf_components.accuracy_stacks_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AccuracyStacksController", 
    "AccuracyStacksMechanicSystem", 
    "AccuracyStacksRTPCComponent", 
    "CGF", 
    "SoundGroups", 
    "absolute_import", 
    "division"
  ]
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "getComponentParams", 
    "getMechanicState", 
    "onDestroy", 
    "set_abilityState", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AccuracyStacksController.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AccuracyStacksController.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AccuracyStacksController.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksController.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AccuracyStacksController.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AccuracyStacksController.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AccuracyStacksController.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksController.set_abilityState

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/AccuracyStacksController.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksController"
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksController"
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AccuracyActivated", 
    "AccuracyControllerAccess", 
    "AccuracyDeactivated", 
    "AccuracyIterate", 
    "Reactions", 
    "_AccuracyStacksMechanicSystem__getAccuracyStacksProgress", 
    "_AccuracyStacksMechanicSystem__setAccuracyStacksRTPC", 
    "commonUpdate", 
    "onAccuracyStacksRTPCAdded", 
    "onAccuracyStacksRTPCProcess", 
    "onAccuracyStacksRTPCRemoved", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem._AccuracyStacksMechanicSystem__getAccuracyStacksProgress

- Kind: method
- Signature: (cls, controllerGO, accuracyStacksController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "controllerGO", 
      "accuracyStacksController"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/accuracy_stacks_manager.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem._AccuracyStacksMechanicSystem__setAccuracyStacksRTPC

- Kind: method
- Signature: (cls, accuracyStacksComponent, accuracyStacksController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "accuracyStacksComponent", 
      "accuracyStacksController"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/accuracy_stacks_manager.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/accuracy_stacks_manager.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCAdded

- Kind: method
- Signature: (self, gameObject, accuracyStacksComponent, accuracyControllerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameObject", 
      "accuracyStacksComponent", 
      "accuracyControllerAccess"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/accuracy_stacks_manager.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCProcess

- Kind: method
- Signature: (self, accuracyStacksComponent, accuracyControllerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accuracyStacksComponent", 
      "accuracyControllerAccess"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/accuracy_stacks_manager.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCRemoved

- Kind: method
- Signature: (self, accuracyStacksComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accuracyStacksComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/accuracy_stacks_manager.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/accuracy_stacks_manager.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.accuracy_stacks_manager.AccuracyStacksRTPCComponent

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_components.accuracy_stacks_manager.AccuracyStacksController — DECLARES_METHOD → cgf_components.accuracy_stacks_manager.AccuracyStacksController._collectComponentParams (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController — DECLARES_METHOD → cgf_components.accuracy_stacks_manager.AccuracyStacksController._onAppearanceReady (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController — DECLARES_METHOD → cgf_components.accuracy_stacks_manager.AccuracyStacksController._onComponentAppearanceUpdate (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController — DECLARES_METHOD → cgf_components.accuracy_stacks_manager.AccuracyStacksController.getComponentParams (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController — DECLARES_METHOD → cgf_components.accuracy_stacks_manager.AccuracyStacksController.getMechanicState (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController — DECLARES_METHOD → cgf_components.accuracy_stacks_manager.AccuracyStacksController.onDestroy (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController — DECLARES_METHOD → cgf_components.accuracy_stacks_manager.AccuracyStacksController.set_abilityState (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController — DECLARES_PROPERTY → cgf_components.accuracy_stacks_manager.AccuracyStacksController.statesEvents (Runtime property descriptor)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController — DECLARES_PROPERTY → cgf_components.accuracy_stacks_manager.AccuracyStacksController.vehicleMechanicKey (Runtime property descriptor)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- cgf_components.accuracy_stacks_manager.AccuracyStacksController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem — DECLARES_METHOD → cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem._AccuracyStacksMechanicSystem__getAccuracyStacksProgress (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem — DECLARES_METHOD → cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem._AccuracyStacksMechanicSystem__setAccuracyStacksRTPC (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem — DECLARES_METHOD → cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.commonUpdate (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem — DECLARES_METHOD → cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCAdded (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem — DECLARES_METHOD → cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCProcess (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem — DECLARES_METHOD → cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.onAccuracyStacksRTPCRemoved (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem — DECLARES_METHOD → cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem.periodUpdate (Runtime class dictionary)
- cgf_components.accuracy_stacks_manager.AccuracyStacksMechanicSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.accuracy_stacks_manager.AccuracyStacksRTPCComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.accuracy_stacks_manager — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.accuracy_stacks_manager — IMPORTS → SoundGroups (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:22Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 23 relationships.

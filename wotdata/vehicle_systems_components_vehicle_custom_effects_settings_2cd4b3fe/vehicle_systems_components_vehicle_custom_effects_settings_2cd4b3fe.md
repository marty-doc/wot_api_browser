# vehicle_systems.components.vehicle_custom_effects_settings runtime API

- Module: vehicle_systems.components.vehicle_custom_effects_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:20Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### vehicle_systems.components.vehicle_custom_effects_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "CustomEffectManager", 
    "IS_CGF_DUMP", 
    "VehicleCustomEffectsSettings", 
    "VehicleCustomEffectsSystem", 
    "Vehicular", 
    "absolute_import", 
    "registerComponent"
  ]
}

### vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty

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

### vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty", 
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

### vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty"
}

### vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty"
}

### vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty"
}

### vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty"
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_CustomEffectManager__correctWaterNodes", 
    "_CustomEffectManager__createChassisCenterNodes", 
    "_CustomEffectManager__getScrollParams", 
    "_DRAW_ORDER_IDX", 
    "_LEFT_TRACK", 
    "_RIGHT_TRACK", 
    "activate", 
    "deactivate", 
    "destroy", 
    "disableDefaultSelectors", 
    "disableSelectors", 
    "domain", 
    "enable", 
    "enableSelectors", 
    "getParameter", 
    "onGearUp", 
    "remapNode", 
    "scheduleResetForEffect", 
    "setVehicle", 
    "setWheelsData", 
    "update", 
    "userVisible", 
    "variables", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager._CustomEffectManager__correctWaterNodes

- Kind: method
- Signature: (self, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waterSensor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager._CustomEffectManager__createChassisCenterNodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager._CustomEffectManager__getScrollParams

- Kind: method
- Signature: (trackScrolldelta, hasContact, matKindsUnderTrack, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "trackScrolldelta", 
      "hasContact", 
      "matKindsUnderTrack", 
      "direction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.disableDefaultSelectors

- Kind: method
- Signature: (self, disableChassis, disableHull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "disableChassis", 
      "disableHull"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.disableSelectors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enable", 
      "settingsFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.enableSelectors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.getParameter

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.onGearUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.remapNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fromNode", 
      "toNode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.scheduleResetForEffect

- Kind: method
- Signature: (self, varName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "varName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.setWheelsData

- Kind: method
- Signature: (self, typeDescriptor, wheelsAnimator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeDescriptor", 
      "wheelsAnimator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.update

- Kind: method
- Signature: (self, wheelsAnimator, engineState, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "wheelsAnimator", 
      "engineState", 
      "waterSensor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.variables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager"
}

### vehicle_systems.components.vehicle_custom_effects_settings.IS_CGF_DUMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_systems.components.vehicle_custom_effects_settings.VehicleCustomEffectsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "additionalEngineSoundNPC", 
    "additionalEngineSoundPC", 
    "category", 
    "disableDefaultChassis", 
    "disableDefaultHull", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.vehicle_custom_effects_settings.VehicleCustomEffectsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AuditionAccess", 
    "CustomEffectManagerAccess", 
    "Reactions", 
    "VehicleCustomEffectsSettings", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.vehicle_custom_effects_settings.VehicleCustomEffectsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_custom_effects_settings.VehicleCustomEffectsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_custom_effects_settings.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.vehicle_custom_effects_settings.registerComponent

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

- vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty.applyIndex (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty — DECLARES_PROPERTY → vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty.index (Runtime property descriptor)
- vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty — DECLARES_PROPERTY → vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty.metadata (Runtime property descriptor)
- vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty — DECLARES_PROPERTY → vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty.name (Runtime property descriptor)
- vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty — DECLARES_PROPERTY → vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty.ownerName (Runtime property descriptor)
- vehicle_systems.components.vehicle_custom_effects_settings.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager._CustomEffectManager__correctWaterNodes (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager._CustomEffectManager__createChassisCenterNodes (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager._CustomEffectManager__getScrollParams (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.activate (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.deactivate (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.destroy (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.disableDefaultSelectors (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.disableSelectors (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.enable (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.enableSelectors (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.getParameter (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.onGearUp (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.remapNode (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.scheduleResetForEffect (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.setVehicle (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.setWheelsData (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — DECLARES_PROPERTY → vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager.variables (Runtime property descriptor)
- vehicle_systems.components.vehicle_custom_effects_settings.CustomEffectManager — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_custom_effects_settings.VehicleCustomEffectsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_custom_effects_settings.VehicleCustomEffectsSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_custom_effects_settings.VehicleCustomEffectsSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_custom_effects_settings.VehicleCustomEffectsSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_custom_effects_settings — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.components.vehicle_custom_effects_settings — IMPORTS → Vehicular (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:20Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 30 relationships.

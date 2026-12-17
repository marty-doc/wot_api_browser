# grinch.cgf.sound_components runtime API

- Module: grinch.cgf.sound_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:00Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### grinch.cgf.sound_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "ConditionalSound2D", 
    "ConditionalSound3D", 
    "SoundGroups", 
    "SoundNotification", 
    "TankSoundObjectsIndexes", 
    "VehicleSound", 
    "VehicleSoundComponent", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "registerComponent"
  ]
}

### grinch.cgf.sound_components.ComponentProperty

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

### grinch.cgf.sound_components.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components.ComponentProperty", 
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

### grinch.cgf.sound_components.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_components.ComponentProperty"
}

### grinch.cgf.sound_components.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.sound_components.ComponentProperty"
}

### grinch.cgf.sound_components.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.sound_components.ComponentProperty"
}

### grinch.cgf.sound_components.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.sound_components.ComponentProperty"
}

### grinch.cgf.sound_components.ConditionalSound2D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "conditions", 
    "editorTitle", 
    "onEnterSound", 
    "onExitSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.sound_components.ConditionalSound3D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "conditions", 
    "editorTitle", 
    "onEnterSound", 
    "onExitSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.sound_components.SoundNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "conditions", 
    "editorTitle", 
    "isUnique", 
    "onEnterNotification", 
    "onExitNotification", 
    "onlyForPlayerVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.sound_components.TankSoundObjectsIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CHASSIS", 
    "COUNT", 
    "ENGINE", 
    "GUN", 
    "HIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.sound_components.VehicleSound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SOUND_OBJ_NAMES_TO_INDEXES", 
    "editorTitle", 
    "getSoundObjectIndex", 
    "onEnterSoundNPC", 
    "onExitSoundNPC", 
    "soundObjectName"
  ], 
  "bases": [
    "grinch.cgf.sound_components.ConditionalSound3D"
  ]
}

### grinch.cgf.sound_components.VehicleSound.getSoundObjectIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components.VehicleSound", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components.VehicleSoundComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleSoundComponent__createSoundObject", 
    "_VehicleSoundComponent__destroySound", 
    "_VehicleSoundComponent__getSoundObjectName", 
    "deactivate", 
    "destroy", 
    "play", 
    "setRTPC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.sound_components.VehicleSoundComponent._VehicleSoundComponent__createSoundObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components.VehicleSoundComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components.VehicleSoundComponent._VehicleSoundComponent__destroySound

- Kind: method
- Signature: (self, soundObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components.VehicleSoundComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundObj"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components.VehicleSoundComponent._VehicleSoundComponent__getSoundObjectName

- Kind: method
- Signature: (self, isPlayerVehicle, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components.VehicleSoundComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "id"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components.VehicleSoundComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components.VehicleSoundComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components.VehicleSoundComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components.VehicleSoundComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components.VehicleSoundComponent.play

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components.VehicleSoundComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components.VehicleSoundComponent.setRTPC

- Kind: method
- Signature: (self, nameRTPC, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components.VehicleSoundComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nameRTPC", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### grinch.cgf.sound_components.registerComponent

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

- grinch.cgf.sound_components.ComponentProperty — DECLARES_METHOD → grinch.cgf.sound_components.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch.cgf.sound_components.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.sound_components.ComponentProperty.index (Runtime property descriptor)
- grinch.cgf.sound_components.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.sound_components.ComponentProperty.metadata (Runtime property descriptor)
- grinch.cgf.sound_components.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.sound_components.ComponentProperty.name (Runtime property descriptor)
- grinch.cgf.sound_components.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.sound_components.ComponentProperty.ownerName (Runtime property descriptor)
- grinch.cgf.sound_components.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.sound_components.ConditionalSound2D — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.sound_components.ConditionalSound3D — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.sound_components.SoundNotification — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.sound_components.TankSoundObjectsIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.sound_components.VehicleSoundComponent — DECLARES_METHOD → grinch.cgf.sound_components.VehicleSoundComponent._VehicleSoundComponent__createSoundObject (Runtime class dictionary)
- grinch.cgf.sound_components.VehicleSoundComponent — DECLARES_METHOD → grinch.cgf.sound_components.VehicleSoundComponent._VehicleSoundComponent__destroySound (Runtime class dictionary)
- grinch.cgf.sound_components.VehicleSoundComponent — DECLARES_METHOD → grinch.cgf.sound_components.VehicleSoundComponent._VehicleSoundComponent__getSoundObjectName (Runtime class dictionary)
- grinch.cgf.sound_components.VehicleSoundComponent — DECLARES_METHOD → grinch.cgf.sound_components.VehicleSoundComponent.deactivate (Runtime class dictionary)
- grinch.cgf.sound_components.VehicleSoundComponent — DECLARES_METHOD → grinch.cgf.sound_components.VehicleSoundComponent.destroy (Runtime class dictionary)
- grinch.cgf.sound_components.VehicleSoundComponent — DECLARES_METHOD → grinch.cgf.sound_components.VehicleSoundComponent.play (Runtime class dictionary)
- grinch.cgf.sound_components.VehicleSoundComponent — DECLARES_METHOD → grinch.cgf.sound_components.VehicleSoundComponent.setRTPC (Runtime class dictionary)
- grinch.cgf.sound_components.VehicleSoundComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.sound_components.VehicleSound — DECLARES_METHOD → grinch.cgf.sound_components.VehicleSound.getSoundObjectIndex (Runtime class dictionary)
- grinch.cgf.sound_components.VehicleSound — INHERITS → grinch.cgf.sound_components.ConditionalSound3D (Runtime class __bases__)
- grinch.cgf.sound_components — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.cgf.sound_components — IMPORTS → CGF (Runtime module namespace reference)
- grinch.cgf.sound_components — IMPORTS → SoundGroups (Runtime module namespace reference)
- grinch.cgf.sound_components — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:00Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 24 relationships.

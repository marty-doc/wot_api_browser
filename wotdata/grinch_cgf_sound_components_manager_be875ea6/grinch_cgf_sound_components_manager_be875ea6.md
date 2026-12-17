# grinch.cgf.sound_components_manager runtime API

- Module: grinch.cgf.sound_components_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:00Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### grinch.cgf.sound_components_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ConditionalSound2D", 
    "ConditionalSound3D", 
    "SoundComponentSystem", 
    "SoundNotification", 
    "VehicleSound", 
    "_logger", 
    "absolute_import", 
    "isPlayerAvatar", 
    "logging", 
    "sound_helpers"
  ]
}

### grinch.cgf.sound_components_manager.ConditionalSound2D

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

### grinch.cgf.sound_components_manager.ConditionalSound3D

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

### grinch.cgf.sound_components_manager.SoundComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "NotificationCreated", 
    "NotificationRemoved", 
    "Reactions", 
    "Sound2DCreated", 
    "Sound2DRemoved", 
    "Sound3DCreated", 
    "Sound3DRemoved", 
    "VehicleSoundCreated", 
    "VehicleSoundRemoved", 
    "_SoundComponentSystem__TIME_BEETWEN_UNIQUE_EVENT", 
    "_SoundComponentSystem__checkAvatarCondition", 
    "_SoundComponentSystem__checkConditions", 
    "_SoundComponentSystem__onEnterVehicleSound", 
    "_SoundComponentSystem__onExitVehicleSound", 
    "_SoundComponentSystem__onVehicleEnterWorld", 
    "_SoundComponentSystem__play2d", 
    "_SoundComponentSystem__play3d", 
    "_SoundComponentSystem__playNotification", 
    "_SoundComponentSystem__playVehiclePart", 
    "_SoundComponentSystem__playVehicleRoot", 
    "_SoundComponentSystem__registerPendingVehicle", 
    "onMappingUnloaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__checkAvatarCondition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components_manager.SoundComponentSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "condition", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components_manager.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__checkConditions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components_manager.SoundComponentSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "conditionsStr", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components_manager.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__onEnterVehicleSound

- Kind: method
- Signature: (self, sound, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components_manager.SoundComponentSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sound", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components_manager.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__onExitVehicleSound

- Kind: method
- Signature: (self, sound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components_manager.SoundComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components_manager.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__onVehicleEnterWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components_manager.SoundComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components_manager.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__play2d

- Kind: method
- Signature: (self, soundName, conditionsStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components_manager.SoundComponentSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "soundName", 
      "conditionsStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components_manager.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__play3d

- Kind: method
- Signature: (self, soundName, go, conditionsStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components_manager.SoundComponentSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "soundName", 
      "go", 
      "conditionsStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components_manager.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__playNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components_manager.SoundComponentSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "notificationName", 
      "conditionsStr", 
      "isUnique"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components_manager.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__playVehiclePart

- Kind: method
- Signature: (self, vehicle, soundName, partIndex, conditionsStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components_manager.SoundComponentSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicle", 
      "soundName", 
      "partIndex", 
      "conditionsStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components_manager.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__playVehicleRoot

- Kind: method
- Signature: (self, vehicle, soundName, conditionsStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components_manager.SoundComponentSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "soundName", 
      "conditionsStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components_manager.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__registerPendingVehicle

- Kind: method
- Signature: (self, vehicleID, cb, arguments)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components_manager.SoundComponentSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "cb", 
      "arguments"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components_manager.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components_manager.SoundComponentSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components_manager.SoundComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components_manager.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components_manager.SoundComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components_manager.SoundComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/sound_components_manager.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.sound_components_manager.SoundNotification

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

### grinch.cgf.sound_components_manager.VehicleSound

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

### grinch.cgf.sound_components_manager.VehicleSound.getSoundObjectIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.sound_components_manager.VehicleSound", 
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

### grinch.cgf.sound_components_manager._logger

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

### grinch.cgf.sound_components_manager.isPlayerAvatar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 41, 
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

- grinch.cgf.sound_components_manager.ConditionalSound2D — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.sound_components_manager.ConditionalSound3D — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.sound_components_manager.SoundComponentSystem — DECLARES_METHOD → grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__checkAvatarCondition (Runtime class dictionary)
- grinch.cgf.sound_components_manager.SoundComponentSystem — DECLARES_METHOD → grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__checkConditions (Runtime class dictionary)
- grinch.cgf.sound_components_manager.SoundComponentSystem — DECLARES_METHOD → grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__onEnterVehicleSound (Runtime class dictionary)
- grinch.cgf.sound_components_manager.SoundComponentSystem — DECLARES_METHOD → grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__onExitVehicleSound (Runtime class dictionary)
- grinch.cgf.sound_components_manager.SoundComponentSystem — DECLARES_METHOD → grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__onVehicleEnterWorld (Runtime class dictionary)
- grinch.cgf.sound_components_manager.SoundComponentSystem — DECLARES_METHOD → grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__play2d (Runtime class dictionary)
- grinch.cgf.sound_components_manager.SoundComponentSystem — DECLARES_METHOD → grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__play3d (Runtime class dictionary)
- grinch.cgf.sound_components_manager.SoundComponentSystem — DECLARES_METHOD → grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__playNotification (Runtime class dictionary)
- grinch.cgf.sound_components_manager.SoundComponentSystem — DECLARES_METHOD → grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__playVehiclePart (Runtime class dictionary)
- grinch.cgf.sound_components_manager.SoundComponentSystem — DECLARES_METHOD → grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__playVehicleRoot (Runtime class dictionary)
- grinch.cgf.sound_components_manager.SoundComponentSystem — DECLARES_METHOD → grinch.cgf.sound_components_manager.SoundComponentSystem._SoundComponentSystem__registerPendingVehicle (Runtime class dictionary)
- grinch.cgf.sound_components_manager.SoundComponentSystem — DECLARES_METHOD → grinch.cgf.sound_components_manager.SoundComponentSystem.onMappingUnloaded (Runtime class dictionary)
- grinch.cgf.sound_components_manager.SoundComponentSystem — DECLARES_METHOD → grinch.cgf.sound_components_manager.SoundComponentSystem.update (Runtime class dictionary)
- grinch.cgf.sound_components_manager.SoundComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.sound_components_manager.SoundNotification — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.sound_components_manager.VehicleSound — DECLARES_METHOD → grinch.cgf.sound_components_manager.VehicleSound.getSoundObjectIndex (Runtime class dictionary)
- grinch.cgf.sound_components_manager.VehicleSound — INHERITS → grinch.cgf.sound_components.ConditionalSound3D (Runtime class __bases__)
- grinch.cgf.sound_components_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.cgf.sound_components_manager — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.cgf.sound_components_manager — IMPORTS → CGF (Runtime module namespace reference)
- grinch.cgf.sound_components_manager — IMPORTS → grinch.cgf.sound_helpers (Runtime module namespace reference)
- grinch.cgf.sound_components_manager — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:00Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 24 relationships.

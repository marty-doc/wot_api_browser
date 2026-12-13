# vehicle_systems.sound_objects runtime API

- Module: vehicle_systems.sound_objects
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:28Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### vehicle_systems.sound_objects

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "IS_EDITOR", 
    "SOUND_OBJECT_STUB", 
    "SoundObjectStub", 
    "TankSoundObjectsIndexes", 
    "absolute_import", 
    "getGunSoundObject", 
    "getGunSoundObjectDistance"
  ]
}

### vehicle_systems.sound_objects.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_systems.sound_objects.SOUND_OBJECT_STUB

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "vehicle_systems.sound_objects.SoundObjectStub"
}

### vehicle_systems.sound_objects.SoundObjectStub

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "play", 
    "setRTPC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.sound_objects.SoundObjectStub.play

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.sound_objects.SoundObjectStub"
}

### vehicle_systems.sound_objects.SoundObjectStub.setRTPC

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.sound_objects.SoundObjectStub"
}

### vehicle_systems.sound_objects.TankSoundObjectsIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### vehicle_systems.sound_objects.getGunSoundObject

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.sound_objects.getGunSoundObjectDistance

- Kind: function
- Signature: (vehicle)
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

- vehicle_systems.sound_objects.SoundObjectStub — DECLARES_METHOD → vehicle_systems.sound_objects.SoundObjectStub.play (Runtime class dictionary)
- vehicle_systems.sound_objects.SoundObjectStub — DECLARES_METHOD → vehicle_systems.sound_objects.SoundObjectStub.setRTPC (Runtime class dictionary)
- vehicle_systems.sound_objects.SoundObjectStub — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.sound_objects.TankSoundObjectsIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.sound_objects — EXPOSES_RUNTIME_INSTANCE → vehicle_systems.sound_objects.SoundObjectStub (Instance found in module global namespace)
- vehicle_systems.sound_objects — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:28Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 6 relationships.

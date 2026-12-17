# Sound runtime API

- Module: Sound
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:41Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### Sound

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "Audition2D", 
    "DISTANCE_TO_CANNON", 
    "REMAINING_AMMO_CLIP_PERCENT", 
    "RTPCComponent", 
    "RTPCSourceType", 
    "Sound2DComponent", 
    "Sound3DComponent", 
    "SoundObject3DComponent", 
    "SoundZoneComponent", 
    "VALUE", 
    "getRecommendedPreset", 
    "getSpatialAudioPreset", 
    "reloadSoundEngine", 
    "setSpatialAudioEnabled", 
    "setSpatialAudioPreset"
  ]
}

### Sound.Audition2D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isPlayer"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Sound.Audition2D.isPlayer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Sound.Audition2D"
}

### Sound.RTPCComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getRTPCs", 
    "setRTPC", 
    "setRTPCsBySourceType", 
    "trySetRTPC"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Sound.RTPCComponent.getRTPCs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getRTPCs(self: Sound.RTPCComponent) -> Dict[unicode, BW::RTPCComponent::RTPC]


Attributes JSON:
{
  "owner_class": "Sound.RTPCComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getRTPCs(self: Sound.RTPCComponent) -> Dict[unicode, BW::RTPCComponent::RTPC]\n", 
    "kind": "native_callable"
  }
}

### Sound.RTPCComponent.setRTPC

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRTPC(self: Sound.RTPCComponent, arg0: unicode, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "Sound.RTPCComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRTPC(self: Sound.RTPCComponent, arg0: unicode, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Sound.RTPCComponent.setRTPCsBySourceType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRTPCsBySourceType(self: Sound.RTPCComponent, arg0: BW::RTPCComponent::RTPCSourceType, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "Sound.RTPCComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRTPCsBySourceType(self: Sound.RTPCComponent, arg0: BW::RTPCComponent::RTPCSourceType, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Sound.RTPCComponent.trySetRTPC

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

trySetRTPC(self: Sound.RTPCComponent, arg0: unicode, arg1: float) -> bool


Attributes JSON:
{
  "owner_class": "Sound.RTPCComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "trySetRTPC(self: Sound.RTPCComponent, arg0: unicode, arg1: float) -> bool\n", 
    "kind": "native_callable"
  }
}

### Sound.RTPCSourceType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  DISTANCE_TO_CANNON

  VALUE

  REMAINING_AMMO_CLIP_PERCENT

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DISTANCE_TO_CANNON", 
    "REMAINING_AMMO_CLIP_PERCENT", 
    "VALUE", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Sound.RTPCSourceType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Sound.RTPCSourceType"
}

### Sound.Sound2DComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getEventName", 
    "isAutoStart", 
    "play"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Sound.Sound2DComponent.getEventName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getEventName(self: Sound.Sound2DComponent) -> unicode


Attributes JSON:
{
  "owner_class": "Sound.Sound2DComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getEventName(self: Sound.Sound2DComponent) -> unicode\n", 
    "kind": "native_callable"
  }
}

### Sound.Sound2DComponent.isAutoStart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isAutoStart(self: Sound.Sound2DComponent) -> bool


Attributes JSON:
{
  "owner_class": "Sound.Sound2DComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isAutoStart(self: Sound.Sound2DComponent) -> bool\n", 
    "kind": "native_callable"
  }
}

### Sound.Sound2DComponent.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

play(self: Sound.Sound2DComponent) -> None


Attributes JSON:
{
  "owner_class": "Sound.Sound2DComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "play(self: Sound.Sound2DComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### Sound.Sound3DComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isPlaying", 
    "objectName", 
    "play", 
    "stop"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Sound.Sound3DComponent.isPlaying

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isPlaying(self: Sound.Sound3DComponent) -> bool


Attributes JSON:
{
  "owner_class": "Sound.Sound3DComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isPlaying(self: Sound.Sound3DComponent) -> bool\n", 
    "kind": "native_callable"
  }
}

### Sound.Sound3DComponent.objectName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Sound.Sound3DComponent"
}

### Sound.Sound3DComponent.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

play(self: Sound.Sound3DComponent) -> None


Attributes JSON:
{
  "owner_class": "Sound.Sound3DComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "play(self: Sound.Sound3DComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### Sound.Sound3DComponent.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: Sound.Sound3DComponent) -> None


Attributes JSON:
{
  "owner_class": "Sound.Sound3DComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: Sound.Sound3DComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### Sound.SoundObject3DComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "play", 
    "setRTPC", 
    "stop"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Sound.SoundObject3DComponent.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

play(self: Sound.SoundObject3DComponent, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "Sound.SoundObject3DComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "play(self: Sound.SoundObject3DComponent, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### Sound.SoundObject3DComponent.setRTPC

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRTPC(self: Sound.SoundObject3DComponent, arg0: unicode, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "Sound.SoundObject3DComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRTPC(self: Sound.SoundObject3DComponent, arg0: unicode, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Sound.SoundObject3DComponent.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: Sound.SoundObject3DComponent) -> None


Attributes JSON:
{
  "owner_class": "Sound.SoundObject3DComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: Sound.SoundObject3DComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### Sound.SoundZoneComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Sound.getRecommendedPreset

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getRecommendedPreset() -> unicode


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getRecommendedPreset() -> unicode\n", 
    "kind": "native_callable"
  }
}

### Sound.getSpatialAudioPreset

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getSpatialAudioPreset() -> unicode


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getSpatialAudioPreset() -> unicode\n", 
    "kind": "native_callable"
  }
}

### Sound.reloadSoundEngine

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

reloadSoundEngine() -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "reloadSoundEngine() -> None\n", 
    "kind": "native_callable"
  }
}

### Sound.setSpatialAudioEnabled

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setSpatialAudioEnabled(arg0: bool) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setSpatialAudioEnabled(arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### Sound.setSpatialAudioPreset

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setSpatialAudioPreset(arg0: unicode) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setSpatialAudioPreset(arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Sound.Audition2D — DECLARES_PROPERTY → Sound.Audition2D.isPlayer (Runtime property descriptor)
- Sound.Audition2D — INHERITS → CGF.IComponent (Runtime class __bases__)
- Sound.RTPCComponent — DECLARES_METHOD → Sound.RTPCComponent.getRTPCs (Runtime class dictionary)
- Sound.RTPCComponent — DECLARES_METHOD → Sound.RTPCComponent.setRTPC (Runtime class dictionary)
- Sound.RTPCComponent — DECLARES_METHOD → Sound.RTPCComponent.setRTPCsBySourceType (Runtime class dictionary)
- Sound.RTPCComponent — DECLARES_METHOD → Sound.RTPCComponent.trySetRTPC (Runtime class dictionary)
- Sound.RTPCComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Sound.RTPCSourceType — DECLARES_PROPERTY → Sound.RTPCSourceType.name (Runtime property descriptor)
- Sound.RTPCSourceType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Sound.Sound2DComponent — DECLARES_METHOD → Sound.Sound2DComponent.getEventName (Runtime class dictionary)
- Sound.Sound2DComponent — DECLARES_METHOD → Sound.Sound2DComponent.isAutoStart (Runtime class dictionary)
- Sound.Sound2DComponent — DECLARES_METHOD → Sound.Sound2DComponent.play (Runtime class dictionary)
- Sound.Sound2DComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Sound.Sound3DComponent — DECLARES_METHOD → Sound.Sound3DComponent.isPlaying (Runtime class dictionary)
- Sound.Sound3DComponent — DECLARES_METHOD → Sound.Sound3DComponent.play (Runtime class dictionary)
- Sound.Sound3DComponent — DECLARES_METHOD → Sound.Sound3DComponent.stop (Runtime class dictionary)
- Sound.Sound3DComponent — DECLARES_PROPERTY → Sound.Sound3DComponent.objectName (Runtime property descriptor)
- Sound.Sound3DComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Sound.SoundObject3DComponent — DECLARES_METHOD → Sound.SoundObject3DComponent.play (Runtime class dictionary)
- Sound.SoundObject3DComponent — DECLARES_METHOD → Sound.SoundObject3DComponent.setRTPC (Runtime class dictionary)
- Sound.SoundObject3DComponent — DECLARES_METHOD → Sound.SoundObject3DComponent.stop (Runtime class dictionary)
- Sound.SoundObject3DComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Sound.SoundZoneComponent — INHERITS → CGF.IComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:41Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 23 relationships.

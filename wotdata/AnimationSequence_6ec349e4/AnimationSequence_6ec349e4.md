# AnimationSequence runtime API

- Module: AnimationSequence
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:19Z
- Symbols: 115
- Resources: 0

## Runtime symbols

### AnimationSequence

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CompoundWrapperContainer", 
    "Loader", 
    "ModelAnimator", 
    "ModelWrapperContainer", 
    "PartWrapperContainer", 
    "PyDynamicModelObjectData", 
    "PyLightObjectData", 
    "PyModelWrapperContainer", 
    "PyObjectData", 
    "PyParticleObjectData", 
    "PySequence", 
    "PySequenceTransition", 
    "PySimpleAnimator", 
    "PySoundObjectData", 
    "PyStateMachine", 
    "SequenceBuilder", 
    "StateMachineBuilder", 
    "getEnableAnimationSequenceUpdate", 
    "setEnableAnimationSequenceUpdate"
  ]
}

### AnimationSequence.CompoundWrapperContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "AnimationSequence.PyModelWrapperContainer"
  ]
}

### AnimationSequence.Loader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "loadSync", 
    "spaceId"
  ], 
  "bases": [
    "BigWorld.CustomRefLoader"
  ]
}

### AnimationSequence.Loader.loadSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

loadSync(self: AnimationSequence.Loader) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "AnimationSequence.Loader", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "loadSync(self: AnimationSequence.Loader) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.Loader.spaceId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AnimationSequence.Loader"
}

### AnimationSequence.ModelAnimator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "bindTo", 
    "bindToWorld", 
    "halt", 
    "initialTransform", 
    "isBound", 
    "isPlaying", 
    "pause", 
    "reset", 
    "setEnabled", 
    "start", 
    "stop", 
    "subscribe", 
    "unbind", 
    "unpause", 
    "unsubscribe"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AnimationSequence.ModelAnimator.bindTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

bindTo(self: AnimationSequence.ModelAnimator, arg0: BW::AnimationSequence::PyModelWrapperContainer) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.ModelAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "bindTo(self: AnimationSequence.ModelAnimator, arg0: BW::AnimationSequence::PyModelWrapperContainer) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.ModelAnimator.bindToWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

bindToWorld(self: AnimationSequence.ModelAnimator, arg0: Matrix) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.ModelAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "bindToWorld(self: AnimationSequence.ModelAnimator, arg0: Matrix) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.ModelAnimator.halt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

halt(self: AnimationSequence.ModelAnimator) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.ModelAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "halt(self: AnimationSequence.ModelAnimator) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.ModelAnimator.initialTransform

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.ModelAnimator"
}

### AnimationSequence.ModelAnimator.isBound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isBound(self: AnimationSequence.ModelAnimator) -> bool


Attributes JSON:
{
  "owner_class": "AnimationSequence.ModelAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isBound(self: AnimationSequence.ModelAnimator) -> bool\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.ModelAnimator.isPlaying

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isPlaying(self: AnimationSequence.ModelAnimator) -> bool


Attributes JSON:
{
  "owner_class": "AnimationSequence.ModelAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isPlaying(self: AnimationSequence.ModelAnimator) -> bool\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.ModelAnimator.pause

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pause(self: AnimationSequence.ModelAnimator) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.ModelAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pause(self: AnimationSequence.ModelAnimator) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.ModelAnimator.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: AnimationSequence.ModelAnimator, time: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.ModelAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: AnimationSequence.ModelAnimator, time: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.ModelAnimator.setEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setEnabled(self: AnimationSequence.ModelAnimator, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.ModelAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setEnabled(self: AnimationSequence.ModelAnimator, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.ModelAnimator.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: AnimationSequence.ModelAnimator, time: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.ModelAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "start(self: AnimationSequence.ModelAnimator, time: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.ModelAnimator.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: AnimationSequence.ModelAnimator) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.ModelAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: AnimationSequence.ModelAnimator) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.ModelAnimator.subscribe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

subscribe(self: AnimationSequence.ModelAnimator, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.ModelAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "subscribe(self: AnimationSequence.ModelAnimator, arg0: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.ModelAnimator.unbind

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

unbind(self: AnimationSequence.ModelAnimator) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.ModelAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "unbind(self: AnimationSequence.ModelAnimator) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.ModelAnimator.unpause

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

unpause(self: AnimationSequence.ModelAnimator) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.ModelAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "unpause(self: AnimationSequence.ModelAnimator) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.ModelAnimator.unsubscribe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

unsubscribe(self: AnimationSequence.ModelAnimator, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.ModelAnimator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "unsubscribe(self: AnimationSequence.ModelAnimator, arg0: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.ModelWrapperContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "AnimationSequence.PyModelWrapperContainer"
  ]
}

### AnimationSequence.PartWrapperContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "AnimationSequence.PyModelWrapperContainer"
  ]
}

### AnimationSequence.PyDynamicModelObjectData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "animationTrack", 
    "attachTrack", 
    "positionTrack", 
    "resourcePath", 
    "rotationEulerTrack", 
    "rotationTrack", 
    "scaleTrack", 
    "sequenceTrack", 
    "visibilityTrack"
  ], 
  "bases": [
    "AnimationSequence.PyObjectData"
  ]
}

### AnimationSequence.PyDynamicModelObjectData.animationTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyDynamicModelObjectData"
}

### AnimationSequence.PyDynamicModelObjectData.attachTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyDynamicModelObjectData"
}

### AnimationSequence.PyDynamicModelObjectData.positionTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyDynamicModelObjectData"
}

### AnimationSequence.PyDynamicModelObjectData.resourcePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyDynamicModelObjectData"
}

### AnimationSequence.PyDynamicModelObjectData.rotationEulerTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyDynamicModelObjectData"
}

### AnimationSequence.PyDynamicModelObjectData.rotationTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyDynamicModelObjectData"
}

### AnimationSequence.PyDynamicModelObjectData.scaleTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyDynamicModelObjectData"
}

### AnimationSequence.PyDynamicModelObjectData.sequenceTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyDynamicModelObjectData"
}

### AnimationSequence.PyDynamicModelObjectData.visibilityTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyDynamicModelObjectData"
}

### AnimationSequence.PyLightObjectData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "attachTrack", 
    "castShadowTrack", 
    "coneAngleTrack", 
    "innerRadiusTrack", 
    "lightType", 
    "multiplierTrack", 
    "outerRadiusTrack", 
    "positionTrack", 
    "rotationEulerTrack", 
    "rotationTrack"
  ], 
  "bases": [
    "AnimationSequence.PyObjectData"
  ]
}

### AnimationSequence.PyLightObjectData.attachTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyLightObjectData"
}

### AnimationSequence.PyLightObjectData.castShadowTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyLightObjectData"
}

### AnimationSequence.PyLightObjectData.coneAngleTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyLightObjectData"
}

### AnimationSequence.PyLightObjectData.innerRadiusTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyLightObjectData"
}

### AnimationSequence.PyLightObjectData.lightType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyLightObjectData"
}

### AnimationSequence.PyLightObjectData.multiplierTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyLightObjectData"
}

### AnimationSequence.PyLightObjectData.outerRadiusTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyLightObjectData"
}

### AnimationSequence.PyLightObjectData.positionTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyLightObjectData"
}

### AnimationSequence.PyLightObjectData.rotationEulerTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyLightObjectData"
}

### AnimationSequence.PyLightObjectData.rotationTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyLightObjectData"
}

### AnimationSequence.PyModelWrapperContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    ""
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AnimationSequence.PyModelWrapperContainer.

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

(self: AnimationSequence.PyModelWrapperContainer) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.PyModelWrapperContainer", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "(self: AnimationSequence.PyModelWrapperContainer) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.PyObjectData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "name", 
    "persistent"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AnimationSequence.PyObjectData.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyObjectData"
}

### AnimationSequence.PyObjectData.persistent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyObjectData"
}

### AnimationSequence.PyParticleObjectData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "attachTrack", 
    "emissionSizeTrack", 
    "emmisionRateTrack", 
    "epicenterOffsetTrack", 
    "framesPerSecondTrack", 
    "gravityTrack", 
    "opacityTrack", 
    "particleSizeTrack", 
    "positionTrack", 
    "resourcePath", 
    "rotationEulerTrack", 
    "rotationTrack", 
    "startSpeedTrack", 
    "tintColorTrack", 
    "windWeightTrack"
  ], 
  "bases": [
    "AnimationSequence.PyObjectData"
  ]
}

### AnimationSequence.PyParticleObjectData.attachTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyParticleObjectData"
}

### AnimationSequence.PyParticleObjectData.emissionSizeTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyParticleObjectData"
}

### AnimationSequence.PyParticleObjectData.emmisionRateTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyParticleObjectData"
}

### AnimationSequence.PyParticleObjectData.epicenterOffsetTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyParticleObjectData"
}

### AnimationSequence.PyParticleObjectData.framesPerSecondTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyParticleObjectData"
}

### AnimationSequence.PyParticleObjectData.gravityTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyParticleObjectData"
}

### AnimationSequence.PyParticleObjectData.opacityTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyParticleObjectData"
}

### AnimationSequence.PyParticleObjectData.particleSizeTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyParticleObjectData"
}

### AnimationSequence.PyParticleObjectData.positionTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyParticleObjectData"
}

### AnimationSequence.PyParticleObjectData.resourcePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyParticleObjectData"
}

### AnimationSequence.PyParticleObjectData.rotationEulerTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyParticleObjectData"
}

### AnimationSequence.PyParticleObjectData.rotationTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyParticleObjectData"
}

### AnimationSequence.PyParticleObjectData.startSpeedTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyParticleObjectData"
}

### AnimationSequence.PyParticleObjectData.tintColorTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyParticleObjectData"
}

### AnimationSequence.PyParticleObjectData.windWeightTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PyParticleObjectData"
}

### AnimationSequence.PySequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "delay", 
    "loopCount", 
    "speed", 
    "weight"
  ], 
  "bases": [
    "AnimationSequence.ModelAnimator"
  ]
}

### AnimationSequence.PySequence.delay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PySequence"
}

### AnimationSequence.PySequence.loopCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PySequence"
}

### AnimationSequence.PySequence.speed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PySequence"
}

### AnimationSequence.PySequence.weight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PySequence"
}

### AnimationSequence.PySequenceTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addBoolCondition", 
    "addExitTime", 
    "addFloatCondition", 
    "addIntCondition", 
    "addRandomFloatCondition", 
    "addTriggerCondition", 
    "blendDuration"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AnimationSequence.PySequenceTransition.addBoolCondition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addBoolCondition(self: AnimationSequence.PySequenceTransition, arg0: unicode, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.PySequenceTransition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addBoolCondition(self: AnimationSequence.PySequenceTransition, arg0: unicode, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.PySequenceTransition.addExitTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addExitTime(self: AnimationSequence.PySequenceTransition, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.PySequenceTransition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addExitTime(self: AnimationSequence.PySequenceTransition, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.PySequenceTransition.addFloatCondition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addFloatCondition(self: AnimationSequence.PySequenceTransition, arg0: unicode, arg1: float, arg2: float) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.PySequenceTransition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addFloatCondition(self: AnimationSequence.PySequenceTransition, arg0: unicode, arg1: float, arg2: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.PySequenceTransition.addIntCondition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addIntCondition(self: AnimationSequence.PySequenceTransition, arg0: unicode, arg1: int, arg2: int) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.PySequenceTransition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addIntCondition(self: AnimationSequence.PySequenceTransition, arg0: unicode, arg1: int, arg2: int) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.PySequenceTransition.addRandomFloatCondition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addRandomFloatCondition(self: AnimationSequence.PySequenceTransition, arg0: unicode, arg1: float, arg2: float) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.PySequenceTransition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addRandomFloatCondition(self: AnimationSequence.PySequenceTransition, arg0: unicode, arg1: float, arg2: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.PySequenceTransition.addTriggerCondition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addTriggerCondition(self: AnimationSequence.PySequenceTransition, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.PySequenceTransition", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addTriggerCondition(self: AnimationSequence.PySequenceTransition, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.PySequenceTransition.blendDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PySequenceTransition"
}

### AnimationSequence.PySimpleAnimator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "loopCount", 
    "speed"
  ], 
  "bases": [
    "AnimationSequence.ModelAnimator"
  ]
}

### AnimationSequence.PySimpleAnimator.loopCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PySimpleAnimator"
}

### AnimationSequence.PySimpleAnimator.speed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PySimpleAnimator"
}

### AnimationSequence.PySoundObjectData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "attachTrack", 
    "positionTrack", 
    "rtpcTracks", 
    "soundTracks", 
    "switchTrack", 
    "volumeTrack"
  ], 
  "bases": [
    "AnimationSequence.PyObjectData"
  ]
}

### AnimationSequence.PySoundObjectData.attachTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PySoundObjectData"
}

### AnimationSequence.PySoundObjectData.positionTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PySoundObjectData"
}

### AnimationSequence.PySoundObjectData.rtpcTracks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PySoundObjectData"
}

### AnimationSequence.PySoundObjectData.soundTracks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PySoundObjectData"
}

### AnimationSequence.PySoundObjectData.switchTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PySoundObjectData"
}

### AnimationSequence.PySoundObjectData.volumeTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AnimationSequence.PySoundObjectData"
}

### AnimationSequence.PyStateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getCurrNodeName", 
    "isCurrNodePlaying", 
    "setBoolParam", 
    "setFloatParam", 
    "setIntParam", 
    "setTrigger"
  ], 
  "bases": [
    "AnimationSequence.ModelAnimator"
  ]
}

### AnimationSequence.PyStateMachine.getCurrNodeName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getCurrNodeName(self: AnimationSequence.PyStateMachine) -> unicode


Attributes JSON:
{
  "owner_class": "AnimationSequence.PyStateMachine", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getCurrNodeName(self: AnimationSequence.PyStateMachine) -> unicode\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.PyStateMachine.isCurrNodePlaying

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isCurrNodePlaying(self: AnimationSequence.PyStateMachine) -> bool


Attributes JSON:
{
  "owner_class": "AnimationSequence.PyStateMachine", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isCurrNodePlaying(self: AnimationSequence.PyStateMachine) -> bool\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.PyStateMachine.setBoolParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setBoolParam(self: AnimationSequence.PyStateMachine, arg0: unicode, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.PyStateMachine", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setBoolParam(self: AnimationSequence.PyStateMachine, arg0: unicode, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.PyStateMachine.setFloatParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setFloatParam(self: AnimationSequence.PyStateMachine, arg0: unicode, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.PyStateMachine", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setFloatParam(self: AnimationSequence.PyStateMachine, arg0: unicode, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.PyStateMachine.setIntParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIntParam(self: AnimationSequence.PyStateMachine, arg0: unicode, arg1: int) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.PyStateMachine", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIntParam(self: AnimationSequence.PyStateMachine, arg0: unicode, arg1: int) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.PyStateMachine.setTrigger

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTrigger(self: AnimationSequence.PyStateMachine, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.PyStateMachine", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTrigger(self: AnimationSequence.PyStateMachine, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.SequenceBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "addDynamicModel", 
    "addLight", 
    "addParticle", 
    "addSound", 
    "loadSync", 
    "object", 
    "rootObject", 
    "spaceId"
  ], 
  "bases": [
    "BigWorld.CustomRefLoader"
  ]
}

### AnimationSequence.SequenceBuilder.addDynamicModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addDynamicModel(self: AnimationSequence.SequenceBuilder, arg0: unicode) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "AnimationSequence.SequenceBuilder", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addDynamicModel(self: AnimationSequence.SequenceBuilder, arg0: unicode) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.SequenceBuilder.addLight

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addLight(self: AnimationSequence.SequenceBuilder, arg0: unicode) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "AnimationSequence.SequenceBuilder", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addLight(self: AnimationSequence.SequenceBuilder, arg0: unicode) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.SequenceBuilder.addParticle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addParticle(self: AnimationSequence.SequenceBuilder, arg0: unicode) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "AnimationSequence.SequenceBuilder", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addParticle(self: AnimationSequence.SequenceBuilder, arg0: unicode) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.SequenceBuilder.addSound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addSound(self: AnimationSequence.SequenceBuilder, arg0: unicode) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "AnimationSequence.SequenceBuilder", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addSound(self: AnimationSequence.SequenceBuilder, arg0: unicode) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.SequenceBuilder.loadSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

loadSync(self: AnimationSequence.SequenceBuilder) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "AnimationSequence.SequenceBuilder", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "loadSync(self: AnimationSequence.SequenceBuilder) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.SequenceBuilder.object

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

object(self: AnimationSequence.SequenceBuilder, arg0: int) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "AnimationSequence.SequenceBuilder", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "object(self: AnimationSequence.SequenceBuilder, arg0: int) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.SequenceBuilder.rootObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rootObject(self: AnimationSequence.SequenceBuilder) -> BW::AnimationSequence::PyDynamicModelObjectData


Attributes JSON:
{
  "owner_class": "AnimationSequence.SequenceBuilder", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "rootObject(self: AnimationSequence.SequenceBuilder) -> BW::AnimationSequence::PyDynamicModelObjectData\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.SequenceBuilder.spaceId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AnimationSequence.SequenceBuilder"
}

### AnimationSequence.StateMachineBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "addAnimationNode", 
    "addParameter", 
    "addSequenceNode", 
    "addSequenceNodeFromBuilder", 
    "addSleepNode", 
    "addTransition", 
    "loadSync", 
    "spaceId"
  ], 
  "bases": [
    "BigWorld.CustomRefLoader"
  ]
}

### AnimationSequence.StateMachineBuilder.addAnimationNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addAnimationNode(self: AnimationSequence.StateMachineBuilder, arg0: unicode, arg1: unicode, arg2: unicode) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.StateMachineBuilder", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addAnimationNode(self: AnimationSequence.StateMachineBuilder, arg0: unicode, arg1: unicode, arg2: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.StateMachineBuilder.addParameter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addParameter(self: AnimationSequence.StateMachineBuilder, arg0: unicode, arg1: unicode) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.StateMachineBuilder", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addParameter(self: AnimationSequence.StateMachineBuilder, arg0: unicode, arg1: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.StateMachineBuilder.addSequenceNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addSequenceNode(self: AnimationSequence.StateMachineBuilder, arg0: unicode, arg1: unicode) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.StateMachineBuilder", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addSequenceNode(self: AnimationSequence.StateMachineBuilder, arg0: unicode, arg1: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.StateMachineBuilder.addSequenceNodeFromBuilder

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addSequenceNodeFromBuilder(self: AnimationSequence.StateMachineBuilder, arg0: unicode, arg1: AnimationSequence.SequenceBuilder) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.StateMachineBuilder", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addSequenceNodeFromBuilder(self: AnimationSequence.StateMachineBuilder, arg0: unicode, arg1: AnimationSequence.SequenceBuilder) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.StateMachineBuilder.addSleepNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addSleepNode(self: AnimationSequence.StateMachineBuilder, arg0: unicode, arg1: float, arg2: float) -> None


Attributes JSON:
{
  "owner_class": "AnimationSequence.StateMachineBuilder", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addSleepNode(self: AnimationSequence.StateMachineBuilder, arg0: unicode, arg1: float, arg2: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.StateMachineBuilder.addTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addTransition(self: AnimationSequence.StateMachineBuilder, arg0: unicode, arg1: unicode) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "AnimationSequence.StateMachineBuilder", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addTransition(self: AnimationSequence.StateMachineBuilder, arg0: unicode, arg1: unicode) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.StateMachineBuilder.loadSync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

loadSync(self: AnimationSequence.StateMachineBuilder) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "AnimationSequence.StateMachineBuilder", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "loadSync(self: AnimationSequence.StateMachineBuilder) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.StateMachineBuilder.spaceId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AnimationSequence.StateMachineBuilder"
}

### AnimationSequence.getEnableAnimationSequenceUpdate

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getEnableAnimationSequenceUpdate() -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getEnableAnimationSequenceUpdate() -> bool\n", 
    "kind": "native_callable"
  }
}

### AnimationSequence.setEnableAnimationSequenceUpdate

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setEnableAnimationSequenceUpdate(arg0: bool) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setEnableAnimationSequenceUpdate(arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AnimationSequence.CompoundWrapperContainer — INHERITS → AnimationSequence.PyModelWrapperContainer (Runtime class __bases__)
- AnimationSequence.Loader — DECLARES_METHOD → AnimationSequence.Loader.loadSync (Runtime class dictionary)
- AnimationSequence.Loader — DECLARES_PROPERTY → AnimationSequence.Loader.spaceId (Runtime property descriptor)
- AnimationSequence.Loader — INHERITS → BigWorld.CustomRefLoader (Runtime class __bases__)
- AnimationSequence.ModelAnimator — DECLARES_METHOD → AnimationSequence.ModelAnimator.bindTo (Runtime class dictionary)
- AnimationSequence.ModelAnimator — DECLARES_METHOD → AnimationSequence.ModelAnimator.bindToWorld (Runtime class dictionary)
- AnimationSequence.ModelAnimator — DECLARES_METHOD → AnimationSequence.ModelAnimator.halt (Runtime class dictionary)
- AnimationSequence.ModelAnimator — DECLARES_METHOD → AnimationSequence.ModelAnimator.isBound (Runtime class dictionary)
- AnimationSequence.ModelAnimator — DECLARES_METHOD → AnimationSequence.ModelAnimator.isPlaying (Runtime class dictionary)
- AnimationSequence.ModelAnimator — DECLARES_METHOD → AnimationSequence.ModelAnimator.pause (Runtime class dictionary)
- AnimationSequence.ModelAnimator — DECLARES_METHOD → AnimationSequence.ModelAnimator.reset (Runtime class dictionary)
- AnimationSequence.ModelAnimator — DECLARES_METHOD → AnimationSequence.ModelAnimator.setEnabled (Runtime class dictionary)
- AnimationSequence.ModelAnimator — DECLARES_METHOD → AnimationSequence.ModelAnimator.start (Runtime class dictionary)
- AnimationSequence.ModelAnimator — DECLARES_METHOD → AnimationSequence.ModelAnimator.stop (Runtime class dictionary)
- AnimationSequence.ModelAnimator — DECLARES_METHOD → AnimationSequence.ModelAnimator.subscribe (Runtime class dictionary)
- AnimationSequence.ModelAnimator — DECLARES_METHOD → AnimationSequence.ModelAnimator.unbind (Runtime class dictionary)
- AnimationSequence.ModelAnimator — DECLARES_METHOD → AnimationSequence.ModelAnimator.unpause (Runtime class dictionary)
- AnimationSequence.ModelAnimator — DECLARES_METHOD → AnimationSequence.ModelAnimator.unsubscribe (Runtime class dictionary)
- AnimationSequence.ModelAnimator — DECLARES_PROPERTY → AnimationSequence.ModelAnimator.initialTransform (Runtime property descriptor)
- AnimationSequence.ModelAnimator — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AnimationSequence.ModelWrapperContainer — INHERITS → AnimationSequence.PyModelWrapperContainer (Runtime class __bases__)
- AnimationSequence.PartWrapperContainer — INHERITS → AnimationSequence.PyModelWrapperContainer (Runtime class __bases__)
- AnimationSequence.PyDynamicModelObjectData — DECLARES_PROPERTY → AnimationSequence.PyDynamicModelObjectData.animationTrack (Runtime property descriptor)
- AnimationSequence.PyDynamicModelObjectData — DECLARES_PROPERTY → AnimationSequence.PyDynamicModelObjectData.attachTrack (Runtime property descriptor)
- AnimationSequence.PyDynamicModelObjectData — DECLARES_PROPERTY → AnimationSequence.PyDynamicModelObjectData.positionTrack (Runtime property descriptor)
- AnimationSequence.PyDynamicModelObjectData — DECLARES_PROPERTY → AnimationSequence.PyDynamicModelObjectData.resourcePath (Runtime property descriptor)
- AnimationSequence.PyDynamicModelObjectData — DECLARES_PROPERTY → AnimationSequence.PyDynamicModelObjectData.rotationEulerTrack (Runtime property descriptor)
- AnimationSequence.PyDynamicModelObjectData — DECLARES_PROPERTY → AnimationSequence.PyDynamicModelObjectData.rotationTrack (Runtime property descriptor)
- AnimationSequence.PyDynamicModelObjectData — DECLARES_PROPERTY → AnimationSequence.PyDynamicModelObjectData.scaleTrack (Runtime property descriptor)
- AnimationSequence.PyDynamicModelObjectData — DECLARES_PROPERTY → AnimationSequence.PyDynamicModelObjectData.sequenceTrack (Runtime property descriptor)
- AnimationSequence.PyDynamicModelObjectData — DECLARES_PROPERTY → AnimationSequence.PyDynamicModelObjectData.visibilityTrack (Runtime property descriptor)
- AnimationSequence.PyDynamicModelObjectData — INHERITS → AnimationSequence.PyObjectData (Runtime class __bases__)
- AnimationSequence.PyLightObjectData — DECLARES_PROPERTY → AnimationSequence.PyLightObjectData.attachTrack (Runtime property descriptor)
- AnimationSequence.PyLightObjectData — DECLARES_PROPERTY → AnimationSequence.PyLightObjectData.castShadowTrack (Runtime property descriptor)
- AnimationSequence.PyLightObjectData — DECLARES_PROPERTY → AnimationSequence.PyLightObjectData.coneAngleTrack (Runtime property descriptor)
- AnimationSequence.PyLightObjectData — DECLARES_PROPERTY → AnimationSequence.PyLightObjectData.innerRadiusTrack (Runtime property descriptor)
- AnimationSequence.PyLightObjectData — DECLARES_PROPERTY → AnimationSequence.PyLightObjectData.lightType (Runtime property descriptor)
- AnimationSequence.PyLightObjectData — DECLARES_PROPERTY → AnimationSequence.PyLightObjectData.multiplierTrack (Runtime property descriptor)
- AnimationSequence.PyLightObjectData — DECLARES_PROPERTY → AnimationSequence.PyLightObjectData.outerRadiusTrack (Runtime property descriptor)
- AnimationSequence.PyLightObjectData — DECLARES_PROPERTY → AnimationSequence.PyLightObjectData.positionTrack (Runtime property descriptor)
- AnimationSequence.PyLightObjectData — DECLARES_PROPERTY → AnimationSequence.PyLightObjectData.rotationEulerTrack (Runtime property descriptor)
- AnimationSequence.PyLightObjectData — DECLARES_PROPERTY → AnimationSequence.PyLightObjectData.rotationTrack (Runtime property descriptor)
- AnimationSequence.PyLightObjectData — INHERITS → AnimationSequence.PyObjectData (Runtime class __bases__)
- AnimationSequence.PyModelWrapperContainer — DECLARES_METHOD → AnimationSequence.PyModelWrapperContainer. (Runtime class dictionary)
- AnimationSequence.PyModelWrapperContainer — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AnimationSequence.PyObjectData — DECLARES_PROPERTY → AnimationSequence.PyObjectData.name (Runtime property descriptor)
- AnimationSequence.PyObjectData — DECLARES_PROPERTY → AnimationSequence.PyObjectData.persistent (Runtime property descriptor)
- AnimationSequence.PyObjectData — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AnimationSequence.PyParticleObjectData — DECLARES_PROPERTY → AnimationSequence.PyParticleObjectData.attachTrack (Runtime property descriptor)
- AnimationSequence.PyParticleObjectData — DECLARES_PROPERTY → AnimationSequence.PyParticleObjectData.emissionSizeTrack (Runtime property descriptor)
- AnimationSequence.PyParticleObjectData — DECLARES_PROPERTY → AnimationSequence.PyParticleObjectData.emmisionRateTrack (Runtime property descriptor)
- AnimationSequence.PyParticleObjectData — DECLARES_PROPERTY → AnimationSequence.PyParticleObjectData.epicenterOffsetTrack (Runtime property descriptor)
- AnimationSequence.PyParticleObjectData — DECLARES_PROPERTY → AnimationSequence.PyParticleObjectData.framesPerSecondTrack (Runtime property descriptor)
- AnimationSequence.PyParticleObjectData — DECLARES_PROPERTY → AnimationSequence.PyParticleObjectData.gravityTrack (Runtime property descriptor)
- AnimationSequence.PyParticleObjectData — DECLARES_PROPERTY → AnimationSequence.PyParticleObjectData.opacityTrack (Runtime property descriptor)
- AnimationSequence.PyParticleObjectData — DECLARES_PROPERTY → AnimationSequence.PyParticleObjectData.particleSizeTrack (Runtime property descriptor)
- AnimationSequence.PyParticleObjectData — DECLARES_PROPERTY → AnimationSequence.PyParticleObjectData.positionTrack (Runtime property descriptor)
- AnimationSequence.PyParticleObjectData — DECLARES_PROPERTY → AnimationSequence.PyParticleObjectData.resourcePath (Runtime property descriptor)
- AnimationSequence.PyParticleObjectData — DECLARES_PROPERTY → AnimationSequence.PyParticleObjectData.rotationEulerTrack (Runtime property descriptor)
- AnimationSequence.PyParticleObjectData — DECLARES_PROPERTY → AnimationSequence.PyParticleObjectData.rotationTrack (Runtime property descriptor)
- AnimationSequence.PyParticleObjectData — DECLARES_PROPERTY → AnimationSequence.PyParticleObjectData.startSpeedTrack (Runtime property descriptor)
- AnimationSequence.PyParticleObjectData — DECLARES_PROPERTY → AnimationSequence.PyParticleObjectData.tintColorTrack (Runtime property descriptor)
- AnimationSequence.PyParticleObjectData — DECLARES_PROPERTY → AnimationSequence.PyParticleObjectData.windWeightTrack (Runtime property descriptor)
- AnimationSequence.PyParticleObjectData — INHERITS → AnimationSequence.PyObjectData (Runtime class __bases__)
- AnimationSequence.PySequenceTransition — DECLARES_METHOD → AnimationSequence.PySequenceTransition.addBoolCondition (Runtime class dictionary)
- AnimationSequence.PySequenceTransition — DECLARES_METHOD → AnimationSequence.PySequenceTransition.addExitTime (Runtime class dictionary)
- AnimationSequence.PySequenceTransition — DECLARES_METHOD → AnimationSequence.PySequenceTransition.addFloatCondition (Runtime class dictionary)
- AnimationSequence.PySequenceTransition — DECLARES_METHOD → AnimationSequence.PySequenceTransition.addIntCondition (Runtime class dictionary)
- AnimationSequence.PySequenceTransition — DECLARES_METHOD → AnimationSequence.PySequenceTransition.addRandomFloatCondition (Runtime class dictionary)
- AnimationSequence.PySequenceTransition — DECLARES_METHOD → AnimationSequence.PySequenceTransition.addTriggerCondition (Runtime class dictionary)
- AnimationSequence.PySequenceTransition — DECLARES_PROPERTY → AnimationSequence.PySequenceTransition.blendDuration (Runtime property descriptor)
- AnimationSequence.PySequenceTransition — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AnimationSequence.PySequence — DECLARES_PROPERTY → AnimationSequence.PySequence.delay (Runtime property descriptor)
- AnimationSequence.PySequence — DECLARES_PROPERTY → AnimationSequence.PySequence.loopCount (Runtime property descriptor)
- AnimationSequence.PySequence — DECLARES_PROPERTY → AnimationSequence.PySequence.speed (Runtime property descriptor)
- AnimationSequence.PySequence — DECLARES_PROPERTY → AnimationSequence.PySequence.weight (Runtime property descriptor)
- AnimationSequence.PySequence — INHERITS → AnimationSequence.ModelAnimator (Runtime class __bases__)
- AnimationSequence.PySimpleAnimator — DECLARES_PROPERTY → AnimationSequence.PySimpleAnimator.loopCount (Runtime property descriptor)
- AnimationSequence.PySimpleAnimator — DECLARES_PROPERTY → AnimationSequence.PySimpleAnimator.speed (Runtime property descriptor)
- AnimationSequence.PySimpleAnimator — INHERITS → AnimationSequence.ModelAnimator (Runtime class __bases__)
- AnimationSequence.PySoundObjectData — DECLARES_PROPERTY → AnimationSequence.PySoundObjectData.attachTrack (Runtime property descriptor)
- AnimationSequence.PySoundObjectData — DECLARES_PROPERTY → AnimationSequence.PySoundObjectData.positionTrack (Runtime property descriptor)
- AnimationSequence.PySoundObjectData — DECLARES_PROPERTY → AnimationSequence.PySoundObjectData.rtpcTracks (Runtime property descriptor)
- AnimationSequence.PySoundObjectData — DECLARES_PROPERTY → AnimationSequence.PySoundObjectData.soundTracks (Runtime property descriptor)
- AnimationSequence.PySoundObjectData — DECLARES_PROPERTY → AnimationSequence.PySoundObjectData.switchTrack (Runtime property descriptor)
- AnimationSequence.PySoundObjectData — DECLARES_PROPERTY → AnimationSequence.PySoundObjectData.volumeTrack (Runtime property descriptor)
- AnimationSequence.PySoundObjectData — INHERITS → AnimationSequence.PyObjectData (Runtime class __bases__)
- AnimationSequence.PyStateMachine — DECLARES_METHOD → AnimationSequence.PyStateMachine.getCurrNodeName (Runtime class dictionary)
- AnimationSequence.PyStateMachine — DECLARES_METHOD → AnimationSequence.PyStateMachine.isCurrNodePlaying (Runtime class dictionary)
- AnimationSequence.PyStateMachine — DECLARES_METHOD → AnimationSequence.PyStateMachine.setBoolParam (Runtime class dictionary)
- AnimationSequence.PyStateMachine — DECLARES_METHOD → AnimationSequence.PyStateMachine.setFloatParam (Runtime class dictionary)
- AnimationSequence.PyStateMachine — DECLARES_METHOD → AnimationSequence.PyStateMachine.setIntParam (Runtime class dictionary)
- AnimationSequence.PyStateMachine — DECLARES_METHOD → AnimationSequence.PyStateMachine.setTrigger (Runtime class dictionary)
- AnimationSequence.PyStateMachine — INHERITS → AnimationSequence.ModelAnimator (Runtime class __bases__)
- AnimationSequence.SequenceBuilder — DECLARES_METHOD → AnimationSequence.SequenceBuilder.addDynamicModel (Runtime class dictionary)
- AnimationSequence.SequenceBuilder — DECLARES_METHOD → AnimationSequence.SequenceBuilder.addLight (Runtime class dictionary)
- AnimationSequence.SequenceBuilder — DECLARES_METHOD → AnimationSequence.SequenceBuilder.addParticle (Runtime class dictionary)
- AnimationSequence.SequenceBuilder — DECLARES_METHOD → AnimationSequence.SequenceBuilder.addSound (Runtime class dictionary)
- AnimationSequence.SequenceBuilder — DECLARES_METHOD → AnimationSequence.SequenceBuilder.loadSync (Runtime class dictionary)
- AnimationSequence.SequenceBuilder — DECLARES_METHOD → AnimationSequence.SequenceBuilder.object (Runtime class dictionary)
- AnimationSequence.SequenceBuilder — DECLARES_METHOD → AnimationSequence.SequenceBuilder.rootObject (Runtime class dictionary)
- AnimationSequence.SequenceBuilder — DECLARES_PROPERTY → AnimationSequence.SequenceBuilder.spaceId (Runtime property descriptor)
- AnimationSequence.SequenceBuilder — INHERITS → BigWorld.CustomRefLoader (Runtime class __bases__)
- AnimationSequence.StateMachineBuilder — DECLARES_METHOD → AnimationSequence.StateMachineBuilder.addAnimationNode (Runtime class dictionary)
- AnimationSequence.StateMachineBuilder — DECLARES_METHOD → AnimationSequence.StateMachineBuilder.addParameter (Runtime class dictionary)
- AnimationSequence.StateMachineBuilder — DECLARES_METHOD → AnimationSequence.StateMachineBuilder.addSequenceNode (Runtime class dictionary)
- AnimationSequence.StateMachineBuilder — DECLARES_METHOD → AnimationSequence.StateMachineBuilder.addSequenceNodeFromBuilder (Runtime class dictionary)
- AnimationSequence.StateMachineBuilder — DECLARES_METHOD → AnimationSequence.StateMachineBuilder.addSleepNode (Runtime class dictionary)
- AnimationSequence.StateMachineBuilder — DECLARES_METHOD → AnimationSequence.StateMachineBuilder.addTransition (Runtime class dictionary)
- AnimationSequence.StateMachineBuilder — DECLARES_METHOD → AnimationSequence.StateMachineBuilder.loadSync (Runtime class dictionary)
- AnimationSequence.StateMachineBuilder — DECLARES_PROPERTY → AnimationSequence.StateMachineBuilder.spaceId (Runtime property descriptor)
- AnimationSequence.StateMachineBuilder — INHERITS → BigWorld.CustomRefLoader (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:19Z | runtime_introspection | Read-only REPL inventory: 115 symbols and 112 relationships.

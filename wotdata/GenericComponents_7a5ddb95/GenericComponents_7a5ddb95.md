# GenericComponents runtime API

- Module: GenericComponents
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:45Z
- Symbols: 192
- Resources: 0

## Runtime symbols

### GenericComponents

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "AnimationTimeSyncComponent", 
    "AnimatorComponent", 
    "AttachToTerrain", 
    "COMPOSITION_ROOT_SLOT_NAME", 
    "CREATED", 
    "ComponentsVisibilityController", 
    "ControlModeStatus", 
    "CyclicActivatorComponent", 
    "DeactivateGoDelayedComponent", 
    "DecalComponent", 
    "DecalComponentSystem", 
    "DistToTerrain", 
    "DynamicDamageSticker", 
    "DynamicModelComponent", 
    "EHealthGradation", 
    "FashionComponent", 
    "GameObjectFollowerComponent", 
    "GlobalTagStorage", 
    "HealthGradationComponent", 
    "HomingBlockerComponent", 
    "HomingMovementComponent", 
    "LOADING", 
    "LiveTrackerSubscriptionHandle", 
    "MatrixGetterFollowerComponent", 
    "MatrixProviderFollowerComponent", 
    "ModelComponentSystem", 
    "NOT_FOUND", 
    "NodeFollowerComponent", 
    "ParticleComponent", 
    "PositionConstraintComponent", 
    "RedirectorComponent", 
    "RemoveGoDelayedComponent", 
    "Sequence", 
    "SequenceEventsComponent", 
    "SequenceKeyType", 
    "SequenceSystem", 
    "SlotMarkerComponent", 
    "SpawnByComponent", 
    "SpawnPrefabsComponent", 
    "StateSwitcherComponent", 
    "StateSwitcherSystem", 
    "StaticDecalComponent", 
    "TerrainSelectedAreaComponent", 
    "TimedActivatedComponent", 
    "TrajectoryMoverComponent", 
    "TrajectoryTimeSyncComponent", 
    "UniquePrefabStatus", 
    "VSEComponent", 
    "VSEParameterComponent", 
    "VisibilityTunnelVehicleMarkerComponent", 
    "VseComponentSystem", 
    "findParentSlot", 
    "findRootSlot", 
    "findSlot", 
    "getGlobalTagStorage", 
    "getUniquePrefabGameObject", 
    "getUniquePrefabStatus", 
    "loadAndCreateUniquePrefabAuto", 
    "loadAndCreateUniquePrefabAutoWithParent", 
    "removeUniquePrefabByLabel", 
    "removeUniquePrefabByName", 
    "trackGameObjectLiveEvents", 
    "trackGameObjectLiveEventsFromQueue"
  ]
}

### GenericComponents.AnimationTimeSyncComponent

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

### GenericComponents.AnimatorComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "addEventReaction", 
    "getDuration", 
    "getDurationByName", 
    "getStateNodeName", 
    "isPlaying", 
    "isPlayingByName", 
    "removeEventReaction", 
    "reset", 
    "setBoolParam", 
    "setFloatParam", 
    "setIntParam", 
    "setTrigger", 
    "start", 
    "startLayer", 
    "startLayerByIndex", 
    "startLayerByName", 
    "startTime", 
    "stop", 
    "stopLayer", 
    "stopLayerByIndex", 
    "stopLayerByName"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.AnimatorComponent.addEventReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addEventReaction(self: GenericComponents.AnimatorComponent, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addEventReaction(self: GenericComponents.AnimatorComponent, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.getDuration

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDuration(self: GenericComponents.AnimatorComponent, index: int = 0) -> float


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDuration(self: GenericComponents.AnimatorComponent, index: int = 0) -> float\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.getDurationByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDurationByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> float


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDurationByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> float\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.getStateNodeName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getStateNodeName(self: GenericComponents.AnimatorComponent, arg0: int) -> unicode


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getStateNodeName(self: GenericComponents.AnimatorComponent, arg0: int) -> unicode\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.isPlaying

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isPlaying(self: GenericComponents.AnimatorComponent) -> bool


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isPlaying(self: GenericComponents.AnimatorComponent) -> bool\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.isPlayingByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isPlayingByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isPlayingByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.removeEventReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeEventReaction(self: GenericComponents.AnimatorComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeEventReaction(self: GenericComponents.AnimatorComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: GenericComponents.AnimatorComponent, time: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: GenericComponents.AnimatorComponent, time: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.setBoolParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setBoolParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: bool, layer: int = 18446744073709551615L) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setBoolParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: bool, layer: int = 18446744073709551615L) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.setFloatParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setFloatParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: float, layer: int = 18446744073709551615L) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setFloatParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: float, layer: int = 18446744073709551615L) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.setIntParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIntParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: int, layer: int = 18446744073709551615L) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIntParam(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: int, layer: int = 18446744073709551615L) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.setTrigger

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTrigger(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: bool = True, layer: int = 18446744073709551615L) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTrigger(self: GenericComponents.AnimatorComponent, parameterName: unicode, value: bool = True, layer: int = 18446744073709551615L) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: GenericComponents.AnimatorComponent, startTime: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "start(self: GenericComponents.AnimatorComponent, startTime: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.startLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

startLayer(self: GenericComponents.AnimatorComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "startLayer(self: GenericComponents.AnimatorComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.startLayerByIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

startLayerByIndex(self: GenericComponents.AnimatorComponent, index: int, time: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "startLayerByIndex(self: GenericComponents.AnimatorComponent, index: int, time: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.startLayerByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

startLayerByName(self: GenericComponents.AnimatorComponent, name: unicode, time: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "startLayerByName(self: GenericComponents.AnimatorComponent, name: unicode, time: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.startTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.AnimatorComponent"
}

### GenericComponents.AnimatorComponent.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: GenericComponents.AnimatorComponent) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: GenericComponents.AnimatorComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.stopLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stopLayer(self: GenericComponents.AnimatorComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stopLayer(self: GenericComponents.AnimatorComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.stopLayerByIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stopLayerByIndex(self: GenericComponents.AnimatorComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stopLayerByIndex(self: GenericComponents.AnimatorComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AnimatorComponent.stopLayerByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stopLayerByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.AnimatorComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stopLayerByName(self: GenericComponents.AnimatorComponent, arg0: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.AttachToTerrain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isAttached", 
    "overTerrainHeight", 
    "yCutOffDistance"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.AttachToTerrain.isAttached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.AttachToTerrain"
}

### GenericComponents.AttachToTerrain.overTerrainHeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.AttachToTerrain"
}

### GenericComponents.AttachToTerrain.yCutOffDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.AttachToTerrain"
}

### GenericComponents.ComponentsVisibilityController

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

### GenericComponents.ControlModeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mode"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.ControlModeStatus.mode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.ControlModeStatus"
}

### GenericComponents.CyclicActivatorComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "duration", 
    "loopCount", 
    "startOffset"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.CyclicActivatorComponent.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.CyclicActivatorComponent"
}

### GenericComponents.CyclicActivatorComponent.loopCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.CyclicActivatorComponent"
}

### GenericComponents.CyclicActivatorComponent.startOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.CyclicActivatorComponent"
}

### GenericComponents.DeactivateGoDelayedComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "delay", 
    "getScheduledTime", 
    "setScheduledTime"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.DeactivateGoDelayedComponent.delay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.DeactivateGoDelayedComponent"
}

### GenericComponents.DeactivateGoDelayedComponent.getScheduledTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getScheduledTime(self: GenericComponents.DeactivateGoDelayedComponent) -> float


Attributes JSON:
{
  "owner_class": "GenericComponents.DeactivateGoDelayedComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getScheduledTime(self: GenericComponents.DeactivateGoDelayedComponent) -> float\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.DeactivateGoDelayedComponent.setScheduledTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScheduledTime(self: GenericComponents.DeactivateGoDelayedComponent, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.DeactivateGoDelayedComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setScheduledTime(self: GenericComponents.DeactivateGoDelayedComponent, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.DecalComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getStickerCount", 
    "partHandle", 
    "receiver", 
    "receiverId", 
    "setCounterStickerValue"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.DecalComponent.getStickerCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getStickerCount(self: GenericComponents.DecalComponent) -> int


Attributes JSON:
{
  "owner_class": "GenericComponents.DecalComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getStickerCount(self: GenericComponents.DecalComponent) -> int\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.DecalComponent.partHandle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.DecalComponent"
}

### GenericComponents.DecalComponent.receiver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.DecalComponent"
}

### GenericComponents.DecalComponent.receiverId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.DecalComponent"
}

### GenericComponents.DecalComponent.setCounterStickerValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setCounterStickerValue(self: GenericComponents.DecalComponent, arg0: int, arg1: unicode) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.DecalComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setCounterStickerValue(self: GenericComponents.DecalComponent, arg0: int, arg1: unicode) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.DecalComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.ISystem"
  ]
}

### GenericComponents.DistToTerrain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.DistToTerrain.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.DistToTerrain"
}

### GenericComponents.DynamicDamageSticker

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

### GenericComponents.DynamicModelComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "attachToCompound", 
    "detachFromCompound", 
    "getModelName", 
    "getRootSuperModel", 
    "setMaterialDiffuseMap", 
    "setMaterialParameterFloat", 
    "setMaterialParameterVector2", 
    "setMaterialParameterVector3", 
    "setMaterialParameterVector4", 
    "setOverlayEnabled"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.DynamicModelComponent.attachToCompound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

attachToCompound(self: GenericComponents.DynamicModelComponent, arg0: BigWorld.PyAttachment) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "attachToCompound(self: GenericComponents.DynamicModelComponent, arg0: BigWorld.PyAttachment) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.DynamicModelComponent.detachFromCompound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

detachFromCompound(self: GenericComponents.DynamicModelComponent, arg0: BigWorld.PyAttachment) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "detachFromCompound(self: GenericComponents.DynamicModelComponent, arg0: BigWorld.PyAttachment) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.DynamicModelComponent.getModelName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getModelName(self: GenericComponents.DynamicModelComponent) -> unicode


Attributes JSON:
{
  "owner_class": "GenericComponents.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getModelName(self: GenericComponents.DynamicModelComponent) -> unicode\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.DynamicModelComponent.getRootSuperModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getRootSuperModel(self: GenericComponents.DynamicModelComponent) -> 


Attributes JSON:
{
  "owner_class": "GenericComponents.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getRootSuperModel(self: GenericComponents.DynamicModelComponent) -> \n", 
    "kind": "native_callable"
  }
}

### GenericComponents.DynamicModelComponent.setMaterialDiffuseMap

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMaterialDiffuseMap(self: GenericComponents.DynamicModelComponent, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "GenericComponents.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMaterialDiffuseMap(self: GenericComponents.DynamicModelComponent, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.DynamicModelComponent.setMaterialParameterFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMaterialParameterFloat(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: float) -> bool


Attributes JSON:
{
  "owner_class": "GenericComponents.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMaterialParameterFloat(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: float) -> bool\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.DynamicModelComponent.setMaterialParameterVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMaterialParameterVector2(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "GenericComponents.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMaterialParameterVector2(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.DynamicModelComponent.setMaterialParameterVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMaterialParameterVector3(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "GenericComponents.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMaterialParameterVector3(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.DynamicModelComponent.setMaterialParameterVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMaterialParameterVector4(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector4) -> bool


Attributes JSON:
{
  "owner_class": "GenericComponents.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMaterialParameterVector4(self: GenericComponents.DynamicModelComponent, arg0: unicode, arg1: Vector4) -> bool\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.DynamicModelComponent.setOverlayEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setOverlayEnabled(self: GenericComponents.DynamicModelComponent, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.DynamicModelComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setOverlayEnabled(self: GenericComponents.DynamicModelComponent, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.EHealthGradation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  GREEN_ZONE

  RED_ZONE

  YELLOW_ZONE

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GREEN_ZONE", 
    "RED_ZONE", 
    "YELLOW_ZONE", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GenericComponents.EHealthGradation.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.EHealthGradation"
}

### GenericComponents.FashionComponent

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

### GenericComponents.GameObjectFollowerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "target"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.GameObjectFollowerComponent.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.GameObjectFollowerComponent"
}

### GenericComponents.GlobalTagStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getAllTags", 
    "getGameObjects", 
    "getTagsObjectsCount"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GenericComponents.GlobalTagStorage.getAllTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getAllTags(self: GenericComponents.GlobalTagStorage) -> List[interned_string]


Attributes JSON:
{
  "owner_class": "GenericComponents.GlobalTagStorage", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getAllTags(self: GenericComponents.GlobalTagStorage) -> List[interned_string]\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.GlobalTagStorage.getGameObjects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getGameObjects(self: GenericComponents.GlobalTagStorage, tag: interned_string) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "GenericComponents.GlobalTagStorage", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getGameObjects(self: GenericComponents.GlobalTagStorage, tag: interned_string) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.GlobalTagStorage.getTagsObjectsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getTagsObjectsCount(self: GenericComponents.GlobalTagStorage, tag: interned_string) -> int


Attributes JSON:
{
  "owner_class": "GenericComponents.GlobalTagStorage", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getTagsObjectsCount(self: GenericComponents.GlobalTagStorage, tag: interned_string) -> int\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.HealthGradationComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getHealthZone"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.HealthGradationComponent.getHealthZone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getHealthZone(self: GenericComponents.HealthGradationComponent, health: int = 0, maxHealth: int = 0) -> GenericComponents.EHealthGradation


Attributes JSON:
{
  "owner_class": "GenericComponents.HealthGradationComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getHealthZone(self: GenericComponents.HealthGradationComponent, health: int = 0, maxHealth: int = 0) -> GenericComponents.EHealthGradation\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.HomingBlockerComponent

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

### GenericComponents.HomingMovementComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isTracking", 
    "ownerID", 
    "prevPosition", 
    "target"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.HomingMovementComponent.isTracking

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.HomingMovementComponent"
}

### GenericComponents.HomingMovementComponent.ownerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.HomingMovementComponent"
}

### GenericComponents.HomingMovementComponent.prevPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.HomingMovementComponent"
}

### GenericComponents.HomingMovementComponent.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.HomingMovementComponent"
}

### GenericComponents.LiveTrackerSubscriptionHandle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GenericComponents.MatrixGetterFollowerComponent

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

### GenericComponents.MatrixProviderFollowerComponent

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

### GenericComponents.ModelComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.ISystem"
  ]
}

### GenericComponents.NodeFollowerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "nodeName"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.NodeFollowerComponent.nodeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.NodeFollowerComponent"
}

### GenericComponents.ParticleComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "emissionRate", 
    "emissionSize", 
    "opacity"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.ParticleComponent.emissionRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.ParticleComponent"
}

### GenericComponents.ParticleComponent.emissionSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.ParticleComponent"
}

### GenericComponents.ParticleComponent.opacity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.ParticleComponent"
}

### GenericComponents.PositionConstraintComponent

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

### GenericComponents.RedirectorComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "redirectionTarget"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.RedirectorComponent.redirectionTarget

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.RedirectorComponent"
}

### GenericComponents.RemoveGoDelayedComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "delay", 
    "getScheduledTime", 
    "setScheduledTime"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.RemoveGoDelayedComponent.delay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.RemoveGoDelayedComponent"
}

### GenericComponents.RemoveGoDelayedComponent.getScheduledTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getScheduledTime(self: GenericComponents.RemoveGoDelayedComponent) -> float


Attributes JSON:
{
  "owner_class": "GenericComponents.RemoveGoDelayedComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getScheduledTime(self: GenericComponents.RemoveGoDelayedComponent) -> float\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.RemoveGoDelayedComponent.setScheduledTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScheduledTime(self: GenericComponents.RemoveGoDelayedComponent, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.RemoveGoDelayedComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setScheduledTime(self: GenericComponents.RemoveGoDelayedComponent, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.Sequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "DEFAULT_LAYER_IDX", 
    "Paused", 
    "Running", 
    "State", 
    "Stopped", 
    "TRANSITION_LAYER_IDX", 
    "TRANSITION_LAYER_NAME", 
    "activeLayerIdx", 
    "activeLayerName", 
    "addPauseReaction", 
    "addStartReaction", 
    "addStopReaction", 
    "duration", 
    "getDurationByLayerName", 
    "layerNames", 
    "pause", 
    "removePauseReaction", 
    "removeStartReaction", 
    "removeStopReaction", 
    "requestLayerChange", 
    "requestLayerChangeByName", 
    "requestTime", 
    "speed", 
    "start", 
    "state", 
    "stop", 
    "syncSubSequences", 
    "time", 
    "transition"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.Sequence.activeLayerIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.Sequence"
}

### GenericComponents.Sequence.activeLayerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.Sequence"
}

### GenericComponents.Sequence.addPauseReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addPauseReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "GenericComponents.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addPauseReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.Sequence.addStartReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStartReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "GenericComponents.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addStartReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.Sequence.addStopReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStopReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "GenericComponents.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addStopReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.Sequence.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.Sequence"
}

### GenericComponents.Sequence.getDurationByLayerName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDurationByLayerName(self: GenericComponents.Sequence, arg0: unicode) -> Optional[float]


Attributes JSON:
{
  "owner_class": "GenericComponents.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDurationByLayerName(self: GenericComponents.Sequence, arg0: unicode) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.Sequence.layerNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.Sequence"
}

### GenericComponents.Sequence.pause

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pause(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pause(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.Sequence.removePauseReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removePauseReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removePauseReaction(self: GenericComponents.Sequence, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.Sequence.removeStartReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeStartReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeStartReaction(self: GenericComponents.Sequence, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.Sequence.removeStopReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeStopReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeStopReaction(self: GenericComponents.Sequence, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.Sequence.requestLayerChange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestLayerChange(self: GenericComponents.Sequence, requestedLayerIdx: int, transitionTime: float = 0.0, keyType: GenericComponents.SequenceKeyType = SequenceKeyType.Linear) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestLayerChange(self: GenericComponents.Sequence, requestedLayerIdx: int, transitionTime: float = 0.0, keyType: GenericComponents.SequenceKeyType = SequenceKeyType.Linear) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.Sequence.requestLayerChangeByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestLayerChangeByName(self: GenericComponents.Sequence, layerName: unicode, transitionTime: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestLayerChangeByName(self: GenericComponents.Sequence, layerName: unicode, transitionTime: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.Sequence.requestTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestTime(self: GenericComponents.Sequence, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestTime(self: GenericComponents.Sequence, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.Sequence.speed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.Sequence"
}

### GenericComponents.Sequence.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "start(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.Sequence.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.Sequence"
}

### GenericComponents.Sequence.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.Sequence.syncSubSequences

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

syncSubSequences(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "syncSubSequences(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.Sequence.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.Sequence"
}

### GenericComponents.Sequence.transition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.Sequence"
}

### GenericComponents.SequenceEventsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addStateReaction", 
    "lastState", 
    "removeReaction"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.SequenceEventsComponent.addStateReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStateReaction(self: GenericComponents.SequenceEventsComponent, arg0: GenericComponents.Sequence.State, arg1: Callable[[], None]) -> int


Attributes JSON:
{
  "owner_class": "GenericComponents.SequenceEventsComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addStateReaction(self: GenericComponents.SequenceEventsComponent, arg0: GenericComponents.Sequence.State, arg1: Callable[[], None]) -> int\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.SequenceEventsComponent.lastState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.SequenceEventsComponent"
}

### GenericComponents.SequenceEventsComponent.removeReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeReaction(self: GenericComponents.SequenceEventsComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.SequenceEventsComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeReaction(self: GenericComponents.SequenceEventsComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.SequenceKeyType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  CubicBezier

  Hermite

  Quaternion

  List

  Linear

  SpecialRotation

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CubicBezier", 
    "Hermite", 
    "Linear", 
    "List", 
    "Quaternion", 
    "SpecialRotation", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GenericComponents.SequenceKeyType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.SequenceKeyType"
}

### GenericComponents.SequenceSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.ISystem"
  ]
}

### GenericComponents.SlotMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "slotName"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.SlotMarkerComponent.slotName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.SlotMarkerComponent"
}

### GenericComponents.SpawnByComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "rootGO"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.SpawnByComponent.rootGO

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Root Game Object that spawned this prefab.

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.SpawnByComponent"
}

### GenericComponents.SpawnPrefabsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Parent", 
    "Prefab", 
    "Root", 
    "Space", 
    "SpawnTarget", 
    "UniqueFor", 
    "addStandardPrefab", 
    "addUniquePrefab", 
    "clearStandardPrefabs", 
    "clearUniquePrefabs", 
    "standardPrefabs", 
    "uniquePrefabs"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.SpawnPrefabsComponent.addStandardPrefab

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStandardPrefab(self: GenericComponents.SpawnPrefabsComponent, prefab: BW::SpawnPrefabsComponent::Prefab) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.SpawnPrefabsComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addStandardPrefab(self: GenericComponents.SpawnPrefabsComponent, prefab: BW::SpawnPrefabsComponent::Prefab) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.SpawnPrefabsComponent.addUniquePrefab

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addUniquePrefab(self: GenericComponents.SpawnPrefabsComponent, prefab: BW::SpawnPrefabsComponent::Prefab) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.SpawnPrefabsComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addUniquePrefab(self: GenericComponents.SpawnPrefabsComponent, prefab: BW::SpawnPrefabsComponent::Prefab) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.SpawnPrefabsComponent.clearStandardPrefabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clearStandardPrefabs(self: GenericComponents.SpawnPrefabsComponent) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.SpawnPrefabsComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clearStandardPrefabs(self: GenericComponents.SpawnPrefabsComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.SpawnPrefabsComponent.clearUniquePrefabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clearUniquePrefabs(self: GenericComponents.SpawnPrefabsComponent) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.SpawnPrefabsComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clearUniquePrefabs(self: GenericComponents.SpawnPrefabsComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.SpawnPrefabsComponent.standardPrefabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

List of regular prefab spawn entries.

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.SpawnPrefabsComponent"
}

### GenericComponents.SpawnPrefabsComponent.uniquePrefabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

List of unique prefab spawn entries.

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.SpawnPrefabsComponent"
}

### GenericComponents.StateSwitcherComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CRITICAL_STATE", 
    "DAMAGED_STATE", 
    "NONE_STATE", 
    "NORMAL_STATE", 
    "getState", 
    "requestState"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.StateSwitcherComponent.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getState(self: GenericComponents.StateSwitcherComponent) -> int


Attributes JSON:
{
  "owner_class": "GenericComponents.StateSwitcherComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getState(self: GenericComponents.StateSwitcherComponent) -> int\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.StateSwitcherComponent.requestState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestState(self: GenericComponents.StateSwitcherComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.StateSwitcherComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestState(self: GenericComponents.StateSwitcherComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.StateSwitcherSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.ISystem"
  ]
}

### GenericComponents.StaticDecalComponent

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

### GenericComponents.TerrainSelectedAreaComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "cutOffAngle", 
    "cutOffDistance", 
    "enableAccurateCollision", 
    "enableWaterCollision", 
    "enableYCutOff", 
    "maxHeight", 
    "minHeight", 
    "setColor", 
    "size"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.TerrainSelectedAreaComponent.cutOffAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.TerrainSelectedAreaComponent"
}

### GenericComponents.TerrainSelectedAreaComponent.cutOffDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.TerrainSelectedAreaComponent"
}

### GenericComponents.TerrainSelectedAreaComponent.enableAccurateCollision

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.TerrainSelectedAreaComponent"
}

### GenericComponents.TerrainSelectedAreaComponent.enableWaterCollision

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.TerrainSelectedAreaComponent"
}

### GenericComponents.TerrainSelectedAreaComponent.enableYCutOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.TerrainSelectedAreaComponent"
}

### GenericComponents.TerrainSelectedAreaComponent.maxHeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.TerrainSelectedAreaComponent"
}

### GenericComponents.TerrainSelectedAreaComponent.minHeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.TerrainSelectedAreaComponent"
}

### GenericComponents.TerrainSelectedAreaComponent.setColor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setColor(self: GenericComponents.TerrainSelectedAreaComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.TerrainSelectedAreaComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setColor(self: GenericComponents.TerrainSelectedAreaComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.TerrainSelectedAreaComponent.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.TerrainSelectedAreaComponent"
}

### GenericComponents.TimedActivatedComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "endTime", 
    "serverEnd", 
    "serverEndTime", 
    "serverStart", 
    "serverStartTime", 
    "startTime"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.TimedActivatedComponent.endTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.TimedActivatedComponent"
}

### GenericComponents.TimedActivatedComponent.serverEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.TimedActivatedComponent"
}

### GenericComponents.TimedActivatedComponent.serverEndTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.TimedActivatedComponent"
}

### GenericComponents.TimedActivatedComponent.serverStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.TimedActivatedComponent"
}

### GenericComponents.TimedActivatedComponent.serverStartTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.TimedActivatedComponent"
}

### GenericComponents.TimedActivatedComponent.startTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.TimedActivatedComponent"
}

### GenericComponents.TrajectoryMoverComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "currentCurveTime", 
    "isPlaying", 
    "pause", 
    "reset", 
    "resume", 
    "start", 
    "stop"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.TrajectoryMoverComponent.currentCurveTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GenericComponents.TrajectoryMoverComponent"
}

### GenericComponents.TrajectoryMoverComponent.isPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.TrajectoryMoverComponent"
}

### GenericComponents.TrajectoryMoverComponent.pause

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pause(self: GenericComponents.TrajectoryMoverComponent) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.TrajectoryMoverComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pause(self: GenericComponents.TrajectoryMoverComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.TrajectoryMoverComponent.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: GenericComponents.TrajectoryMoverComponent) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.TrajectoryMoverComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: GenericComponents.TrajectoryMoverComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.TrajectoryMoverComponent.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resume(self: GenericComponents.TrajectoryMoverComponent) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.TrajectoryMoverComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "resume(self: GenericComponents.TrajectoryMoverComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.TrajectoryMoverComponent.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: GenericComponents.TrajectoryMoverComponent, startCurveTime: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.TrajectoryMoverComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "start(self: GenericComponents.TrajectoryMoverComponent, startCurveTime: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.TrajectoryMoverComponent.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: GenericComponents.TrajectoryMoverComponent) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.TrajectoryMoverComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: GenericComponents.TrajectoryMoverComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.TrajectoryTimeSyncComponent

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

### GenericComponents.UniquePrefabStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  CREATED

  NOT_FOUND

  LOADING

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CREATED", 
    "LOADING", 
    "NOT_FOUND", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GenericComponents.UniquePrefabStatus.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.UniquePrefabStatus"
}

### GenericComponents.VSEComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "context", 
    "setInputParameter", 
    "setOptionalInputParam", 
    "setVariables", 
    "start", 
    "stop", 
    "triggerEvent"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.VSEComponent.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.VSEComponent"
}

### GenericComponents.VSEComponent.setInputParameter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setInputParameter(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setInputParameter(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.VSEComponent.setOptionalInputParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setOptionalInputParam(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> bool


Attributes JSON:
{
  "owner_class": "GenericComponents.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setOptionalInputParam(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> bool\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.VSEComponent.setVariables

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVariables(self: GenericComponents.VSEComponent, arg0: BW::ScriptDict) -> bool


Attributes JSON:
{
  "owner_class": "GenericComponents.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVariables(self: GenericComponents.VSEComponent, arg0: BW::ScriptDict) -> bool\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.VSEComponent.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: GenericComponents.VSEComponent) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "start(self: GenericComponents.VSEComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.VSEComponent.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: GenericComponents.VSEComponent) -> None


Attributes JSON:
{
  "owner_class": "GenericComponents.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: GenericComponents.VSEComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.VSEComponent.triggerEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

triggerEvent(self: GenericComponents.VSEComponent, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "GenericComponents.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "triggerEvent(self: GenericComponents.VSEComponent, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.VSEParameterComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "context"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GenericComponents.VSEParameterComponent.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GenericComponents.VSEParameterComponent"
}

### GenericComponents.VisibilityTunnelVehicleMarkerComponent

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

### GenericComponents.VseComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.ISystem"
  ]
}

### GenericComponents.findParentSlot

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

findParentSlot(arg0: cgf::GameObject) -> Tuple[cgf::GameObject, unicode]


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "findParentSlot(arg0: cgf::GameObject) -> Tuple[cgf::GameObject, unicode]\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.findRootSlot

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

findRootSlot(arg0: cgf::GameObject) -> cgf::GameObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "findRootSlot(arg0: cgf::GameObject) -> cgf::GameObject\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.findSlot

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

findSlot(arg0: cgf::GameObject, arg1: unicode) -> cgf::GameObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "findSlot(arg0: cgf::GameObject, arg1: unicode) -> cgf::GameObject\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.getGlobalTagStorage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getGlobalTagStorage(spaceID: int) -> GenericComponents.GlobalTagStorage


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getGlobalTagStorage(spaceID: int) -> GenericComponents.GlobalTagStorage\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.getUniquePrefabGameObject

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getUniquePrefabGameObject(arg0: unicode, arg1: int, arg2: CGF.UUID) -> cgf::GameObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getUniquePrefabGameObject(arg0: unicode, arg1: int, arg2: CGF.UUID) -> cgf::GameObject\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.getUniquePrefabStatus

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getUniquePrefabStatus(arg0: unicode, arg1: int, arg2: CGF.UUID) -> GenericComponents.UniquePrefabStatus


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getUniquePrefabStatus(arg0: unicode, arg1: int, arg2: CGF.UUID) -> GenericComponents.UniquePrefabStatus\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.loadAndCreateUniquePrefabAuto

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

loadAndCreateUniquePrefabAuto(path: unicode, spaceID: int, trackGO: CGF.UUID, transform: BW::ScriptObject = None, onCreating: BW::ScriptObject = None, onReuse: BW::ScriptObject = None) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "loadAndCreateUniquePrefabAuto(path: unicode, spaceID: int, trackGO: CGF.UUID, transform: BW::ScriptObject = None, onCreating: BW::ScriptObject = None, onReuse: BW::ScriptObject = None) -> bool\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.loadAndCreateUniquePrefabAutoWithParent

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

loadAndCreateUniquePrefabAutoWithParent(path: unicode, spaceID: int, trackGO: CGF.UUID, parent: CGF.UUID, transform: BW::ScriptObject = None, onCreating: BW::ScriptObject = None, onReuse: BW::ScriptObject = None) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "loadAndCreateUniquePrefabAutoWithParent(path: unicode, spaceID: int, trackGO: CGF.UUID, parent: CGF.UUID, transform: BW::ScriptObject = None, onCreating: BW::ScriptObject = None, onReuse: BW::ScriptObject = None) -> bool\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.removeUniquePrefabByLabel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

removeUniquePrefabByLabel(arg0: unicode, arg1: int, arg2: CGF.UUID) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "removeUniquePrefabByLabel(arg0: unicode, arg1: int, arg2: CGF.UUID) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.removeUniquePrefabByName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

removeUniquePrefabByName(arg0: unicode, arg1: int, arg2: CGF.UUID) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "removeUniquePrefabByName(arg0: unicode, arg1: int, arg2: CGF.UUID) -> None\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.trackGameObjectLiveEvents

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

trackGameObjectLiveEvents(trackGO: cgf::GameObject, onCreated: BW::ScriptObject = None, onActivated: BW::ScriptObject = None, onDeactivated: BW::ScriptObject = None, onRemoved: BW::ScriptObject = None, ensureCreated: bool = False) -> GenericComponents.LiveTrackerSubscriptionHandle


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "trackGameObjectLiveEvents(trackGO: cgf::GameObject, onCreated: BW::ScriptObject = None, onActivated: BW::ScriptObject = None, onDeactivated: BW::ScriptObject = None, onRemoved: BW::ScriptObject = None, ensureCreated: bool = False) -> GenericComponents.LiveTrackerSubscriptionHandle\n", 
    "kind": "native_callable"
  }
}

### GenericComponents.trackGameObjectLiveEventsFromQueue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

trackGameObjectLiveEventsFromQueue(spaceID: int, commandQueue: CGF.CommandQueue, trackGameObject: CGF.UUID, onCreated: BW::ScriptObject = None, onActivated: BW::ScriptObject = None, onDeactivated: BW::ScriptObject = None, onRemoved: BW::ScriptObject = None, ensureCreated: bool = False) -> GenericComponents.LiveTrackerSubscriptionHandle


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "trackGameObjectLiveEventsFromQueue(spaceID: int, commandQueue: CGF.CommandQueue, trackGameObject: CGF.UUID, onCreated: BW::ScriptObject = None, onActivated: BW::ScriptObject = None, onDeactivated: BW::ScriptObject = None, onRemoved: BW::ScriptObject = None, ensureCreated: bool = False) -> GenericComponents.LiveTrackerSubscriptionHandle\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- GenericComponents.AnimationTimeSyncComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.addEventReaction (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.getDuration (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.getDurationByName (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.getStateNodeName (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.isPlaying (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.isPlayingByName (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.removeEventReaction (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.reset (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.setBoolParam (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.setFloatParam (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.setIntParam (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.setTrigger (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.start (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.startLayer (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.startLayerByIndex (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.startLayerByName (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.stop (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.stopLayer (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.stopLayerByIndex (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_METHOD → GenericComponents.AnimatorComponent.stopLayerByName (Runtime class dictionary)
- GenericComponents.AnimatorComponent — DECLARES_PROPERTY → GenericComponents.AnimatorComponent.startTime (Runtime property descriptor)
- GenericComponents.AnimatorComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.AttachToTerrain — DECLARES_PROPERTY → GenericComponents.AttachToTerrain.isAttached (Runtime property descriptor)
- GenericComponents.AttachToTerrain — DECLARES_PROPERTY → GenericComponents.AttachToTerrain.overTerrainHeight (Runtime property descriptor)
- GenericComponents.AttachToTerrain — DECLARES_PROPERTY → GenericComponents.AttachToTerrain.yCutOffDistance (Runtime property descriptor)
- GenericComponents.AttachToTerrain — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.ComponentsVisibilityController — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.ControlModeStatus — DECLARES_PROPERTY → GenericComponents.ControlModeStatus.mode (Runtime property descriptor)
- GenericComponents.ControlModeStatus — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.CyclicActivatorComponent — DECLARES_PROPERTY → GenericComponents.CyclicActivatorComponent.duration (Runtime property descriptor)
- GenericComponents.CyclicActivatorComponent — DECLARES_PROPERTY → GenericComponents.CyclicActivatorComponent.loopCount (Runtime property descriptor)
- GenericComponents.CyclicActivatorComponent — DECLARES_PROPERTY → GenericComponents.CyclicActivatorComponent.startOffset (Runtime property descriptor)
- GenericComponents.CyclicActivatorComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.DeactivateGoDelayedComponent — DECLARES_METHOD → GenericComponents.DeactivateGoDelayedComponent.getScheduledTime (Runtime class dictionary)
- GenericComponents.DeactivateGoDelayedComponent — DECLARES_METHOD → GenericComponents.DeactivateGoDelayedComponent.setScheduledTime (Runtime class dictionary)
- GenericComponents.DeactivateGoDelayedComponent — DECLARES_PROPERTY → GenericComponents.DeactivateGoDelayedComponent.delay (Runtime property descriptor)
- GenericComponents.DeactivateGoDelayedComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.DecalComponentSystem — INHERITS → CGF.ISystem (Runtime class __bases__)
- GenericComponents.DecalComponent — DECLARES_METHOD → GenericComponents.DecalComponent.getStickerCount (Runtime class dictionary)
- GenericComponents.DecalComponent — DECLARES_METHOD → GenericComponents.DecalComponent.setCounterStickerValue (Runtime class dictionary)
- GenericComponents.DecalComponent — DECLARES_PROPERTY → GenericComponents.DecalComponent.partHandle (Runtime property descriptor)
- GenericComponents.DecalComponent — DECLARES_PROPERTY → GenericComponents.DecalComponent.receiver (Runtime property descriptor)
- GenericComponents.DecalComponent — DECLARES_PROPERTY → GenericComponents.DecalComponent.receiverId (Runtime property descriptor)
- GenericComponents.DecalComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.DistToTerrain — DECLARES_PROPERTY → GenericComponents.DistToTerrain.value (Runtime property descriptor)
- GenericComponents.DistToTerrain — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.DynamicDamageSticker — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.DynamicModelComponent — DECLARES_METHOD → GenericComponents.DynamicModelComponent.attachToCompound (Runtime class dictionary)
- GenericComponents.DynamicModelComponent — DECLARES_METHOD → GenericComponents.DynamicModelComponent.detachFromCompound (Runtime class dictionary)
- GenericComponents.DynamicModelComponent — DECLARES_METHOD → GenericComponents.DynamicModelComponent.getModelName (Runtime class dictionary)
- GenericComponents.DynamicModelComponent — DECLARES_METHOD → GenericComponents.DynamicModelComponent.getRootSuperModel (Runtime class dictionary)
- GenericComponents.DynamicModelComponent — DECLARES_METHOD → GenericComponents.DynamicModelComponent.setMaterialDiffuseMap (Runtime class dictionary)
- GenericComponents.DynamicModelComponent — DECLARES_METHOD → GenericComponents.DynamicModelComponent.setMaterialParameterFloat (Runtime class dictionary)
- GenericComponents.DynamicModelComponent — DECLARES_METHOD → GenericComponents.DynamicModelComponent.setMaterialParameterVector2 (Runtime class dictionary)
- GenericComponents.DynamicModelComponent — DECLARES_METHOD → GenericComponents.DynamicModelComponent.setMaterialParameterVector3 (Runtime class dictionary)
- GenericComponents.DynamicModelComponent — DECLARES_METHOD → GenericComponents.DynamicModelComponent.setMaterialParameterVector4 (Runtime class dictionary)
- GenericComponents.DynamicModelComponent — DECLARES_METHOD → GenericComponents.DynamicModelComponent.setOverlayEnabled (Runtime class dictionary)
- GenericComponents.DynamicModelComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.EHealthGradation — DECLARES_PROPERTY → GenericComponents.EHealthGradation.name (Runtime property descriptor)
- GenericComponents.EHealthGradation — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GenericComponents.FashionComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.GameObjectFollowerComponent — DECLARES_PROPERTY → GenericComponents.GameObjectFollowerComponent.target (Runtime property descriptor)
- GenericComponents.GameObjectFollowerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.GlobalTagStorage — DECLARES_METHOD → GenericComponents.GlobalTagStorage.getAllTags (Runtime class dictionary)
- GenericComponents.GlobalTagStorage — DECLARES_METHOD → GenericComponents.GlobalTagStorage.getGameObjects (Runtime class dictionary)
- GenericComponents.GlobalTagStorage — DECLARES_METHOD → GenericComponents.GlobalTagStorage.getTagsObjectsCount (Runtime class dictionary)
- GenericComponents.GlobalTagStorage — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GenericComponents.HealthGradationComponent — DECLARES_METHOD → GenericComponents.HealthGradationComponent.getHealthZone (Runtime class dictionary)
- GenericComponents.HealthGradationComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.HomingBlockerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.HomingMovementComponent — DECLARES_PROPERTY → GenericComponents.HomingMovementComponent.isTracking (Runtime property descriptor)
- GenericComponents.HomingMovementComponent — DECLARES_PROPERTY → GenericComponents.HomingMovementComponent.ownerID (Runtime property descriptor)
- GenericComponents.HomingMovementComponent — DECLARES_PROPERTY → GenericComponents.HomingMovementComponent.prevPosition (Runtime property descriptor)
- GenericComponents.HomingMovementComponent — DECLARES_PROPERTY → GenericComponents.HomingMovementComponent.target (Runtime property descriptor)
- GenericComponents.HomingMovementComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.LiveTrackerSubscriptionHandle — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GenericComponents.MatrixGetterFollowerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.MatrixProviderFollowerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.ModelComponentSystem — INHERITS → CGF.ISystem (Runtime class __bases__)
- GenericComponents.NodeFollowerComponent — DECLARES_PROPERTY → GenericComponents.NodeFollowerComponent.nodeName (Runtime property descriptor)
- GenericComponents.NodeFollowerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.ParticleComponent — DECLARES_PROPERTY → GenericComponents.ParticleComponent.emissionRate (Runtime property descriptor)
- GenericComponents.ParticleComponent — DECLARES_PROPERTY → GenericComponents.ParticleComponent.emissionSize (Runtime property descriptor)
- GenericComponents.ParticleComponent — DECLARES_PROPERTY → GenericComponents.ParticleComponent.opacity (Runtime property descriptor)
- GenericComponents.ParticleComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.PositionConstraintComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.RedirectorComponent — DECLARES_PROPERTY → GenericComponents.RedirectorComponent.redirectionTarget (Runtime property descriptor)
- GenericComponents.RedirectorComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.RemoveGoDelayedComponent — DECLARES_METHOD → GenericComponents.RemoveGoDelayedComponent.getScheduledTime (Runtime class dictionary)
- GenericComponents.RemoveGoDelayedComponent — DECLARES_METHOD → GenericComponents.RemoveGoDelayedComponent.setScheduledTime (Runtime class dictionary)
- GenericComponents.RemoveGoDelayedComponent — DECLARES_PROPERTY → GenericComponents.RemoveGoDelayedComponent.delay (Runtime property descriptor)
- GenericComponents.RemoveGoDelayedComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.SequenceEventsComponent — DECLARES_METHOD → GenericComponents.SequenceEventsComponent.addStateReaction (Runtime class dictionary)
- GenericComponents.SequenceEventsComponent — DECLARES_METHOD → GenericComponents.SequenceEventsComponent.removeReaction (Runtime class dictionary)
- GenericComponents.SequenceEventsComponent — DECLARES_PROPERTY → GenericComponents.SequenceEventsComponent.lastState (Runtime property descriptor)
- GenericComponents.SequenceEventsComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.SequenceKeyType — DECLARES_PROPERTY → GenericComponents.SequenceKeyType.name (Runtime property descriptor)
- GenericComponents.SequenceKeyType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GenericComponents.SequenceSystem — INHERITS → CGF.ISystem (Runtime class __bases__)
- GenericComponents.Sequence — DECLARES_METHOD → GenericComponents.Sequence.addPauseReaction (Runtime class dictionary)
- GenericComponents.Sequence — DECLARES_METHOD → GenericComponents.Sequence.addStartReaction (Runtime class dictionary)
- GenericComponents.Sequence — DECLARES_METHOD → GenericComponents.Sequence.addStopReaction (Runtime class dictionary)
- GenericComponents.Sequence — DECLARES_METHOD → GenericComponents.Sequence.getDurationByLayerName (Runtime class dictionary)
- GenericComponents.Sequence — DECLARES_METHOD → GenericComponents.Sequence.pause (Runtime class dictionary)
- GenericComponents.Sequence — DECLARES_METHOD → GenericComponents.Sequence.removePauseReaction (Runtime class dictionary)
- GenericComponents.Sequence — DECLARES_METHOD → GenericComponents.Sequence.removeStartReaction (Runtime class dictionary)
- GenericComponents.Sequence — DECLARES_METHOD → GenericComponents.Sequence.removeStopReaction (Runtime class dictionary)
- GenericComponents.Sequence — DECLARES_METHOD → GenericComponents.Sequence.requestLayerChange (Runtime class dictionary)
- GenericComponents.Sequence — DECLARES_METHOD → GenericComponents.Sequence.requestLayerChangeByName (Runtime class dictionary)
- GenericComponents.Sequence — DECLARES_METHOD → GenericComponents.Sequence.requestTime (Runtime class dictionary)
- GenericComponents.Sequence — DECLARES_METHOD → GenericComponents.Sequence.start (Runtime class dictionary)
- GenericComponents.Sequence — DECLARES_METHOD → GenericComponents.Sequence.stop (Runtime class dictionary)
- GenericComponents.Sequence — DECLARES_METHOD → GenericComponents.Sequence.syncSubSequences (Runtime class dictionary)
- GenericComponents.Sequence — DECLARES_PROPERTY → GenericComponents.Sequence.activeLayerIdx (Runtime property descriptor)
- GenericComponents.Sequence — DECLARES_PROPERTY → GenericComponents.Sequence.activeLayerName (Runtime property descriptor)
- GenericComponents.Sequence — DECLARES_PROPERTY → GenericComponents.Sequence.duration (Runtime property descriptor)
- GenericComponents.Sequence — DECLARES_PROPERTY → GenericComponents.Sequence.layerNames (Runtime property descriptor)
- GenericComponents.Sequence — DECLARES_PROPERTY → GenericComponents.Sequence.speed (Runtime property descriptor)
- GenericComponents.Sequence — DECLARES_PROPERTY → GenericComponents.Sequence.state (Runtime property descriptor)
- GenericComponents.Sequence — DECLARES_PROPERTY → GenericComponents.Sequence.time (Runtime property descriptor)
- GenericComponents.Sequence — DECLARES_PROPERTY → GenericComponents.Sequence.transition (Runtime property descriptor)
- GenericComponents.Sequence — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.SlotMarkerComponent — DECLARES_PROPERTY → GenericComponents.SlotMarkerComponent.slotName (Runtime property descriptor)
- GenericComponents.SlotMarkerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.SpawnByComponent — DECLARES_PROPERTY → GenericComponents.SpawnByComponent.rootGO (Runtime property descriptor)
- GenericComponents.SpawnByComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.SpawnPrefabsComponent — DECLARES_METHOD → GenericComponents.SpawnPrefabsComponent.addStandardPrefab (Runtime class dictionary)
- GenericComponents.SpawnPrefabsComponent — DECLARES_METHOD → GenericComponents.SpawnPrefabsComponent.addUniquePrefab (Runtime class dictionary)
- GenericComponents.SpawnPrefabsComponent — DECLARES_METHOD → GenericComponents.SpawnPrefabsComponent.clearStandardPrefabs (Runtime class dictionary)
- GenericComponents.SpawnPrefabsComponent — DECLARES_METHOD → GenericComponents.SpawnPrefabsComponent.clearUniquePrefabs (Runtime class dictionary)
- GenericComponents.SpawnPrefabsComponent — DECLARES_PROPERTY → GenericComponents.SpawnPrefabsComponent.standardPrefabs (Runtime property descriptor)
- GenericComponents.SpawnPrefabsComponent — DECLARES_PROPERTY → GenericComponents.SpawnPrefabsComponent.uniquePrefabs (Runtime property descriptor)
- GenericComponents.SpawnPrefabsComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.StateSwitcherComponent — DECLARES_METHOD → GenericComponents.StateSwitcherComponent.getState (Runtime class dictionary)
- GenericComponents.StateSwitcherComponent — DECLARES_METHOD → GenericComponents.StateSwitcherComponent.requestState (Runtime class dictionary)
- GenericComponents.StateSwitcherComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.StateSwitcherSystem — INHERITS → CGF.ISystem (Runtime class __bases__)
- GenericComponents.StaticDecalComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.TerrainSelectedAreaComponent — DECLARES_METHOD → GenericComponents.TerrainSelectedAreaComponent.setColor (Runtime class dictionary)
- GenericComponents.TerrainSelectedAreaComponent — DECLARES_PROPERTY → GenericComponents.TerrainSelectedAreaComponent.cutOffAngle (Runtime property descriptor)
- GenericComponents.TerrainSelectedAreaComponent — DECLARES_PROPERTY → GenericComponents.TerrainSelectedAreaComponent.cutOffDistance (Runtime property descriptor)
- GenericComponents.TerrainSelectedAreaComponent — DECLARES_PROPERTY → GenericComponents.TerrainSelectedAreaComponent.enableAccurateCollision (Runtime property descriptor)
- GenericComponents.TerrainSelectedAreaComponent — DECLARES_PROPERTY → GenericComponents.TerrainSelectedAreaComponent.enableWaterCollision (Runtime property descriptor)
- GenericComponents.TerrainSelectedAreaComponent — DECLARES_PROPERTY → GenericComponents.TerrainSelectedAreaComponent.enableYCutOff (Runtime property descriptor)
- GenericComponents.TerrainSelectedAreaComponent — DECLARES_PROPERTY → GenericComponents.TerrainSelectedAreaComponent.maxHeight (Runtime property descriptor)
- GenericComponents.TerrainSelectedAreaComponent — DECLARES_PROPERTY → GenericComponents.TerrainSelectedAreaComponent.minHeight (Runtime property descriptor)
- GenericComponents.TerrainSelectedAreaComponent — DECLARES_PROPERTY → GenericComponents.TerrainSelectedAreaComponent.size (Runtime property descriptor)
- GenericComponents.TerrainSelectedAreaComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.TimedActivatedComponent — DECLARES_PROPERTY → GenericComponents.TimedActivatedComponent.endTime (Runtime property descriptor)
- GenericComponents.TimedActivatedComponent — DECLARES_PROPERTY → GenericComponents.TimedActivatedComponent.serverEnd (Runtime property descriptor)
- GenericComponents.TimedActivatedComponent — DECLARES_PROPERTY → GenericComponents.TimedActivatedComponent.serverEndTime (Runtime property descriptor)
- GenericComponents.TimedActivatedComponent — DECLARES_PROPERTY → GenericComponents.TimedActivatedComponent.serverStart (Runtime property descriptor)
- GenericComponents.TimedActivatedComponent — DECLARES_PROPERTY → GenericComponents.TimedActivatedComponent.serverStartTime (Runtime property descriptor)
- GenericComponents.TimedActivatedComponent — DECLARES_PROPERTY → GenericComponents.TimedActivatedComponent.startTime (Runtime property descriptor)
- GenericComponents.TimedActivatedComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.TrajectoryMoverComponent — DECLARES_METHOD → GenericComponents.TrajectoryMoverComponent.pause (Runtime class dictionary)
- GenericComponents.TrajectoryMoverComponent — DECLARES_METHOD → GenericComponents.TrajectoryMoverComponent.reset (Runtime class dictionary)
- GenericComponents.TrajectoryMoverComponent — DECLARES_METHOD → GenericComponents.TrajectoryMoverComponent.resume (Runtime class dictionary)
- GenericComponents.TrajectoryMoverComponent — DECLARES_METHOD → GenericComponents.TrajectoryMoverComponent.start (Runtime class dictionary)
- GenericComponents.TrajectoryMoverComponent — DECLARES_METHOD → GenericComponents.TrajectoryMoverComponent.stop (Runtime class dictionary)
- GenericComponents.TrajectoryMoverComponent — DECLARES_PROPERTY → GenericComponents.TrajectoryMoverComponent.currentCurveTime (Runtime property descriptor)
- GenericComponents.TrajectoryMoverComponent — DECLARES_PROPERTY → GenericComponents.TrajectoryMoverComponent.isPlaying (Runtime property descriptor)
- GenericComponents.TrajectoryMoverComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.TrajectoryTimeSyncComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.UniquePrefabStatus — DECLARES_PROPERTY → GenericComponents.UniquePrefabStatus.name (Runtime property descriptor)
- GenericComponents.UniquePrefabStatus — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GenericComponents.VSEComponent — DECLARES_METHOD → GenericComponents.VSEComponent.setInputParameter (Runtime class dictionary)
- GenericComponents.VSEComponent — DECLARES_METHOD → GenericComponents.VSEComponent.setOptionalInputParam (Runtime class dictionary)
- GenericComponents.VSEComponent — DECLARES_METHOD → GenericComponents.VSEComponent.setVariables (Runtime class dictionary)
- GenericComponents.VSEComponent — DECLARES_METHOD → GenericComponents.VSEComponent.start (Runtime class dictionary)
- GenericComponents.VSEComponent — DECLARES_METHOD → GenericComponents.VSEComponent.stop (Runtime class dictionary)
- GenericComponents.VSEComponent — DECLARES_METHOD → GenericComponents.VSEComponent.triggerEvent (Runtime class dictionary)
- GenericComponents.VSEComponent — DECLARES_PROPERTY → GenericComponents.VSEComponent.context (Runtime property descriptor)
- GenericComponents.VSEComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.VSEParameterComponent — DECLARES_PROPERTY → GenericComponents.VSEParameterComponent.context (Runtime property descriptor)
- GenericComponents.VSEParameterComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.VisibilityTunnelVehicleMarkerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GenericComponents.VseComponentSystem — INHERITS → CGF.ISystem (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:45Z | runtime_introspection | Read-only REPL inventory: 192 symbols and 179 relationships.

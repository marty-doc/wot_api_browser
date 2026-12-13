# HangarVehicle runtime API

- Module: HangarVehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:13Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### HangarVehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CameraDistanceModes", 
    "CameraMovementStates", 
    "ClientSelectableCameraObject", 
    "ClientSelectableCameraVehicle", 
    "EVENT_BUS_SCOPE", 
    "HangarVehicle", 
    "IHangarSpace", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus"
  ]
}

### HangarVehicle.CameraDistanceModes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CUSTOM", 
    "DEFAULT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### HangarVehicle.CameraMovementStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### HangarVehicle.ClientSelectableCameraObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

### HangarVehicle.ClientSelectableCameraObject.deselectAll

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraObject"
}

### HangarVehicle.ClientSelectableCameraObject.onDeselect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraObject"
}

### HangarVehicle.ClientSelectableCameraObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraObject"
}

### HangarVehicle.ClientSelectableCameraObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraObject"
}

### HangarVehicle.ClientSelectableCameraObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraObject"
}

### HangarVehicle.ClientSelectableCameraObject.onSelect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraObject"
}

### HangarVehicle.ClientSelectableCameraObject.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraObject"
}

### HangarVehicle.ClientSelectableCameraObject.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HangarVehicle.ClientSelectableCameraObject"
}

### HangarVehicle.ClientSelectableCameraObject.switchCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraObject"
}

### HangarVehicle.ClientSelectableCameraVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_ClientSelectableCameraVehicle__createFakeShadow", 
    "_ClientSelectableCameraVehicle__descriptorRequiresRecreate", 
    "_ClientSelectableCameraVehicle__isHighlightable", 
    "_ClientSelectableCameraVehicle__restoreTransform", 
    "_ClientSelectableCameraVehicle__setFakeShadowModelTransform", 
    "_ClientSelectableCameraVehicle__setVehicleModelTransformImpl", 
    "_ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance", 
    "_addEdgeDetect", 
    "_createAppearance", 
    "_delEdgeDetect", 
    "_getModelHeight", 
    "_onVehicleLoaded", 
    "_onVehicleRefreshed", 
    "_resetVehicleModelTransform", 
    "_setVehicleModelTransform", 
    "appearance", 
    "isVehicleLoaded", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "prerequisites", 
    "recreateVehicle", 
    "removeVehicle", 
    "setSelectable", 
    "updateVehicleCustomization", 
    "updateVehicleDescriptor"
  ], 
  "bases": [
    "ClientSelectableCameraObject.ClientSelectableCameraObject"
  ]
}

### HangarVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__createFakeShadow

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__descriptorRequiresRecreate

- Kind: method
- Signature: (self, desc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__isHighlightable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__restoreTransform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setFakeShadowModelTransform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setVehicleModelTransformImpl

- Kind: method
- Signature: (self, targetPos, rotateYPR, shadowModelYOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle._addEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle._createAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle._delEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle._getModelHeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle._onVehicleLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle._onVehicleRefreshed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle._resetVehicleModelTransform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle._setVehicleModelTransform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle.appearance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle.isVehicleLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle.recreateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle.setSelectable

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle.updateVehicleCustomization

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.ClientSelectableCameraVehicle.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.ClientSelectableCameraVehicle"
}

### HangarVehicle.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### HangarVehicle.HangarVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_HangarVehicle__changeVehicleModelTransform", 
    "_HangarVehicle__onSpaceCreated", 
    "_HangarVehicle__resetVehicleModelTransform", 
    "_setStartValues", 
    "hangarSpace", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick"
  ], 
  "bases": [
    "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
  ]
}

### HangarVehicle.HangarVehicle._HangarVehicle__changeVehicleModelTransform

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.HangarVehicle"
}

### HangarVehicle.HangarVehicle._HangarVehicle__onSpaceCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.HangarVehicle"
}

### HangarVehicle.HangarVehicle._HangarVehicle__resetVehicleModelTransform

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.HangarVehicle"
}

### HangarVehicle.HangarVehicle._setStartValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.HangarVehicle"
}

### HangarVehicle.HangarVehicle.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.HangarVehicle"
}

### HangarVehicle.HangarVehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.HangarVehicle"
}

### HangarVehicle.HangarVehicle.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.HangarVehicle"
}

### HangarVehicle.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### HangarVehicle.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HangarVehicle.IHangarSpace"
}

### HangarVehicle.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HangarVehicle.IHangarSpace"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- HangarVehicle.CameraDistanceModes — INHERITS → enum.Enum (Runtime class __bases__)
- HangarVehicle.CameraMovementStates — INHERITS → __builtin__.object (Runtime class __bases__)
- HangarVehicle.ClientSelectableCameraObject — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraObject — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraObject — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraObject — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraObject — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraObject — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraObject — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraObject.setState (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraObject — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraObject — DECLARES_PROPERTY → HangarVehicle.ClientSelectableCameraObject.state (Runtime property descriptor)
- HangarVehicle.ClientSelectableCameraObject — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__createFakeShadow (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__descriptorRequiresRecreate (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__isHighlightable (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__restoreTransform (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setFakeShadowModelTransform (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setVehicleModelTransformImpl (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle._addEdgeDetect (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle._createAppearance (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle._delEdgeDetect (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle._getModelHeight (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle._onVehicleLoaded (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle._onVehicleRefreshed (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle._resetVehicleModelTransform (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle._setVehicleModelTransform (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle.onEnterWorld (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle.onLeaveWorld (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle.prerequisites (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle.recreateVehicle (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle.removeVehicle (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle.setSelectable (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle.updateVehicleCustomization (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → HangarVehicle.ClientSelectableCameraVehicle.updateVehicleDescriptor (Runtime class dictionary)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_PROPERTY → HangarVehicle.ClientSelectableCameraVehicle.appearance (Runtime property descriptor)
- HangarVehicle.ClientSelectableCameraVehicle — DECLARES_PROPERTY → HangarVehicle.ClientSelectableCameraVehicle.isVehicleLoaded (Runtime property descriptor)
- HangarVehicle.ClientSelectableCameraVehicle — INHERITS → ClientSelectableCameraObject.ClientSelectableCameraObject (Runtime class __bases__)
- HangarVehicle.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- HangarVehicle.HangarVehicle — DECLARES_METHOD → HangarVehicle.HangarVehicle._HangarVehicle__changeVehicleModelTransform (Runtime class dictionary)
- HangarVehicle.HangarVehicle — DECLARES_METHOD → HangarVehicle.HangarVehicle._HangarVehicle__onSpaceCreated (Runtime class dictionary)
- HangarVehicle.HangarVehicle — DECLARES_METHOD → HangarVehicle.HangarVehicle._HangarVehicle__resetVehicleModelTransform (Runtime class dictionary)
- HangarVehicle.HangarVehicle — DECLARES_METHOD → HangarVehicle.HangarVehicle._setStartValues (Runtime class dictionary)
- HangarVehicle.HangarVehicle — DECLARES_METHOD → HangarVehicle.HangarVehicle.onEnterWorld (Runtime class dictionary)
- HangarVehicle.HangarVehicle — DECLARES_METHOD → HangarVehicle.HangarVehicle.onLeaveWorld (Runtime class dictionary)
- HangarVehicle.HangarVehicle — DECLARES_METHOD → HangarVehicle.HangarVehicle.onMouseClick (Runtime class dictionary)
- HangarVehicle.HangarVehicle — INHERITS → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle (Runtime class __bases__)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.destroy (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.getAnchorParams (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.init (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.refreshSpace (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.removeVehicle (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.spaceLoading (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.updateVehicle (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_METHOD → HangarVehicle.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- HangarVehicle.IHangarSpace — DECLARES_PROPERTY → HangarVehicle.IHangarSpace.inited (Runtime property descriptor)
- HangarVehicle.IHangarSpace — DECLARES_PROPERTY → HangarVehicle.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- HangarVehicle.IHangarSpace — DECLARES_PROPERTY → HangarVehicle.IHangarSpace.isModelLoaded (Runtime property descriptor)
- HangarVehicle.IHangarSpace — DECLARES_PROPERTY → HangarVehicle.IHangarSpace.isPremium (Runtime property descriptor)
- HangarVehicle.IHangarSpace — DECLARES_PROPERTY → HangarVehicle.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- HangarVehicle.IHangarSpace — DECLARES_PROPERTY → HangarVehicle.IHangarSpace.space (Runtime property descriptor)
- HangarVehicle.IHangarSpace — DECLARES_PROPERTY → HangarVehicle.IHangarSpace.spaceID (Runtime property descriptor)
- HangarVehicle.IHangarSpace — DECLARES_PROPERTY → HangarVehicle.IHangarSpace.spaceInited (Runtime property descriptor)
- HangarVehicle.IHangarSpace — DECLARES_PROPERTY → HangarVehicle.IHangarSpace.spacePath (Runtime property descriptor)
- HangarVehicle.IHangarSpace — DECLARES_PROPERTY → HangarVehicle.IHangarSpace.videoCameraController (Runtime property descriptor)
- HangarVehicle.IHangarSpace — DECLARES_PROPERTY → HangarVehicle.IHangarSpace.visibilityMask (Runtime property descriptor)
- HangarVehicle.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- HangarVehicle — IMPORTS → gui.shared.events (Runtime module namespace reference)
- HangarVehicle — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:13Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 81 relationships.

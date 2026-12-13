# ClientSelectableCameraObject runtime API

- Module: ClientSelectableCameraObject
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:34Z
- Symbols: 99
- Resources: 0

## Runtime symbols

### ClientSelectableCameraObject

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CGF", 
    "CameraMovementStates", 
    "CameraRelatedEvents", 
    "ClientSelectableCameraObject", 
    "ClientSelectableObject", 
    "EVENT_BUS_SCOPE", 
    "HangarCameraSystem", 
    "IHangarSpace", 
    "absolute_import", 
    "dependency", 
    "g_eventBus"
  ]
}

### ClientSelectableCameraObject.CameraMovementStates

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

### ClientSelectableCameraObject.CameraRelatedEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### ClientSelectableCameraObject.ClientSelectableCameraObject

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

### ClientSelectableCameraObject.ClientSelectableCameraObject.deselectAll

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableCameraObject"
}

### ClientSelectableCameraObject.ClientSelectableCameraObject.onDeselect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableCameraObject"
}

### ClientSelectableCameraObject.ClientSelectableCameraObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableCameraObject"
}

### ClientSelectableCameraObject.ClientSelectableCameraObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableCameraObject"
}

### ClientSelectableCameraObject.ClientSelectableCameraObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableCameraObject"
}

### ClientSelectableCameraObject.ClientSelectableCameraObject.onSelect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableCameraObject"
}

### ClientSelectableCameraObject.ClientSelectableCameraObject.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableCameraObject"
}

### ClientSelectableCameraObject.ClientSelectableCameraObject.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.ClientSelectableCameraObject"
}

### ClientSelectableCameraObject.ClientSelectableCameraObject.switchCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableCameraObject"
}

### ClientSelectableCameraObject.ClientSelectableObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_addEdgeDetect", 
    "_delEdgeDetect", 
    "_getCollisionModelsPrereqs", 
    "_getModelHeight", 
    "enabled", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onMouseDown", 
    "onMouseUp", 
    "prerequisites", 
    "setEnable", 
    "setHighlight"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "hangar_selectable_objects.interfaces.ISelectableObject"
  ]
}

### ClientSelectableCameraObject.ClientSelectableObject._addEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

### ClientSelectableCameraObject.ClientSelectableObject._delEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

### ClientSelectableCameraObject.ClientSelectableObject._getCollisionModelsPrereqs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

### ClientSelectableCameraObject.ClientSelectableObject._getModelHeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

### ClientSelectableCameraObject.ClientSelectableObject.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

### ClientSelectableCameraObject.ClientSelectableObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

### ClientSelectableCameraObject.ClientSelectableObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

### ClientSelectableCameraObject.ClientSelectableObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

### ClientSelectableCameraObject.ClientSelectableObject.onMouseDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

### ClientSelectableCameraObject.ClientSelectableObject.onMouseUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

### ClientSelectableCameraObject.ClientSelectableObject.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

### ClientSelectableCameraObject.ClientSelectableObject.setEnable

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

### ClientSelectableCameraObject.ClientSelectableObject.setHighlight

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

### ClientSelectableCameraObject.EVENT_BUS_SCOPE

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

### ClientSelectableCameraObject.HangarCameraSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "ActiveCameraAccess", 
    "ActiveCameraIterate", 
    "CameraAccess", 
    "CameraActivated", 
    "CameraFlightAccess", 
    "CameraIterate", 
    "DofAccess", 
    "FlyByAccess", 
    "FovAccess", 
    "IdleAccess", 
    "OrbitAccess", 
    "OrbitActivated", 
    "OrbitIterate", 
    "ParallaxAccess", 
    "Reactions", 
    "ShiftAccess", 
    "TransformAccess", 
    "VehicleToCameraAlignmentAccess", 
    "_HangarCameraSystem__activateDOF", 
    "_HangarCameraSystem__calculateDynamicFov", 
    "_HangarCameraSystem__deactivateCameraComponents", 
    "_HangarCameraSystem__handleLobbyViewMouseEvent", 
    "_HangarCameraSystem__interpolateDOF", 
    "_HangarCameraSystem__interpolateFOV", 
    "_HangarCameraSystem__normaliseAngle", 
    "_HangarCameraSystem__onCameraSwitched", 
    "_HangarCameraSystem__onFlybyFinished", 
    "_HangarCameraSystem__onSetFovSetting", 
    "_HangarCameraSystem__setCameraShift", 
    "_HangarCameraSystem__setupCamera", 
    "_HangarCameraSystem__setupFlightParams", 
    "_HangarCameraSystem__startFlight", 
    "_HangarCameraSystem__switchByCameraName", 
    "_hangarSpace", 
    "_settingsCore", 
    "activateCamera", 
    "activateCameraFlyby", 
    "cameraExists", 
    "deactivateCameraFlyby", 
    "enableMovementByMouse", 
    "enablePlatoonMode", 
    "findCameraGameObjectByName", 
    "getCameraFlyBy", 
    "getCurrentCameraName", 
    "isCameraAdded", 
    "isCameraSwitching", 
    "moveCamera", 
    "onCameraAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onOrbitCameraActivated", 
    "resetCameraTarget", 
    "setDOFParams", 
    "setMinDist", 
    "switchByCameraName", 
    "switchToTank", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__activateDOF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Kind: method
- Signature: (self, angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Kind: method
- Signature: (self, shiftComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__setupCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Kind: method
- Signature: (self, gameObject, prevCameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__startFlight

- Kind: method
- Signature: (self, prevMatrix, targetMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.activateCamera

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.activateCameraFlyby

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.cameraExists

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.deactivateCameraFlyby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.enableMovementByMouse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.enablePlatoonMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.findCameraGameObjectByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.getCameraFlyBy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.getCurrentCameraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.isCameraAdded

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.isCameraSwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.moveCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.onCameraAdded

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.onOrbitCameraActivated

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.resetCameraTarget

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.setDOFParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.setMinDist

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.switchToTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.HangarCameraSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

### ClientSelectableCameraObject.IHangarSpace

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

### ClientSelectableCameraObject.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

### ClientSelectableCameraObject.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ClientSelectableCameraObject.CameraMovementStates — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientSelectableCameraObject.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- ClientSelectableCameraObject.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableCameraObject.setState (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableCameraObject — DECLARES_PROPERTY → ClientSelectableCameraObject.ClientSelectableCameraObject.state (Runtime property descriptor)
- ClientSelectableCameraObject.ClientSelectableCameraObject — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- ClientSelectableCameraObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableObject._addEdgeDetect (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableObject._delEdgeDetect (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableObject._getCollisionModelsPrereqs (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableObject._getModelHeight (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableObject.onEnterWorld (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableObject.onLeaveWorld (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableObject.onMouseClick (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableObject.onMouseDown (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableObject.onMouseUp (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableObject.prerequisites (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableObject.setEnable (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject — DECLARES_METHOD → ClientSelectableCameraObject.ClientSelectableObject.setHighlight (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject — DECLARES_PROPERTY → ClientSelectableCameraObject.ClientSelectableObject.enabled (Runtime property descriptor)
- ClientSelectableCameraObject.ClientSelectableObject — INHERITS → BigWorld.Entity (Runtime class __bases__)
- ClientSelectableCameraObject.ClientSelectableObject — INHERITS → hangar_selectable_objects.interfaces.ISelectableObject (Runtime class __bases__)
- ClientSelectableCameraObject.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.activateCamera (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.cameraExists (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.moveCamera (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.setMinDist (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.switchToTank (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.tick (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — DECLARES_METHOD → ClientSelectableCameraObject.HangarCameraSystem.update (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem — INHERITS → CGF.System (Runtime class __bases__)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.destroy (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.getAnchorParams (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.init (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.refreshSpace (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.removeVehicle (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.spaceLoading (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.updateVehicle (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_METHOD → ClientSelectableCameraObject.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_PROPERTY → ClientSelectableCameraObject.IHangarSpace.inited (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_PROPERTY → ClientSelectableCameraObject.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_PROPERTY → ClientSelectableCameraObject.IHangarSpace.isModelLoaded (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_PROPERTY → ClientSelectableCameraObject.IHangarSpace.isPremium (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_PROPERTY → ClientSelectableCameraObject.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_PROPERTY → ClientSelectableCameraObject.IHangarSpace.space (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_PROPERTY → ClientSelectableCameraObject.IHangarSpace.spaceID (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_PROPERTY → ClientSelectableCameraObject.IHangarSpace.spaceInited (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_PROPERTY → ClientSelectableCameraObject.IHangarSpace.spacePath (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_PROPERTY → ClientSelectableCameraObject.IHangarSpace.videoCameraController (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace — DECLARES_PROPERTY → ClientSelectableCameraObject.IHangarSpace.visibilityMask (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientSelectableCameraObject — IMPORTS → CGF (Runtime module namespace reference)
- ClientSelectableCameraObject — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:34Z | runtime_introspection | Read-only REPL inventory: 99 symbols and 101 relationships.

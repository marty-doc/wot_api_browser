# comp7.gui.impl.lobby.meta_view.rotatable_view_helper runtime API

- Module: comp7.gui.impl.lobby.meta_view.rotatable_view_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:04Z
- Symbols: 94
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CGF", 
    "CameraRelatedEvents", 
    "ClientSelectableCameraObject", 
    "Comp7Cameras", 
    "EVENT_BUS_SCOPE", 
    "Enum", 
    "HangarCameraSystem", 
    "IHangarSpace", 
    "RotatableViewHelper", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus"
  ]
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.CameraRelatedEvents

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

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject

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

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.deselectAll

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onDeselect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onSelect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.switchCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Comp7Cameras

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DEFAULT", 
    "PRE_FLYBY", 
    "PURCHASE", 
    "SHOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.EVENT_BUS_SCOPE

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

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Enum"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem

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

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__activateDOF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Kind: method
- Signature: (self, angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Kind: method
- Signature: (self, shiftComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__setupCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Kind: method
- Signature: (self, gameObject, prevCameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__startFlight

- Kind: method
- Signature: (self, prevMatrix, targetMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.activateCamera

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.activateCameraFlyby

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.cameraExists

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.deactivateCameraFlyby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.enableMovementByMouse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.enablePlatoonMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.findCameraGameObjectByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.getCameraFlyBy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.getCurrentCameraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.isCameraAdded

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.isCameraSwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.moveCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.onCameraAdded

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.onOrbitCameraActivated

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.resetCameraTarget

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.setDOFParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.setMinDist

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.switchToTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace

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

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_RotatableViewHelper__hangarSpace", 
    "_RotatableViewHelper__onMouseOver3dScene", 
    "_RotatableViewHelper__onMoveSpace", 
    "getCameraEvents", 
    "getCameraManager", 
    "resetCamera", 
    "switchCamera"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper._RotatableViewHelper__onMouseOver3dScene

- Kind: method
- Signature: (args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper._RotatableViewHelper__onMoveSpace

- Kind: method
- Signature: (args=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper.getCameraEvents

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper.getCameraManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper.resetCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper.switchCamera

- Kind: method
- Signature: (self, cameraName, instantly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.setState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.state (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Comp7Cameras — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Enum — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Enum._convert (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.activateCamera (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.cameraExists (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.moveCamera (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.setMinDist (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.switchToTank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.tick (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.update (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem — INHERITS → CGF.System (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.destroy (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.getAnchorParams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.refreshSpace (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.removeVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.spaceLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updateVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.inited (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.isModelLoaded (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.isPremium (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.space (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.spaceID (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.spaceInited (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.spacePath (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.videoCameraController (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — DECLARES_PROPERTY → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.visibilityMask (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper._RotatableViewHelper__onMouseOver3dScene (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper._RotatableViewHelper__onMoveSpace (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper.getCameraEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper.getCameraManager (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper.resetCamera (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper — DECLARES_METHOD → comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper.switchCamera (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper — IMPORTS → CGF (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper — IMPORTS → gui.shared.events (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:04Z | runtime_introspection | Read-only REPL inventory: 94 symbols and 96 relationships.

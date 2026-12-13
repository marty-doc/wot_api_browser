# gui.impl.lobby.pet_system.states runtime API

- Module: gui.impl.lobby.pet_system.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T23:01:18Z
- Symbols: 177
- Resources: 0

## Runtime symbols

### gui.impl.lobby.pet_system.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "CGF", 
    "CameraMover", 
    "Event", 
    "EventsHandler", 
    "HangarCameraSystem", 
    "IFadingController", 
    "IHangarSpace", 
    "IPetSystemController", 
    "LobbyStateDescription", 
    "PET_CAMERA_NAME", 
    "PetEventFullscreenWindowState", 
    "PetStorageObserver", 
    "PetStorageState", 
    "PostBattleResultsEntryState", 
    "R", 
    "SFViewLobbyState", 
    "SmoothCameraMover", 
    "StateFlags", 
    "StateIdsObserver", 
    "SubScopeSubLayerState", 
    "SubhangarStateGroupConfig", 
    "SubhangarStateGroupConfigProvider", 
    "SubhangarStateGroups", 
    "TransitionType", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "WindowLayer", 
    "backport", 
    "dependency", 
    "registerStates", 
    "registerTransitions", 
    "showHangar", 
    "showPetInfoPage", 
    "typing", 
    "wg_async"
  ]
}

### gui.impl.lobby.pet_system.states.CameraMover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "moveCamera", 
    "moveCameraFailed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.states.CameraMover.moveCamera

- Kind: method
- Signature: (self, cameraManager, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.CameraMover"
}

### gui.impl.lobby.pet_system.states.CameraMover.moveCameraFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.CameraMover"
}

### gui.impl.lobby.pet_system.states.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.impl.lobby.pet_system.states.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.Event"
}

### gui.impl.lobby.pet_system.states.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.states.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.EventsHandler"
}

### gui.impl.lobby.pet_system.states.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.EventsHandler"
}

### gui.impl.lobby.pet_system.states.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.EventsHandler"
}

### gui.impl.lobby.pet_system.states.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.EventsHandler"
}

### gui.impl.lobby.pet_system.states.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.EventsHandler"
}

### gui.impl.lobby.pet_system.states.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.EventsHandler"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem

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

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__activateDOF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Kind: method
- Signature: (self, angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Kind: method
- Signature: (self, shiftComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__setupCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Kind: method
- Signature: (self, gameObject, prevCameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__startFlight

- Kind: method
- Signature: (self, prevMatrix, targetMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.activateCamera

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.activateCameraFlyby

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.cameraExists

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.deactivateCameraFlyby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.enableMovementByMouse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.enablePlatoonMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.findCameraGameObjectByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.getCameraFlyBy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.getCurrentCameraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.isCameraAdded

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.isCameraSwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.moveCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.onCameraAdded

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.onOrbitCameraActivated

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.resetCameraTarget

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.setDOFParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.setMinDist

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.switchToTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.HangarCameraSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

### gui.impl.lobby.pet_system.states.IFadingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "hide", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.pet_system.states.IFadingController.hide

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IFadingController"
}

### gui.impl.lobby.pet_system.states.IFadingController.show

- Kind: method
- Signature: (self, layerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IFadingController"
}

### gui.impl.lobby.pet_system.states.IHangarSpace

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

### gui.impl.lobby.pet_system.states.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

### gui.impl.lobby.pet_system.states.IPetSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "haveActivePromotion", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "onStorageEntered", 
    "onStorageExited", 
    "onUpdateActivePet", 
    "onUpdateAppliedBonus", 
    "onUpdateCanInteractInHangar", 
    "onUpdateEventData", 
    "onUpdatePrefab", 
    "onUpdateSynergy", 
    "onUpdateUnlockedPetsIDs", 
    "petInHangar", 
    "petProxy", 
    "requester", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "sendFirstClick", 
    "showEventView", 
    "storageProxy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.pet_system.states.IPetSystemController.addPetDev

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.buyPet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.canInteractInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.changePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.checkBonusCapsForPetBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.commandSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.getActiveEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.getActivePet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.getAvailableBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.getAvailableNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.getBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.getGeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.getPetEventConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.getPetIDInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.getPetSynergyConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.getPetsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.getPetsPromoConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.getUnlockedAndPromoPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.getUnlockedPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.haveActivePromotion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.isFirstClickEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.isInEventFullscreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.isInStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.isPetInHangarPromoting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.onStorageEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.onStorageExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.petInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.petProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.selectActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.selectPetName

- Kind: method
- Signature: (self, petID, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.selectPetStateBehavior

- Kind: method
- Signature: (self, stateBehavior)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.sendFirstClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.showEventView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.IPetSystemController.storageProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

### gui.impl.lobby.pet_system.states.LobbyStateDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.states.PET_CAMERA_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_PetEventFullscreenWindowState__onSpaceChanged", 
    "_PetEventFullscreenWindowState__switchCamera", 
    "_getEvents", 
    "_onEntered", 
    "_onExited", 
    "addNavigationTransition", 
    "fadeManager", 
    "hangarSpace", 
    "petController"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._PetEventFullscreenWindowState__onSpaceChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState"
}

### gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._PetEventFullscreenWindowState__switchCamera

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState"
}

### gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState"
}

### gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState"
}

### gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState"
}

### gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState.addNavigationTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState"
}

### gui.impl.lobby.pet_system.states.PetStorageObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.StateIdsObserver"
  ]
}

### gui.impl.lobby.pet_system.states.PetStorageObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageObserver"
}

### gui.impl.lobby.pet_system.states.PetStorageObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageObserver"
}

### gui.impl.lobby.pet_system.states.PetStorageObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageObserver"
}

### gui.impl.lobby.pet_system.states.PetStorageState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_PetStorageState__hangarSpace", 
    "_PetStorageState__onSpaceChanged", 
    "_PetStorageState__petController", 
    "_getEvents", 
    "_onEntered", 
    "_onExited", 
    "compareParams", 
    "getNavigationDescription", 
    "getSubhangarStateGroupConfig", 
    "goTo"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "helpers.events_handler.EventsHandler", 
    "gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider"
  ]
}

### gui.impl.lobby.pet_system.states.PetStorageState._PetStorageState__onSpaceChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageState"
}

### gui.impl.lobby.pet_system.states.PetStorageState._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageState"
}

### gui.impl.lobby.pet_system.states.PetStorageState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageState"
}

### gui.impl.lobby.pet_system.states.PetStorageState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageState"
}

### gui.impl.lobby.pet_system.states.PetStorageState.compareParams

- Kind: method
- Signature: (self, params, otherParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageState"
}

### gui.impl.lobby.pet_system.states.PetStorageState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageState"
}

### gui.impl.lobby.pet_system.states.PetStorageState.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageState"
}

### gui.impl.lobby.pet_system.states.PetStorageState.goTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageState"
}

### gui.impl.lobby.pet_system.states.PostBattleResultsEntryState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
  ]
}

### gui.impl.lobby.pet_system.states.PostBattleResultsEntryState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PostBattleResultsEntryState"
}

### gui.impl.lobby.pet_system.states.PostBattleResultsEntryState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.PostBattleResultsEntryState"
}

### gui.impl.lobby.pet_system.states.SFViewLobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.pet_system.states.SFViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.SFViewLobbyState"
}

### gui.impl.lobby.pet_system.states.SFViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.SFViewLobbyState"
}

### gui.impl.lobby.pet_system.states.SmoothCameraMover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "moveCamera"
  ], 
  "bases": [
    "gui.subhangar.subhangar_state_groups.CameraMover"
  ]
}

### gui.impl.lobby.pet_system.states.SmoothCameraMover.moveCamera

- Kind: method
- Signature: (self, cameraManager, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.SmoothCameraMover"
}

### gui.impl.lobby.pet_system.states.StateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.states.StateIdsObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_stateIDs", 
    "getStateIDs", 
    "isObservingState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.impl.lobby.pet_system.states.StateIdsObserver.getStateIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.StateIdsObserver"
}

### gui.impl.lobby.pet_system.states.StateIdsObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.StateIdsObserver"
}

### gui.impl.lobby.pet_system.states.SubScopeSubLayerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.pet_system.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.SubScopeSubLayerState"
}

### gui.impl.lobby.pet_system.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.SubScopeSubLayerState"
}

### gui.impl.lobby.pet_system.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.SubScopeSubLayerState"
}

### gui.impl.lobby.pet_system.states.SubhangarStateGroupConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.states.SubhangarStateGroupConfigProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.states.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.states.SubhangarStateGroupConfigProvider"
}

### gui.impl.lobby.pet_system.states.SubhangarStateGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "Comp7PostBattleCommon", 
    "Comp7PostBattleDefeat", 
    "Comp7PostBattleLarge", 
    "Comp7PostBattleMedium", 
    "Comp7PostBattleSmall", 
    "Comp7PostBattleVictory", 
    "Customization", 
    "PersonalMissions", 
    "PetDenStorage", 
    "PostBattleCommon", 
    "PostBattleDefeat", 
    "PostBattleLarge", 
    "PostBattleMedium", 
    "PostBattleSmall", 
    "PostBattleVictory", 
    "VehicleHub", 
    "VehicleHubArmorLargeTank", 
    "VehicleHubArmorMediumTank", 
    "VehicleHubArmorSmallTank", 
    "VehicleHubModulesLargeTank", 
    "VehicleHubModulesMediumTank", 
    "VehicleHubModulesSmallTank", 
    "VehicleHubOverviewLargeTank", 
    "VehicleHubOverviewMediumTank", 
    "VehicleHubOverviewSmallTank", 
    "VehicleHubStatsLargeTank", 
    "VehicleHubStatsMediumTank", 
    "VehicleHubStatsSmallTank", 
    "VehicleHubUpgradesLargeTank", 
    "VehicleHubUpgradesMediumTank", 
    "VehicleHubUpgradesSmallTank", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.pet_system.states.TransitionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.pet_system.states.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.impl.lobby.pet_system.states.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.impl.lobby.pet_system.states.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.pet_system.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.pet_system.states.registerTransitions

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.pet_system.states.showHangar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.pet_system.states.showPetInfoPage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.pet_system.states.wg_async

- Kind: function
- Signature: (func)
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

- gui.impl.lobby.pet_system.states.CameraMover — DECLARES_METHOD → gui.impl.lobby.pet_system.states.CameraMover.moveCamera (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.CameraMover — DECLARES_METHOD → gui.impl.lobby.pet_system.states.CameraMover.moveCameraFailed (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.CameraMover — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.EventsHandler — DECLARES_METHOD → gui.impl.lobby.pet_system.states.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.EventsHandler — DECLARES_METHOD → gui.impl.lobby.pet_system.states.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.EventsHandler — DECLARES_METHOD → gui.impl.lobby.pet_system.states.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.EventsHandler — DECLARES_METHOD → gui.impl.lobby.pet_system.states.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.EventsHandler — DECLARES_METHOD → gui.impl.lobby.pet_system.states.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.EventsHandler — DECLARES_METHOD → gui.impl.lobby.pet_system.states.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.Event — DECLARES_METHOD → gui.impl.lobby.pet_system.states.Event.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.activateCamera (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.cameraExists (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.moveCamera (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.setMinDist (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.switchToTank (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.tick (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.pet_system.states.HangarCameraSystem.update (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem — INHERITS → CGF.System (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.IFadingController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IFadingController.hide (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IFadingController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IFadingController.show (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IFadingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.buyPet (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.changePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_METHOD → gui.impl.lobby.pet_system.states.IPetSystemController.showEventView (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IPetSystemController.commandSender (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IPetSystemController.petProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IPetSystemController.requester (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IPetSystemController — DECLARES_PROPERTY → gui.impl.lobby.pet_system.states.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IPetSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._PetEventFullscreenWindowState__onSpaceChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._PetEventFullscreenWindowState__switchCamera (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._getEvents (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._onEntered (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._onExited (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.PetStorageObserver — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PetStorageObserver.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageObserver — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PetStorageObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageObserver — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PetStorageObserver.onExitState (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageObserver — INHERITS → frameworks_common.state_machine.observers.StateIdsObserver (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.PetStorageState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PetStorageState._PetStorageState__onSpaceChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PetStorageState._getEvents (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PetStorageState._onEntered (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PetStorageState._onExited (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PetStorageState.compareParams (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PetStorageState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PetStorageState.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PetStorageState.goTo (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.PetStorageState — INHERITS → gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.PetStorageState — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.PostBattleResultsEntryState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PostBattleResultsEntryState.registerStates (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PostBattleResultsEntryState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.PostBattleResultsEntryState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PostBattleResultsEntryState — INHERITS → gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.SFViewLobbyState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.SFViewLobbyState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.SFViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.SmoothCameraMover — DECLARES_METHOD → gui.impl.lobby.pet_system.states.SmoothCameraMover.moveCamera (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.SmoothCameraMover — INHERITS → gui.subhangar.subhangar_state_groups.CameraMover (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.StateIdsObserver — DECLARES_METHOD → gui.impl.lobby.pet_system.states.StateIdsObserver.getStateIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.StateIdsObserver — DECLARES_METHOD → gui.impl.lobby.pet_system.states.StateIdsObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.StateIdsObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.SubScopeSubLayerState — DECLARES_METHOD → gui.impl.lobby.pet_system.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.SubhangarStateGroupConfigProvider — DECLARES_METHOD → gui.impl.lobby.pet_system.states.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.SubhangarStateGroupConfigProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.SubhangarStateGroupConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.SubhangarStateGroups — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.TransitionType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.pet_system.states — IMPORTS → CGF (Runtime module namespace reference)
- gui.impl.lobby.pet_system.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.pet_system.states — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.pet_system.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:01:18Z | runtime_introspection | Read-only REPL inventory: 177 symbols and 177 relationships.

# gui.shared.utils.HangarSpace runtime API

- Module: gui.shared.utils.HangarSpace
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:41Z
- Symbols: 296
- Resources: 0

## Runtime symbols

### gui.shared.utils.HangarSpace

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "AvatarInputHandler", 
    "BattleMetricsLogger", 
    "BigWorld", 
    "BoundMethodWeakref", 
    "CGF", 
    "CameraMovementStates", 
    "ClientHangarSpace", 
    "Event", 
    "HANGAR_LOADING_STATE", 
    "HangarCameraSystem", 
    "HangarMetricsLogger", 
    "HangarSpace", 
    "HangarVideoCameraController", 
    "IAppLoader", 
    "IGameSessionController", 
    "IHangarSpace", 
    "IHangarSpaceSwitchController", 
    "IIGRController", 
    "IS_DEVELOPMENT", 
    "IStatisticsCollector", 
    "InputHandler", 
    "Keys", 
    "LOG_DEBUG", 
    "Math", 
    "Milestones", 
    "Queue", 
    "ResMgr", 
    "VideoCamera", 
    "Waiting", 
    "_CTRL_FLAG", 
    "_Q_CHECK_DELAY", 
    "_execute_after_hangar_space_inited", 
    "absolute_import", 
    "app_settings", 
    "constants", 
    "dependency", 
    "events", 
    "g_critMemHandler", 
    "g_eventBus", 
    "g_execute_after_hangar_space_inited", 
    "g_keyEventHandlers", 
    "g_mouseEventHandlers", 
    "g_playerEvents", 
    "partial", 
    "uniprof", 
    "weakref", 
    "wraps"
  ]
}

### gui.shared.utils.HangarSpace.BattleMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_defaultLogger", 
    "_loggers", 
    "initialize", 
    "log", 
    "statsCollector"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.HangarSpace.BattleMetricsLogger.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.BattleMetricsLogger"
}

### gui.shared.utils.HangarSpace.BattleMetricsLogger.log

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.BattleMetricsLogger"
}

### gui.shared.utils.HangarSpace.BoundMethodWeakref

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.HangarSpace.CameraMovementStates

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

### gui.shared.utils.HangarSpace.ClientHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_ClientHangarSpace__closeOptimizedRegion", 
    "_ClientHangarSpace__destroy", 
    "_ClientHangarSpace__waitLoadingSpace", 
    "create", 
    "destroy", 
    "epicController", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getSpace", 
    "getSpaceID", 
    "getVehicleEntity", 
    "igrCtrl", 
    "itemsFactory", 
    "mapActivities", 
    "moveVehicleTo", 
    "recreateVehicle", 
    "removeVehicle", 
    "setVehicleSelectable", 
    "settingsCore", 
    "spaceLoaded", 
    "spaceLoading", 
    "spacePath", 
    "turretAndGunAngles", 
    "updateAnchorsParams", 
    "updateVehicleCustomization", 
    "updateVehicleDescriptor", 
    "vehicleEntityId", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.HangarSpace.ClientHangarSpace._ClientHangarSpace__closeOptimizedRegion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace._ClientHangarSpace__destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace._ClientHangarSpace__waitLoadingSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.getSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.moveVehicleTo

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.recreateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.setVehicleSelectable

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.spaceLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.updateVehicleCustomization

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.vehicleEntityId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.ClientHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

### gui.shared.utils.HangarSpace.HANGAR_LOADING_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CONNECTED", 
    "COUNT", 
    "DISCONNECTED", 
    "FINISH_LOADING_SPACE", 
    "FINISH_LOADING_TUTORIAL", 
    "FINISH_LOADING_VEHICLE", 
    "HANGAR_READY", 
    "HANGAR_UI_READY", 
    "LOGIN", 
    "QUESTS_SYNC", 
    "SHOW_GUI", 
    "START_LOADING_SPACE", 
    "START_LOADING_TUTORIAL", 
    "START_LOADING_VEHICLE", 
    "TRAINING_UI_READY", 
    "USER_SERVER_SETTINGS_SYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.HangarSpace.HangarCameraSystem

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

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__activateDOF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Kind: method
- Signature: (self, angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Kind: method
- Signature: (self, shiftComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__setupCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Kind: method
- Signature: (self, gameObject, prevCameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__startFlight

- Kind: method
- Signature: (self, prevMatrix, targetMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.activateCamera

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.activateCameraFlyby

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.cameraExists

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.deactivateCameraFlyby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.enableMovementByMouse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.enablePlatoonMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.findCameraGameObjectByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.getCameraFlyBy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.getCurrentCameraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.isCameraAdded

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.isCameraSwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.moveCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.onCameraAdded

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.onOrbitCameraActivated

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.resetCameraTarget

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.setDOFParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.setMinDist

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.switchToTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarCameraSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

### gui.shared.utils.HangarSpace.HangarMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_defaultLogger", 
    "_loggers", 
    "initialize", 
    "log"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.HangarSpace.HangarMetricsLogger.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarMetricsLogger"
}

### gui.shared.utils.HangarSpace.HangarMetricsLogger.log

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarMetricsLogger"
}

### gui.shared.utils.HangarSpace.HangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_HangarSpace__delayedRecreate", 
    "_HangarSpace__delayedRefresh", 
    "_HangarSpace__handleKeyEvent", 
    "_HangarSpace__logStatistics", 
    "_HangarSpace__onNotifyCursorOver3dScene", 
    "_HangarSpace__spaceDone", 
    "_HangarSpace__unlockVehicleOnDel", 
    "_changeDone", 
    "destroy", 
    "gameSession", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "hangarSwitchController", 
    "igrCtrl", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onPremiumChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setEnvironment", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "statsCollector", 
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
    "skeletons.gui.shared.utils.IHangarSpace"
  ]
}

### gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__delayedRecreate

- Kind: method
- Signature: (self, descriptor, modelState, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__delayedRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__logStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__onNotifyCursorOver3dScene

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__spaceDone

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__unlockVehicleOnDel

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace._changeDone

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.init

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.removeVehicle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.setEnvironment

- Kind: method
- Signature: (self, environment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.updatePreviewVehicle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.updateVehicle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

### gui.shared.utils.HangarSpace.HangarVideoCameraController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_HangarVideoCameraController__disableVideoCamera", 
    "_HangarVideoCameraController__enableVideoCamera", 
    "_HangarVideoCameraController__setEnabled", 
    "appLoader", 
    "destroy", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "hangarSpace", 
    "init", 
    "isEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.HangarSpace.HangarVideoCameraController._HangarVideoCameraController__disableVideoCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarVideoCameraController"
}

### gui.shared.utils.HangarSpace.HangarVideoCameraController._HangarVideoCameraController__enableVideoCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarVideoCameraController"
}

### gui.shared.utils.HangarSpace.HangarVideoCameraController._HangarVideoCameraController__setEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarVideoCameraController"
}

### gui.shared.utils.HangarSpace.HangarVideoCameraController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarVideoCameraController"
}

### gui.shared.utils.HangarSpace.HangarVideoCameraController.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarVideoCameraController"
}

### gui.shared.utils.HangarSpace.HangarVideoCameraController.handleMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarVideoCameraController"
}

### gui.shared.utils.HangarSpace.HangarVideoCameraController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.HangarVideoCameraController"
}

### gui.shared.utils.HangarSpace.HangarVideoCameraController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarVideoCameraController"
}

### gui.shared.utils.HangarSpace.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.HangarSpace.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

### gui.shared.utils.HangarSpace.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.utils.HangarSpace.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

### gui.shared.utils.HangarSpace.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

### gui.shared.utils.HangarSpace.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

### gui.shared.utils.HangarSpace.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

### gui.shared.utils.HangarSpace.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

### gui.shared.utils.HangarSpace.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

### gui.shared.utils.HangarSpace.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

### gui.shared.utils.HangarSpace.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

### gui.shared.utils.HangarSpace.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

### gui.shared.utils.HangarSpace.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

### gui.shared.utils.HangarSpace.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

### gui.shared.utils.HangarSpace.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

### gui.shared.utils.HangarSpace.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

### gui.shared.utils.HangarSpace.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

### gui.shared.utils.HangarSpace.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

### gui.shared.utils.HangarSpace.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

### gui.shared.utils.HangarSpace.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

### gui.shared.utils.HangarSpace.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

### gui.shared.utils.HangarSpace.IHangarSpace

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

### gui.shared.utils.HangarSpace.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

### gui.shared.utils.HangarSpace.IHangarSpaceSwitchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "hangarSpaceUpdate", 
    "lockHangarOverride", 
    "onCheckSceneChange", 
    "onSpaceUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.utils.HangarSpace.IHangarSpaceSwitchController.hangarSpaceUpdate

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpaceSwitchController"
}

### gui.shared.utils.HangarSpace.IHangarSpaceSwitchController.lockHangarOverride

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpaceSwitchController"
}

### gui.shared.utils.HangarSpace.IIGRController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getRoomType", 
    "getXPFactor", 
    "onIgrTypeChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.utils.HangarSpace.IIGRController.getRoomType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IIGRController"
}

### gui.shared.utils.HangarSpace.IIGRController.getXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IIGRController"
}

### gui.shared.utils.HangarSpace.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.shared.utils.HangarSpace.IStatisticsCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.HangarSpace.IStatisticsCollector.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

### gui.shared.utils.HangarSpace.IStatisticsCollector.getSessionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

### gui.shared.utils.HangarSpace.IStatisticsCollector.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

### gui.shared.utils.HangarSpace.IStatisticsCollector.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

### gui.shared.utils.HangarSpace.IStatisticsCollector.needCollectSessionData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

### gui.shared.utils.HangarSpace.IStatisticsCollector.needCollectSystemData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

### gui.shared.utils.HangarSpace.IStatisticsCollector.noteHangarLoadingState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

### gui.shared.utils.HangarSpace.IStatisticsCollector.noteLastArenaData

- Kind: method
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

### gui.shared.utils.HangarSpace.IStatisticsCollector.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

### gui.shared.utils.HangarSpace.IStatisticsCollector.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

### gui.shared.utils.HangarSpace.IStatisticsCollector.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

### gui.shared.utils.HangarSpace.IStatisticsCollector.update

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

### gui.shared.utils.HangarSpace.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.HangarSpace.Milestones

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

### gui.shared.utils.HangarSpace.Queue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_get", 
    "_init", 
    "_put", 
    "_qsize", 
    "empty", 
    "full", 
    "get", 
    "get_nowait", 
    "join", 
    "put", 
    "put_nowait", 
    "qsize", 
    "task_done"
  ], 
  "bases": []
}

### gui.shared.utils.HangarSpace.Queue._get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

### gui.shared.utils.HangarSpace.Queue._init

- Kind: method
- Signature: (self, maxsize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

### gui.shared.utils.HangarSpace.Queue._put

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

### gui.shared.utils.HangarSpace.Queue._qsize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

### gui.shared.utils.HangarSpace.Queue.empty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

### gui.shared.utils.HangarSpace.Queue.full

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

### gui.shared.utils.HangarSpace.Queue.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

### gui.shared.utils.HangarSpace.Queue.get_nowait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

### gui.shared.utils.HangarSpace.Queue.join

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

### gui.shared.utils.HangarSpace.Queue.put

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

### gui.shared.utils.HangarSpace.Queue.put_nowait

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

### gui.shared.utils.HangarSpace.Queue.qsize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

### gui.shared.utils.HangarSpace.Queue.task_done

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

### gui.shared.utils.HangarSpace.VideoCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_VideoCamera__calcCurrentDeltaAdjusted", 
    "_VideoCamera__calcFov", 
    "_VideoCamera__clampPR", 
    "_VideoCamera__clampYPR", 
    "_VideoCamera__getAlignedToPointPosition", 
    "_VideoCamera__getLookAtYPR", 
    "_VideoCamera__getMovementDirections", 
    "_VideoCamera__inertialMovement", 
    "_VideoCamera__processBindToVehicleKey", 
    "_VideoCamera__resetSenses", 
    "_VideoCamera__simpleMovement", 
    "_VideoCamera__switchBind", 
    "_VideoCamera__toggleView", 
    "_VideoCamera__updateSenses", 
    "_alignHeightUpdate", 
    "_checkSpaceBounds", 
    "_handleCollision", 
    "_handleKeySwitches", 
    "_handleMoveAndSensitivityKeys", 
    "_readCfg", 
    "_readMovementSettings", 
    "_readRotationSettings", 
    "_readZoomSettings", 
    "_setupCameraViewProvider", 
    "_update", 
    "applyImpulse", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getAlignerToLandClass", 
    "getBasisMProv", 
    "getCameraTransition", 
    "getReasonsAffectCameraDirectly", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "position", 
    "resetMovement", 
    "setViewMatrix"
  ], 
  "bases": [
    "AvatarInputHandler.cameras.ICamera", 
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__calcCurrentDeltaAdjusted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__calcFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__clampPR

- Kind: method
- Signature: (self, ypr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__clampYPR

- Kind: method
- Signature: (self, ypr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__getAlignedToPointPosition

- Kind: method
- Signature: (self, rotationMat)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__getLookAtYPR

- Kind: method
- Signature: (self, lookAtPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__getMovementDirections

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__inertialMovement

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__processBindToVehicleKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__resetSenses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__simpleMovement

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__switchBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__toggleView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__updateSenses

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._alignHeightUpdate

- Kind: method
- Signature: (self, currentPosition, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._checkSpaceBounds

- Kind: method
- Signature: (self, startPos, endPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._handleCollision

- Kind: method
- Signature: (self, vel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._handleKeySwitches

- Kind: method
- Signature: (self, key, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._handleMoveAndSensitivityKeys

- Kind: method
- Signature: (self, key, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._readCfg

- Kind: method
- Signature: (self, configDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._readMovementSettings

- Kind: method
- Signature: (self, configDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._readRotationSettings

- Kind: method
- Signature: (self, configDataSec, rotationMappings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._readZoomSettings

- Kind: method
- Signature: (self, configDataSec, zoomMappings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._setupCameraViewProvider

- Kind: method
- Signature: (self, yprRotation, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera.getAlignerToLandClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera.getBasisMProv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera.getCameraTransition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera.getReasonsAffectCameraDirectly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera.handleKeyEvent

- Kind: method
- Signature: (self, key, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera.resetMovement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.VideoCamera.setViewMatrix

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

### gui.shared.utils.HangarSpace.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.HangarSpace.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

### gui.shared.utils.HangarSpace.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

### gui.shared.utils.HangarSpace.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

### gui.shared.utils.HangarSpace.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

### gui.shared.utils.HangarSpace.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

### gui.shared.utils.HangarSpace.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

### gui.shared.utils.HangarSpace.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

### gui.shared.utils.HangarSpace.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

### gui.shared.utils.HangarSpace.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

### gui.shared.utils.HangarSpace.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

### gui.shared.utils.HangarSpace.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

### gui.shared.utils.HangarSpace.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

### gui.shared.utils.HangarSpace.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

### gui.shared.utils.HangarSpace.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

### gui.shared.utils.HangarSpace.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

### gui.shared.utils.HangarSpace.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

### gui.shared.utils.HangarSpace._CTRL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AIMING_ENABLED", 
    "CURSOR_ATTACHED", 
    "CURSOR_DETACHED", 
    "CURSOR_VISIBLE", 
    "GUI_ENABLED", 
    "MOVING_DISABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.HangarSpace._Q_CHECK_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.shared.utils.HangarSpace._execute_after_hangar_space_inited

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_execute_after_hangar_space_inited__queue", 
    "checkConditionForExit", 
    "delayCall", 
    "hangarSpace", 
    "storeData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.HangarSpace._execute_after_hangar_space_inited.checkConditionForExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace._execute_after_hangar_space_inited"
}

### gui.shared.utils.HangarSpace._execute_after_hangar_space_inited.delayCall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace._execute_after_hangar_space_inited"
}

### gui.shared.utils.HangarSpace._execute_after_hangar_space_inited.storeData

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.HangarSpace._execute_after_hangar_space_inited"
}

### gui.shared.utils.HangarSpace.g_critMemHandler

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_MemoryCriticalController__loweredSettings", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_MemoryCriticalController__selfCheckInProgress", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onMemCrit", 
      "type": "Event.Event"
    }, 
    {
      "name": "_MemoryCriticalController__messages", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_MemoryCriticalController__needReboot", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_memoryLogger", 
      "type": "uilogging.performance.critical.loggers.MemoryCriticalLogger"
    }
  ], 
  "class": "MemoryCriticalController.MemoryCriticalController"
}

### gui.shared.utils.HangarSpace.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.shared.utils.HangarSpace.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.HangarSpace.wraps

- Kind: function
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

- gui.shared.utils.HangarSpace.BattleMetricsLogger — DECLARES_METHOD → gui.shared.utils.HangarSpace.BattleMetricsLogger.initialize (Runtime class dictionary)
- gui.shared.utils.HangarSpace.BattleMetricsLogger — DECLARES_METHOD → gui.shared.utils.HangarSpace.BattleMetricsLogger.log (Runtime class dictionary)
- gui.shared.utils.HangarSpace.BattleMetricsLogger — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.BoundMethodWeakref — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.CameraMovementStates — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace._ClientHangarSpace__closeOptimizedRegion (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace._ClientHangarSpace__destroy (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace._ClientHangarSpace__waitLoadingSpace (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace.create (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace.destroy (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace.getSpace (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace.getSpaceID (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace.moveVehicleTo (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace.recreateVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace.removeVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace.setVehicleSelectable (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace.spaceLoaded (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace.spaceLoading (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace.updateVehicleCustomization (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.ClientHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.ClientHangarSpace.spacePath (Runtime property descriptor)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.ClientHangarSpace.vehicleEntityId (Runtime property descriptor)
- gui.shared.utils.HangarSpace.ClientHangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.ClientHangarSpace.visibilityMask (Runtime property descriptor)
- gui.shared.utils.HangarSpace.ClientHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.HANGAR_LOADING_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.activateCamera (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.cameraExists (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.moveCamera (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.setMinDist (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.switchToTank (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.tick (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarCameraSystem.update (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem — INHERITS → CGF.System (Runtime class __bases__)
- gui.shared.utils.HangarSpace.HangarMetricsLogger — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarMetricsLogger.initialize (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarMetricsLogger — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarMetricsLogger.log (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarMetricsLogger — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__delayedRecreate (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__delayedRefresh (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__handleKeyEvent (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__logStatistics (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__onNotifyCursorOver3dScene (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__spaceDone (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__unlockVehicleOnDel (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace._changeDone (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.destroy (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.getAnchorParams (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.init (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.refreshSpace (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.removeVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.setEnvironment (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.spaceLoading (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.updateVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.HangarSpace.inited (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.HangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.HangarSpace.isModelLoaded (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.HangarSpace.isPremium (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.HangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.HangarSpace.space (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.HangarSpace.spaceID (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.HangarSpace.spaceInited (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.HangarSpace.spacePath (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.HangarSpace.videoCameraController (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.HangarSpace.visibilityMask (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace — INHERITS → skeletons.gui.shared.utils.IHangarSpace (Runtime class __bases__)
- gui.shared.utils.HangarSpace.HangarVideoCameraController — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarVideoCameraController._HangarVideoCameraController__disableVideoCamera (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarVideoCameraController — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarVideoCameraController._HangarVideoCameraController__enableVideoCamera (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarVideoCameraController — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarVideoCameraController._HangarVideoCameraController__setEnabled (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarVideoCameraController — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarVideoCameraController.destroy (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarVideoCameraController — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarVideoCameraController.handleKeyEvent (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarVideoCameraController — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarVideoCameraController.handleMouseEvent (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarVideoCameraController — DECLARES_METHOD → gui.shared.utils.HangarSpace.HangarVideoCameraController.init (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarVideoCameraController — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.HangarVideoCameraController.isEnabled (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarVideoCameraController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.attachCursor (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.changeSpace (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.createBattle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.createLobby (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.detachCursor (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.fini (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.getApp (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.handleKey (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.init (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.showLobby (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — DECLARES_METHOD → gui.shared.utils.HangarSpace.IAppLoader.syncCursor (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.IGameSessionController — DECLARES_METHOD → gui.shared.utils.HangarSpace.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IGameSessionController — DECLARES_METHOD → gui.shared.utils.HangarSpace.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IGameSessionController — DECLARES_METHOD → gui.shared.utils.HangarSpace.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IGameSessionController — DECLARES_METHOD → gui.shared.utils.HangarSpace.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IGameSessionController — DECLARES_METHOD → gui.shared.utils.HangarSpace.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IGameSessionController — DECLARES_METHOD → gui.shared.utils.HangarSpace.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IGameSessionController — DECLARES_METHOD → gui.shared.utils.HangarSpace.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IGameSessionController — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IGameSessionController.isAdult (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.utils.HangarSpace.IHangarSpaceSwitchController — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpaceSwitchController — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpaceSwitchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.destroy (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.init (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_METHOD → gui.shared.utils.HangarSpace.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IHangarSpace.inited (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IHangarSpace.isPremium (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IHangarSpace.space (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IHangarSpace.spaceID (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IHangarSpace.spacePath (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.IIGRController — DECLARES_METHOD → gui.shared.utils.HangarSpace.IIGRController.getRoomType (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IIGRController — DECLARES_METHOD → gui.shared.utils.HangarSpace.IIGRController.getXPFactor (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IIGRController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.utils.HangarSpace.IStatisticsCollector — DECLARES_METHOD → gui.shared.utils.HangarSpace.IStatisticsCollector.fini (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector — DECLARES_METHOD → gui.shared.utils.HangarSpace.IStatisticsCollector.getSessionData (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector — DECLARES_METHOD → gui.shared.utils.HangarSpace.IStatisticsCollector.getStatistics (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector — DECLARES_METHOD → gui.shared.utils.HangarSpace.IStatisticsCollector.init (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector — DECLARES_METHOD → gui.shared.utils.HangarSpace.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector — DECLARES_METHOD → gui.shared.utils.HangarSpace.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector — DECLARES_METHOD → gui.shared.utils.HangarSpace.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector — DECLARES_METHOD → gui.shared.utils.HangarSpace.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector — DECLARES_METHOD → gui.shared.utils.HangarSpace.IStatisticsCollector.reset (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector — DECLARES_METHOD → gui.shared.utils.HangarSpace.IStatisticsCollector.start (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector — DECLARES_METHOD → gui.shared.utils.HangarSpace.IStatisticsCollector.stop (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.IStatisticsCollector.update (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IStatisticsCollector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.Milestones — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.shared.utils.HangarSpace.Milestones — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.shared.utils.HangarSpace.Queue — DECLARES_METHOD → gui.shared.utils.HangarSpace.Queue._get (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue — DECLARES_METHOD → gui.shared.utils.HangarSpace.Queue._init (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue — DECLARES_METHOD → gui.shared.utils.HangarSpace.Queue._put (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue — DECLARES_METHOD → gui.shared.utils.HangarSpace.Queue._qsize (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue — DECLARES_METHOD → gui.shared.utils.HangarSpace.Queue.empty (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue — DECLARES_METHOD → gui.shared.utils.HangarSpace.Queue.full (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue — DECLARES_METHOD → gui.shared.utils.HangarSpace.Queue.get (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue — DECLARES_METHOD → gui.shared.utils.HangarSpace.Queue.get_nowait (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue — DECLARES_METHOD → gui.shared.utils.HangarSpace.Queue.join (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue — DECLARES_METHOD → gui.shared.utils.HangarSpace.Queue.put (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue — DECLARES_METHOD → gui.shared.utils.HangarSpace.Queue.put_nowait (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue — DECLARES_METHOD → gui.shared.utils.HangarSpace.Queue.qsize (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue — DECLARES_METHOD → gui.shared.utils.HangarSpace.Queue.task_done (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__calcCurrentDeltaAdjusted (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__calcFov (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__clampPR (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__clampYPR (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__getAlignedToPointPosition (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__getLookAtYPR (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__getMovementDirections (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__inertialMovement (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__processBindToVehicleKey (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__resetSenses (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__simpleMovement (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__switchBind (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__toggleView (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__updateSenses (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._alignHeightUpdate (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._checkSpaceBounds (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._handleCollision (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._handleKeySwitches (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._handleMoveAndSensitivityKeys (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._readCfg (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._readMovementSettings (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._readRotationSettings (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._readZoomSettings (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._setupCameraViewProvider (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera._update (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera.applyImpulse (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera.create (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera.destroy (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera.disable (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera.enable (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera.getAlignerToLandClass (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera.getBasisMProv (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera.getCameraTransition (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera.handleKeyEvent (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera.handleMouseEvent (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera.resetMovement (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_METHOD → gui.shared.utils.HangarSpace.VideoCamera.setViewMatrix (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera — DECLARES_PROPERTY → gui.shared.utils.HangarSpace.VideoCamera.position (Runtime property descriptor)
- gui.shared.utils.HangarSpace.VideoCamera — INHERITS → AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- gui.shared.utils.HangarSpace.VideoCamera — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.shared.utils.HangarSpace.VideoCamera — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- gui.shared.utils.HangarSpace.Waiting — DECLARES_METHOD → gui.shared.utils.HangarSpace.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting — DECLARES_METHOD → gui.shared.utils.HangarSpace.Waiting.cancelCallback (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting — DECLARES_METHOD → gui.shared.utils.HangarSpace.Waiting.close (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting — DECLARES_METHOD → gui.shared.utils.HangarSpace.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting — DECLARES_METHOD → gui.shared.utils.HangarSpace.Waiting.getWaiting (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting — DECLARES_METHOD → gui.shared.utils.HangarSpace.Waiting.getWaitingView (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting — DECLARES_METHOD → gui.shared.utils.HangarSpace.Waiting.hide (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting — DECLARES_METHOD → gui.shared.utils.HangarSpace.Waiting.isOpened (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting — DECLARES_METHOD → gui.shared.utils.HangarSpace.Waiting.isResumeLocked (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting — DECLARES_METHOD → gui.shared.utils.HangarSpace.Waiting.isSuspended (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting — DECLARES_METHOD → gui.shared.utils.HangarSpace.Waiting.isVisible (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting — DECLARES_METHOD → gui.shared.utils.HangarSpace.Waiting.resume (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting — DECLARES_METHOD → gui.shared.utils.HangarSpace.Waiting.rollback (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting — DECLARES_METHOD → gui.shared.utils.HangarSpace.Waiting.show (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting — DECLARES_METHOD → gui.shared.utils.HangarSpace.Waiting.snapshort (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting — DECLARES_METHOD → gui.shared.utils.HangarSpace.Waiting.suspend (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace._CTRL_FLAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace._execute_after_hangar_space_inited — DECLARES_METHOD → gui.shared.utils.HangarSpace._execute_after_hangar_space_inited.checkConditionForExit (Runtime class dictionary)
- gui.shared.utils.HangarSpace._execute_after_hangar_space_inited — DECLARES_METHOD → gui.shared.utils.HangarSpace._execute_after_hangar_space_inited.delayCall (Runtime class dictionary)
- gui.shared.utils.HangarSpace._execute_after_hangar_space_inited — DECLARES_METHOD → gui.shared.utils.HangarSpace._execute_after_hangar_space_inited.storeData (Runtime class dictionary)
- gui.shared.utils.HangarSpace._execute_after_hangar_space_inited — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace — EXPOSES_RUNTIME_INSTANCE → MemoryCriticalController.MemoryCriticalController (Instance found in module global namespace)
- gui.shared.utils.HangarSpace — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.shared.utils.HangarSpace — IMPORTS → AvatarInputHandler (Runtime module namespace reference)
- gui.shared.utils.HangarSpace — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.HangarSpace — IMPORTS → CGF (Runtime module namespace reference)
- gui.shared.utils.HangarSpace — IMPORTS → Event (Runtime module namespace reference)
- gui.shared.utils.HangarSpace — IMPORTS → Keys (Runtime module namespace reference)
- gui.shared.utils.HangarSpace — IMPORTS → Math (Runtime module namespace reference)
- gui.shared.utils.HangarSpace — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.shared.utils.HangarSpace — IMPORTS → constants (Runtime module namespace reference)
- gui.shared.utils.HangarSpace — IMPORTS → gui.InputHandler (Runtime module namespace reference)
- gui.shared.utils.HangarSpace — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)
- gui.shared.utils.HangarSpace — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.shared.utils.HangarSpace — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.HangarSpace — IMPORTS → helpers.uniprof (Runtime module namespace reference)
- gui.shared.utils.HangarSpace — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:41Z | runtime_introspection | Read-only REPL inventory: 296 symbols and 307 relationships.

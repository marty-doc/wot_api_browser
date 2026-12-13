# gui.impl.lobby.personal_missions_30.hangar_helpers runtime API

- Module: gui.impl.lobby.personal_missions_30.hangar_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T23:00:54Z
- Symbols: 171
- Resources: 0

## Runtime symbols

### gui.impl.lobby.personal_missions_30.hangar_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "AssemblingManager", 
    "CGF", 
    "CameraNameTemplates", 
    "CameraRelatedEvents", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "HangarCameraSystem", 
    "HangarOperationsSystem", 
    "IHangarSpace", 
    "STAGES_CONFIG", 
    "Sequence", 
    "SoundGroups", 
    "SoundsKeys", 
    "SoundsStateKeys", 
    "StageAdditions", 
    "StageInfo", 
    "TYPE_CHECKING", 
    "TopCameras", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "logging", 
    "nextTick", 
    "partial", 
    "showPM30OperationAssemblingVideoWindow"
  ]
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "_AssemblingManager__activateAddition", 
    "_AssemblingManager__activateStage", 
    "_AssemblingManager__activateStageFade", 
    "_AssemblingManager__activateStages", 
    "_AssemblingManager__activateVehicleGO", 
    "_AssemblingManager__deactivateAddition", 
    "_AssemblingManager__deactivateStage", 
    "_AssemblingManager__deactivateStageFade", 
    "_AssemblingManager__getStage", 
    "_AssemblingManager__getStageAddition", 
    "_AssemblingManager__getVehicleGOForOperation", 
    "_AssemblingManager__notifyCursorOver3DScene", 
    "_AssemblingManager__onAnimationFinished", 
    "_AssemblingManager__onCameraSwitched", 
    "_AssemblingManager__onMouseOver3dScene", 
    "_AssemblingManager__onMoveSpace", 
    "_AssemblingManager__onVideoFinished", 
    "_AssemblingManager__setAndActivateVehicleGO", 
    "_AssemblingManager__switchByCameraName", 
    "activateSelectableLogic", 
    "assembleObtainedStages", 
    "assembleStage", 
    "changeVehicleGO", 
    "deactivate", 
    "deactivateSelectableLogic", 
    "deactivateVehicleGO", 
    "destroy", 
    "getCameraEvents", 
    "getCameraManager", 
    "getHangarOperationsManager", 
    "hangarSpace", 
    "init", 
    "inited", 
    "isRewardAssemblingInProgress", 
    "isSwitchingToFreeFarCameraNeeded", 
    "isSwitchingToTopCameraNeeded", 
    "isVehicleGOForOperationReady", 
    "onFocus", 
    "setHangarProgressionStateOff", 
    "setHangarProgressionStateOn", 
    "setRewardAssemblingInProgress", 
    "startTopCameraAnimation", 
    "switchCameraToFreeFarPosition", 
    "switchCameraToFreePosition", 
    "switchCameraToMainPosition", 
    "switchCameraToStagePosition", 
    "switchCameraToTopPosition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateAddition

- Kind: method
- Signature: (self, additionKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateStage

- Kind: method
- Signature: (self, stageNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateStageFade

- Kind: method
- Signature: (self, stageFade)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateStages

- Kind: method
- Signature: (self, stageNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateVehicleGO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__deactivateAddition

- Kind: method
- Signature: (self, additionKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__deactivateStage

- Kind: method
- Signature: (self, stageNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__deactivateStageFade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__getStage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__getStageAddition

- Kind: method
- Signature: (self, additionKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__getVehicleGOForOperation

- Kind: method
- Signature: (self, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__notifyCursorOver3DScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onAnimationFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onCameraSwitched

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onMouseOver3dScene

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onMoveSpace

- Kind: method
- Signature: (args=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onVideoFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__setAndActivateVehicleGO

- Kind: method
- Signature: (self, vehicleGOForOperation, vehicleStagesComponent, operationID, currentStage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.activateSelectableLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.assembleObtainedStages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.assembleStage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.changeVehicleGO

- Kind: method
- Signature: (self, operationID, currentStage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.deactivateSelectableLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.deactivateVehicleGO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.getCameraEvents

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.getCameraManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.getHangarOperationsManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.isRewardAssemblingInProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.isSwitchingToFreeFarCameraNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.isSwitchingToTopCameraNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.isVehicleGOForOperationReady

- Kind: method
- Signature: (self, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.onFocus

- Kind: method
- Signature: (self, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.setHangarProgressionStateOff

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.setHangarProgressionStateOn

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.setRewardAssemblingInProgress

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.startTopCameraAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToFreeFarPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToFreePosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToMainPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToStagePosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToTopPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.CameraNameTemplates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "FREE", 
    "FREE_FAR", 
    "STAGE", 
    "TOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.CameraRelatedEvents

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

### gui.impl.lobby.personal_missions_30.hangar_helpers.EVENT_BUS_SCOPE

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

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem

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

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__activateDOF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Kind: method
- Signature: (self, angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Kind: method
- Signature: (self, shiftComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__setupCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Kind: method
- Signature: (self, gameObject, prevCameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__startFlight

- Kind: method
- Signature: (self, prevMatrix, targetMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.activateCamera

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.activateCameraFlyby

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.cameraExists

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.deactivateCameraFlyby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.enableMovementByMouse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.enablePlatoonMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.findCameraGameObjectByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.getCameraFlyBy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.getCurrentCameraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.isCameraAdded

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.isCameraSwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.moveCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.onCameraAdded

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.onOrbitCameraActivated

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.resetCameraTarget

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.setDOFParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.setMinDist

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.switchToTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "HangarOperationActivated", 
    "HangarOperationDeactivated", 
    "HangarOperationIterate", 
    "MissionSelectionActivated", 
    "MissionSelectionDeactivated", 
    "Reactions", 
    "StagesAccess", 
    "addTimer", 
    "getStagesForOperation", 
    "getVehicleForOperation", 
    "onHangarOperationAdded", 
    "onHangarOperationRemoved", 
    "onSelectionAdded", 
    "onSelectionRemoved", 
    "onVehicleClickAction", 
    "setStagesForOperation", 
    "setVehicleGOForOperation", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.addTimer

- Kind: method
- Signature: (self, timerName, duration, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.getStagesForOperation

- Kind: method
- Signature: (self, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.getVehicleForOperation

- Kind: method
- Signature: (self, operationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onHangarOperationAdded

- Kind: method
- Signature: (self, hangarOperationsComponent, stagesAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onHangarOperationRemoved

- Kind: method
- Signature: (self, stagesAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onSelectionAdded

- Kind: method
- Signature: (self, selectionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onSelectionRemoved

- Kind: method
- Signature: (self, selectionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onVehicleClickAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.setStagesForOperation

- Kind: method
- Signature: (self, stagesAccess, operationID, vehicleGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.setVehicleGOForOperation

- Kind: method
- Signature: (self, operationID, vehicleGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace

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

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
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

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.activeLayerIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.activeLayerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.addPauseReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addPauseReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.addStartReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStartReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.addStopReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStopReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.getDurationByLayerName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDurationByLayerName(self: GenericComponents.Sequence, arg0: unicode) -> Optional[float]


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.layerNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.pause

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pause(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.removePauseReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removePauseReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.removeStartReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeStartReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.removeStopReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeStopReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.requestLayerChange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestLayerChange(self: GenericComponents.Sequence, requestedLayerIdx: int, transitionTime: float = 0.0, keyType: GenericComponents.SequenceKeyType = SequenceKeyType.Linear) -> None


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.requestLayerChangeByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestLayerChangeByName(self: GenericComponents.Sequence, layerName: unicode, transitionTime: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.requestTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestTime(self: GenericComponents.Sequence, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.speed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.syncSubSequences

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

syncSubSequences(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.transition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.SoundsKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CAMPAIGNS_1_2_AMBIENT", 
    "CAMPAIGNS_1_2_EXIT", 
    "CAMPAIGNS_1_2_MUSIC", 
    "CAMPAIGN_3_ENTER", 
    "CAMPAIGN_3_EXIT", 
    "CAMPAIGN_SELECTOR_ENTER", 
    "CAMPAIGN_SELECTOR_EXIT", 
    "FROM_ASSEMBLING", 
    "PLAY_ANIMATION_EVENT", 
    "SWITCH_CAMERA_EVENT", 
    "TO_ASSEMBLING", 
    "VEHICLE_CLICK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.SoundsStateKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CAMPAIGNS_1_2_STATE", 
    "CAMPAIGN_3_STATE", 
    "CAMPAIGN_SELECTOR_STATE", 
    "HANGAR_PLACE_PERSONAL_MISSIONS_STATE", 
    "HANGAR_PLACE_STATE", 
    "HANGAR_PROGRESSION_OFF_STATE", 
    "HANGAR_PROGRESSION_ON_STATE", 
    "HANGAR_PROGRESSION_STATE", 
    "PERSONAL_MISSIONS_STATE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.StageAdditions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CAPE", 
    "SUPPORT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_StageInfo__assemblingType", 
    "_StageInfo__getAssemblingType", 
    "_StageInfo__getVideoPath", 
    "additions", 
    "assemblingType", 
    "operationId", 
    "stageId", 
    "stages"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo._StageInfo__getAssemblingType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo._StageInfo__getVideoPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo.assemblingType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.TopCameras

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### gui.impl.lobby.personal_missions_30.hangar_helpers._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_missions_30.hangar_helpers.partial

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

### gui.impl.lobby.personal_missions_30.hangar_helpers.showPM30OperationAssemblingVideoWindow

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

- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateAddition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateStage (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateStageFade (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateStages (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateVehicleGO (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__deactivateAddition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__deactivateStage (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__deactivateStageFade (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__getStage (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__getStageAddition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__getVehicleGOForOperation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__notifyCursorOver3DScene (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onAnimationFinished (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onCameraSwitched (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onMouseOver3dScene (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onMoveSpace (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onVideoFinished (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__setAndActivateVehicleGO (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__switchByCameraName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.activateSelectableLogic (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.assembleObtainedStages (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.assembleStage (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.changeVehicleGO (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.deactivate (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.deactivateSelectableLogic (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.deactivateVehicleGO (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.destroy (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.getCameraEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.getCameraManager (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.getHangarOperationsManager (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.isRewardAssemblingInProgress (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.isSwitchingToFreeFarCameraNeeded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.isSwitchingToTopCameraNeeded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.isVehicleGOForOperationReady (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.onFocus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.setHangarProgressionStateOff (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.setHangarProgressionStateOn (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.setRewardAssemblingInProgress (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.startTopCameraAnimation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToFreeFarPosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToFreePosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToMainPosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToStagePosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToTopPosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.inited (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.CameraNameTemplates — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.CameraNameTemplates — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.activateCamera (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.cameraExists (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.moveCamera (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.setMinDist (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.switchToTank (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.tick (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.update (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem — INHERITS → CGF.System (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.addTimer (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.getStagesForOperation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.getVehicleForOperation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onHangarOperationAdded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onHangarOperationRemoved (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onSelectionAdded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onSelectionRemoved (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onVehicleClickAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.setStagesForOperation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.setVehicleGOForOperation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.tick (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.update (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem — INHERITS → CGF.System (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.addPauseReaction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.addStartReaction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.addStopReaction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.getDurationByLayerName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.pause (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.removePauseReaction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.removeStartReaction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.removeStopReaction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.requestLayerChange (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.requestLayerChangeByName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.requestTime (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.start (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.stop (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.syncSubSequences (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.activeLayerIdx (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.activeLayerName (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.duration (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.layerNames (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.speed (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.state (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.time (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.transition (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence — INHERITS → CGF.IComponent (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.SoundsKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.SoundsStateKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.StageAdditions — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.StageAdditions — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo._StageInfo__getAssemblingType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo._StageInfo__getVideoPath (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo.assemblingType (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.TopCameras — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.TopCameras — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.personal_missions_30.hangar_helpers — IMPORTS → CGF (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.hangar_helpers — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.hangar_helpers — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.hangar_helpers — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.hangar_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.hangar_helpers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:54Z | runtime_introspection | Read-only REPL inventory: 171 symbols and 176 relationships.

# vehicle_systems.components.vehicle_to_camera_alignment_components runtime API

- Module: vehicle_systems.components.vehicle_to_camera_alignment_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:26Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### vehicle_systems.components.vehicle_to_camera_alignment_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "CameraComponent", 
    "CameraRelatedEvents", 
    "DebugDrawer", 
    "IHangarSpace", 
    "IS_CLIENT", 
    "Math", 
    "TankPartIndexes", 
    "VehicleToCameraAlignmentComponent", 
    "VehicleToCameraAlignmentSystem", 
    "WeakMethodProxy", 
    "_AlignmentCameraVisuals", 
    "_DEFAULT_SCREEN_BR_CORNER", 
    "_DEFAULT_SCREEN_TL_CORNER", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "division", 
    "g_alignmentCameraVisuals", 
    "g_eventBus", 
    "getViewProjectionMatrix", 
    "logging", 
    "math_utils", 
    "registerComponent"
  ]
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "fluency", 
    "name", 
    "rotationSensitivity", 
    "zoomSensitivity"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent.fluency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent.rotationSensitivity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent.zoomSensitivity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.CameraRelatedEvents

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

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace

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

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.TankPartIndexes"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "serialName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "Reactions", 
    "Veh2CamAlignmentActivate", 
    "Veh2CamAlignmentIterate", 
    "_VehicleToCameraAlignmentSystem__alignCenters", 
    "_VehicleToCameraAlignmentSystem__getHangarVehicleCenter", 
    "_VehicleToCameraAlignmentSystem__handleResize", 
    "_VehicleToCameraAlignmentSystem__onCameraSwitched", 
    "_VehicleToCameraAlignmentSystem__projectViewportToWorld", 
    "_VehicleToCameraAlignmentSystem__waitAABBLoaded", 
    "_hangarSpace", 
    "alignCamera", 
    "getTargetPosition", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__alignCenters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__getHangarVehicleCenter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__handleResize

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__onCameraSwitched

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__projectViewportToWorld

- Kind: method
- Signature: (self, viewportPoint, depth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__waitAABBLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.alignCamera

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.getTargetPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.WeakMethodProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "draw", 
    "toggle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals.draw

- Kind: method
- Signature: (self, aabbCenter, vehicleSize, frameCenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals.toggle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.g_alignmentCameraVisuals

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "enabled", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.getViewProjectionMatrix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.registerComponent

- Kind: function
- Signature: (cls)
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

- vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.delayCallback (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.destroy (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.stopCallback (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent.fluency (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent.name (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent.rotationSensitivity (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent.zoomSensitivity (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.destroy (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.getAnchorParams (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.init (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.refreshSpace (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.removeVehicle (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.spaceLoading (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updateVehicle (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.inited (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.isModelLoaded (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.isPremium (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.space (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.spaceID (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.spaceInited (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.spacePath (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.videoCameraController (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.visibilityMask (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_to_camera_alignment_components.TankPartIndexes — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.TankPartIndexes.getName (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__alignCenters (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__getHangarVehicleCenter (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__handleResize (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__onCameraSwitched (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__projectViewportToWorld (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__waitAABBLoaded (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.alignCamera (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.getTargetPosition (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.onMappingLoaded (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.onMappingUnloaded (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.tick (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_to_camera_alignment_components.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals.draw (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals — DECLARES_METHOD → vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals.toggle (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_to_camera_alignment_components — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.components.vehicle_to_camera_alignment_components — EXPOSES_RUNTIME_INSTANCE → vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals (Instance found in module global namespace)
- vehicle_systems.components.vehicle_to_camera_alignment_components — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_systems.components.vehicle_to_camera_alignment_components — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.components.vehicle_to_camera_alignment_components — IMPORTS → DebugDrawer (Runtime module namespace reference)
- vehicle_systems.components.vehicle_to_camera_alignment_components — IMPORTS → Math (Runtime module namespace reference)
- vehicle_systems.components.vehicle_to_camera_alignment_components — IMPORTS → helpers.dependency (Runtime module namespace reference)
- vehicle_systems.components.vehicle_to_camera_alignment_components — IMPORTS → logging (Runtime module namespace reference)
- vehicle_systems.components.vehicle_to_camera_alignment_components — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:26Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 74 relationships.

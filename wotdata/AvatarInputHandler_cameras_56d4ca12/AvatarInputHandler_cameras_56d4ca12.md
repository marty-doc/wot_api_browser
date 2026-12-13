# AvatarInputHandler.cameras runtime API

- Module: AvatarInputHandler.cameras
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:17Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### AvatarInputHandler.cameras

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "BigWorld", 
    "Event", 
    "FovExtended", 
    "FreeCamera", 
    "ICamera", 
    "ImpulseReason", 
    "Math", 
    "_clampPoint2DInBox2D", 
    "_vec3fFromYawPitch", 
    "absolute_import", 
    "division", 
    "get2DAngleFromCamera", 
    "getAimMatrix", 
    "getProjectionMatrix", 
    "getScreenAspectRatio", 
    "getViewProjectionMatrix", 
    "getWorldRayAndPoint", 
    "getWorldRayAndPosition", 
    "isPointOnScreen", 
    "math", 
    "math_utils", 
    "overrideCameraMatrix", 
    "projectPoint", 
    "range", 
    "readBool", 
    "readFloat", 
    "readInt", 
    "readString", 
    "readVec2", 
    "readVec3", 
    "refineVehicleMProv"
  ]
}

### AvatarInputHandler.cameras.FovExtended

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_FovExtended__getActualDefaultVerticalFov", 
    "_FovExtended__instance", 
    "_FovExtended__setEnabled", 
    "_FovExtended__setHorizontalFov", 
    "actualDefaultVerticalFov", 
    "arNormal", 
    "arWide", 
    "calculateVerticalFov", 
    "clampFov", 
    "enabled", 
    "getFovAbsoluteValue", 
    "horizontalFov", 
    "instance", 
    "refreshFov", 
    "resetFov", 
    "setFovByAbsoluteValue", 
    "setFovByMultiplier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.cameras.FovExtended._FovExtended__getActualDefaultVerticalFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FovExtended"
}

### AvatarInputHandler.cameras.FovExtended._FovExtended__setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FovExtended"
}

### AvatarInputHandler.cameras.FovExtended._FovExtended__setHorizontalFov

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FovExtended"
}

### AvatarInputHandler.cameras.FovExtended.actualDefaultVerticalFov

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.cameras.FovExtended"
}

### AvatarInputHandler.cameras.FovExtended.calculateVerticalFov

- Kind: method
- Signature: (horizontalFovValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FovExtended"
}

### AvatarInputHandler.cameras.FovExtended.clampFov

- Kind: method
- Signature: (fov)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FovExtended"
}

### AvatarInputHandler.cameras.FovExtended.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.cameras.FovExtended"
}

### AvatarInputHandler.cameras.FovExtended.getFovAbsoluteValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FovExtended"
}

### AvatarInputHandler.cameras.FovExtended.horizontalFov

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.cameras.FovExtended"
}

### AvatarInputHandler.cameras.FovExtended.instance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FovExtended"
}

### AvatarInputHandler.cameras.FovExtended.refreshFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FovExtended"
}

### AvatarInputHandler.cameras.FovExtended.resetFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FovExtended"
}

### AvatarInputHandler.cameras.FovExtended.setFovByAbsoluteValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FovExtended"
}

### AvatarInputHandler.cameras.FovExtended.setFovByMultiplier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FovExtended"
}

### AvatarInputHandler.cameras.FreeCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "camera", 
    "destroy", 
    "disable", 
    "enable", 
    "getWorldMatrix", 
    "handleKey", 
    "handleMouse", 
    "resetMovement", 
    "set", 
    "setWorldMatrix"
  ], 
  "bases": [
    "AvatarInputHandler.cameras.ICamera"
  ]
}

### AvatarInputHandler.cameras.FreeCamera.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.cameras.FreeCamera"
}

### AvatarInputHandler.cameras.FreeCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FreeCamera"
}

### AvatarInputHandler.cameras.FreeCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FreeCamera"
}

### AvatarInputHandler.cameras.FreeCamera.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FreeCamera"
}

### AvatarInputHandler.cameras.FreeCamera.getWorldMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FreeCamera"
}

### AvatarInputHandler.cameras.FreeCamera.handleKey

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FreeCamera"
}

### AvatarInputHandler.cameras.FreeCamera.handleMouse

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FreeCamera"
}

### AvatarInputHandler.cameras.FreeCamera.resetMovement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FreeCamera"
}

### AvatarInputHandler.cameras.FreeCamera.set

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FreeCamera"
}

### AvatarInputHandler.cameras.FreeCamera.setWorldMatrix

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.FreeCamera"
}

### AvatarInputHandler.cameras.ICamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "applyDistantImpulse", 
    "applyImpulse", 
    "autoUpdate", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getConfigValue", 
    "getReasonsAffectCameraDirectly", 
    "getUserConfigValue", 
    "setUserConfigValue", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.cameras.ICamera.applyDistantImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.ICamera"
}

### AvatarInputHandler.cameras.ICamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.ICamera"
}

### AvatarInputHandler.cameras.ICamera.autoUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.ICamera"
}

### AvatarInputHandler.cameras.ICamera.create

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.ICamera"
}

### AvatarInputHandler.cameras.ICamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.ICamera"
}

### AvatarInputHandler.cameras.ICamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.ICamera"
}

### AvatarInputHandler.cameras.ICamera.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.ICamera"
}

### AvatarInputHandler.cameras.ICamera.getConfigValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.ICamera"
}

### AvatarInputHandler.cameras.ICamera.getReasonsAffectCameraDirectly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.ICamera"
}

### AvatarInputHandler.cameras.ICamera.getUserConfigValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.ICamera"
}

### AvatarInputHandler.cameras.ICamera.setUserConfigValue

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.ICamera"
}

### AvatarInputHandler.cameras.ICamera.update

- Kind: method
- Signature: (self, dx, dy, dz, updatedByKeyboard)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.ICamera"
}

### AvatarInputHandler.cameras.ImpulseReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "COLLISION", 
    "HE_EXPLOSION", 
    "ME_HIT", 
    "MY_SHOT", 
    "OTHER_SHOT", 
    "PROJECTILE_HIT", 
    "SPLASH", 
    "VEHICLE_EXPLOSION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.cameras._clampPoint2DInBox2D

- Kind: function
- Signature: (bottomLeft, upperRight, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.cameras._vec3fFromYawPitch

- Kind: function
- Signature: (yaw, pitch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.cameras.get2DAngleFromCamera

- Kind: function
- Signature: (vector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.cameras.getAimMatrix

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.cameras.getProjectionMatrix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.cameras.getScreenAspectRatio

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.cameras.getViewProjectionMatrix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.cameras.getWorldRayAndPoint

- Kind: function
- Signature: (x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.cameras.getWorldRayAndPosition

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.cameras.isPointOnScreen

- Kind: function
- Signature: (point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.cameras.overrideCameraMatrix

- Kind: function
- Signature: (position, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.cameras.projectPoint

- Kind: function
- Signature: (point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.cameras.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### AvatarInputHandler.cameras.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.range"
}

### AvatarInputHandler.cameras.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.range"
}

### AvatarInputHandler.cameras.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.cameras.range"
}

### AvatarInputHandler.cameras.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.cameras.range"
}

### AvatarInputHandler.cameras.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.cameras.range"
}

### AvatarInputHandler.cameras.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.cameras.range"
}

### AvatarInputHandler.cameras.readBool

- Kind: function
- Signature: (dataSec, name, defaultVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.cameras.readFloat

- Kind: function
- Signature: (dataSec, name, minVal, maxVal, defaultVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.cameras.readInt

- Kind: function
- Signature: (dataSec, name, minVal, maxVal, defaultVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.cameras.readString

- Kind: function
- Signature: (dataSec, name, defaultVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.cameras.readVec2

- Kind: function
- Signature: (dataSec, name, minVal, maxVal, defaultVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.cameras.readVec3

- Kind: function
- Signature: (dataSec, name, minVal, maxVal, defaultVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.cameras.refineVehicleMProv

- Kind: function
- Signature: (vehicleMProv)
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

- AvatarInputHandler.cameras.FovExtended — DECLARES_METHOD → AvatarInputHandler.cameras.FovExtended._FovExtended__getActualDefaultVerticalFov (Runtime class dictionary)
- AvatarInputHandler.cameras.FovExtended — DECLARES_METHOD → AvatarInputHandler.cameras.FovExtended._FovExtended__setEnabled (Runtime class dictionary)
- AvatarInputHandler.cameras.FovExtended — DECLARES_METHOD → AvatarInputHandler.cameras.FovExtended._FovExtended__setHorizontalFov (Runtime class dictionary)
- AvatarInputHandler.cameras.FovExtended — DECLARES_METHOD → AvatarInputHandler.cameras.FovExtended.calculateVerticalFov (Runtime class dictionary)
- AvatarInputHandler.cameras.FovExtended — DECLARES_METHOD → AvatarInputHandler.cameras.FovExtended.clampFov (Runtime class dictionary)
- AvatarInputHandler.cameras.FovExtended — DECLARES_METHOD → AvatarInputHandler.cameras.FovExtended.getFovAbsoluteValue (Runtime class dictionary)
- AvatarInputHandler.cameras.FovExtended — DECLARES_METHOD → AvatarInputHandler.cameras.FovExtended.instance (Runtime class dictionary)
- AvatarInputHandler.cameras.FovExtended — DECLARES_METHOD → AvatarInputHandler.cameras.FovExtended.refreshFov (Runtime class dictionary)
- AvatarInputHandler.cameras.FovExtended — DECLARES_METHOD → AvatarInputHandler.cameras.FovExtended.resetFov (Runtime class dictionary)
- AvatarInputHandler.cameras.FovExtended — DECLARES_METHOD → AvatarInputHandler.cameras.FovExtended.setFovByAbsoluteValue (Runtime class dictionary)
- AvatarInputHandler.cameras.FovExtended — DECLARES_METHOD → AvatarInputHandler.cameras.FovExtended.setFovByMultiplier (Runtime class dictionary)
- AvatarInputHandler.cameras.FovExtended — DECLARES_PROPERTY → AvatarInputHandler.cameras.FovExtended.actualDefaultVerticalFov (Runtime property descriptor)
- AvatarInputHandler.cameras.FovExtended — DECLARES_PROPERTY → AvatarInputHandler.cameras.FovExtended.enabled (Runtime property descriptor)
- AvatarInputHandler.cameras.FovExtended — DECLARES_PROPERTY → AvatarInputHandler.cameras.FovExtended.horizontalFov (Runtime property descriptor)
- AvatarInputHandler.cameras.FovExtended — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.cameras.FreeCamera — DECLARES_METHOD → AvatarInputHandler.cameras.FreeCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.cameras.FreeCamera — DECLARES_METHOD → AvatarInputHandler.cameras.FreeCamera.disable (Runtime class dictionary)
- AvatarInputHandler.cameras.FreeCamera — DECLARES_METHOD → AvatarInputHandler.cameras.FreeCamera.enable (Runtime class dictionary)
- AvatarInputHandler.cameras.FreeCamera — DECLARES_METHOD → AvatarInputHandler.cameras.FreeCamera.getWorldMatrix (Runtime class dictionary)
- AvatarInputHandler.cameras.FreeCamera — DECLARES_METHOD → AvatarInputHandler.cameras.FreeCamera.handleKey (Runtime class dictionary)
- AvatarInputHandler.cameras.FreeCamera — DECLARES_METHOD → AvatarInputHandler.cameras.FreeCamera.handleMouse (Runtime class dictionary)
- AvatarInputHandler.cameras.FreeCamera — DECLARES_METHOD → AvatarInputHandler.cameras.FreeCamera.resetMovement (Runtime class dictionary)
- AvatarInputHandler.cameras.FreeCamera — DECLARES_METHOD → AvatarInputHandler.cameras.FreeCamera.set (Runtime class dictionary)
- AvatarInputHandler.cameras.FreeCamera — DECLARES_METHOD → AvatarInputHandler.cameras.FreeCamera.setWorldMatrix (Runtime class dictionary)
- AvatarInputHandler.cameras.FreeCamera — DECLARES_PROPERTY → AvatarInputHandler.cameras.FreeCamera.camera (Runtime property descriptor)
- AvatarInputHandler.cameras.FreeCamera — INHERITS → AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- AvatarInputHandler.cameras.ICamera — DECLARES_METHOD → AvatarInputHandler.cameras.ICamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.cameras.ICamera — DECLARES_METHOD → AvatarInputHandler.cameras.ICamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.cameras.ICamera — DECLARES_METHOD → AvatarInputHandler.cameras.ICamera.autoUpdate (Runtime class dictionary)
- AvatarInputHandler.cameras.ICamera — DECLARES_METHOD → AvatarInputHandler.cameras.ICamera.create (Runtime class dictionary)
- AvatarInputHandler.cameras.ICamera — DECLARES_METHOD → AvatarInputHandler.cameras.ICamera.destroy (Runtime class dictionary)
- AvatarInputHandler.cameras.ICamera — DECLARES_METHOD → AvatarInputHandler.cameras.ICamera.disable (Runtime class dictionary)
- AvatarInputHandler.cameras.ICamera — DECLARES_METHOD → AvatarInputHandler.cameras.ICamera.enable (Runtime class dictionary)
- AvatarInputHandler.cameras.ICamera — DECLARES_METHOD → AvatarInputHandler.cameras.ICamera.getConfigValue (Runtime class dictionary)
- AvatarInputHandler.cameras.ICamera — DECLARES_METHOD → AvatarInputHandler.cameras.ICamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.cameras.ICamera — DECLARES_METHOD → AvatarInputHandler.cameras.ICamera.getUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.cameras.ICamera — DECLARES_METHOD → AvatarInputHandler.cameras.ICamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.cameras.ICamera — DECLARES_METHOD → AvatarInputHandler.cameras.ICamera.update (Runtime class dictionary)
- AvatarInputHandler.cameras.ICamera — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.cameras.ImpulseReason — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.cameras.range — DECLARES_METHOD → AvatarInputHandler.cameras.range._newrange__getitem_slice (Runtime class dictionary)
- AvatarInputHandler.cameras.range — DECLARES_METHOD → AvatarInputHandler.cameras.range.count (Runtime class dictionary)
- AvatarInputHandler.cameras.range — DECLARES_METHOD → AvatarInputHandler.cameras.range.index (Runtime class dictionary)
- AvatarInputHandler.cameras.range — DECLARES_PROPERTY → AvatarInputHandler.cameras.range.start (Runtime property descriptor)
- AvatarInputHandler.cameras.range — DECLARES_PROPERTY → AvatarInputHandler.cameras.range.step (Runtime property descriptor)
- AvatarInputHandler.cameras.range — DECLARES_PROPERTY → AvatarInputHandler.cameras.range.stop (Runtime property descriptor)
- AvatarInputHandler.cameras.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- AvatarInputHandler.cameras — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.cameras — IMPORTS → Event (Runtime module namespace reference)
- AvatarInputHandler.cameras — IMPORTS → Math (Runtime module namespace reference)
- AvatarInputHandler.cameras — IMPORTS → math (Runtime module namespace reference)
- AvatarInputHandler.cameras — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:35Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 52 relationships.
